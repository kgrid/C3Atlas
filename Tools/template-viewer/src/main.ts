import {
  interpret,
  markdown,
  webLink,
  type Model,
  type Part,
  type Field,
  type Resource,
  type Support,
} from './model'

declare const BUNDLE: { version: string; template: Resource; vocabulary: Resource; context: Resource }
const defaults: Support = {
  context: BUNDLE.context,
  vocabulary: BUNDLE.vocabulary,
  contextURI: 'https://c3atlas.org/context/0.6',
}
const $ = (id: string) => document.getElementById(id)!
const input = (id: string) => $(id) as HTMLInputElement
const dialog = (id: string) => $(id) as HTMLDialogElement
function el<K extends keyof HTMLElementTagNameMap>(tag: K, text = '', cls = '') {
  const node = document.createElement(tag)
  node.textContent = text
  node.className = cls
  return node
}
const icons: Record<string, string> = {
  folder: 'M3 19V5h7l2 3h9v3M3 19l3-8h16l-3 8Z',
  download: 'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
  link: 'M10 13a5 5 0 0 0 7 0l4-4a5 5 0 0 0-7-7l-2 2M14 11a5 5 0 0 0-7 0l-4 4a5 5 0 0 0 7 7l2-2',
  layers: 'M2 7l10-5 10 5-10 5ZM2 12l10 5 10-5M2 17l10 5 10-5',
  book: 'M5 19V5q0-2 2-2h12v14H7a2 2 0 0 0 0 4h12v-4M9 7h6',
  layout: 'M3 4h18v16H3ZM3 10h18M9 10v10',
  code: 'M7 7l-5 5 5 5M17 7l5 5-5 5M14 3l-4 18',
  expand: 'M7 8l5-5 5 5M7 16l5 5 5-5',
  next: 'M9 6l6 6-6 6',
}
function icon(key: string) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg')
  svg.setAttribute('viewBox', '0 0 24 24')
  svg.setAttribute('aria-hidden', 'true')
  svg.innerHTML =
    '<path d="' +
    icons[key] +
    '" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
  return svg
}
for (const node of document.querySelectorAll<HTMLElement>('[data-icon]'))
  node.prepend(icon(node.dataset.icon!))
$('release').textContent = 'Template Viewer v' + BUNDLE.version
$('viewer').hidden = location.protocol === 'file:'
let source = BUNDLE.template
let support = defaults
let model: Model

function reference(value: string) {
  const href = webLink(value)
  if (!href) return el('code', value)
  const a = el('a', value, 'c3-identifier')
  a.href = href
  a.target = '_blank'
  a.rel = 'noopener noreferrer'
  a.title = 'Open external reference in a new tab (network required)'
  return a
}
function fields(items: Field[], definitions = true) {
  const dl = el('dl')
  for (const item of items) {
    const dd = el('dd')
    const list = item.values.length > 1 ? el('ul') : null
    if (list) dd.append(list)
    for (const v of item.values) {
      const value = list ? el('li') : dd
      if (list) list.append(value)
      if (!item.links) value.textContent = v
      else {
        value.append(reference(v))
        const term = definitions && model.term(v)
        if (term) {
          const def = el('details')
          def.append(el('summary', term.name + ' · vocabulary definition'), fields(term.fields, false))
          value.append(def)
        }
      }
    }
    dl.append(el('dt', item.label), dd)
  }
  return dl
}

function section(p: Part): HTMLElement {
  const body = el('div', '', 'body')
  body.append(fields(p.fields))
  if (!p.children.length) {
    const row = el('details', '', 'item')
    const summary = el('summary')
    summary.setAttribute(
      'aria-label',
      p.name + ', cardinality ' + (p.cardinality || 'unavailable') + ', ' + p.requirement,
    )
    summary.append(
      icon('next'),
      el('span', p.name),
      el('code', p.cardinality || '—'),
      el('span', p.requirement, 'badge ' + p.requirement),
    )
    row.append(summary, body)
    row.ontoggle = queueToggle
    return row
  }
  const group = el('section', '', 'group')
  const header = el('div', '', 'groupTitle')
  const info = el('button', 'Group details')
  info.setAttribute('aria-label', 'Group details for ' + p.name)
  info.setAttribute('aria-expanded', 'false')
  body.hidden = true
  info.onclick = () => {
    body.hidden = !body.hidden
    info.setAttribute('aria-expanded', String(!body.hidden))
  }
  header.append(icon('layers'), el('h2', p.name), info)
  group.append(header, body)
  if (p.children.some((child) => !child.children.length)) {
    const labels = el('div', '', 'columns')
    for (const label of ['', 'Information element', 'Cardinality', 'Requirement'])
      labels.append(el('span', label))
    group.append(labels)
  }
  group.append(...p.children.map(section))
  return group
}
const rows = () => [...document.querySelectorAll<HTMLDetailsElement>('.item')]
let pending = false
function queueToggle() {
  if (pending) return
  pending = true
  requestAnimationFrame(() => {
    pending = false
    updateToggle()
  })
}
function updateToggle() {
  const all = rows().every((d) => d.open)
  $('toggle').replaceChildren(icon('expand'), all ? 'Collapse all' : 'Expand all')
}
$('toggle').onclick = () => {
  const open = rows().some((d) => !d.open)
  rows().forEach((d) => (d.open = open))
  updateToggle()
}
function view(raw: boolean) {
  $('groups').hidden = $('toggle').hidden = raw
  $('source').hidden = !raw
  $('render').setAttribute('aria-pressed', String(!raw))
  $('json').setAttribute('aria-pressed', String(raw))
}
$('render').onclick = () => view(false)
$('json').onclick = () => view(true)

function render() {
  const { template, version, elements, warnings, level } = model
  $('content').hidden = false
  $('warning').hidden = !warnings.length
  $('warning').textContent = warnings.join(' ')
  $('title').textContent = template.name
  $('edition').textContent = [
    'Version ' + (version || 'unavailable'),
    model.term(level)?.name || level,
    source === BUNDLE.template ? 'Bundled development draft' : null,
  ]
    .filter(Boolean)
    .join('  ·  ')
  if (source !== BUNDLE.template) $('edition').append(el('span', ' · ' + source.path, 'path'))
  $('stats').replaceChildren(el('span', elements.length + ' information elements'))
  for (const label of ['Required', 'Optional', 'Undetermined']) {
    const count = elements.filter((p) => p.requirement === label).length
    if (count)
      $('stats').append(
        el(
          'span',
          count + ' ' + label.toLowerCase(),
          label === 'Undetermined' ? 'unknown' : label.toLowerCase(),
        ),
      )
  }
  const meta = $('meta') as HTMLDetailsElement
  meta.open = false
  meta
    .querySelector('.body')!
    .replaceChildren(fields([{ label: 'Source', values: [source.path] }, ...template.fields]))
  $('groups').replaceChildren(
    ...template.children.map(section),
    el(
      'p',
      'Requirement labels and totals are derived from cardinality. External references require network access. Rendering does not establish approval or conformance.',
      'c3-muted',
    ),
  )
  $('raw').textContent = source.text
  updateToggle()
  view(false)
}

function notify(message: string, error = false) {
  $('notice').className = error ? 'c3-status c3-status--error' : 'c3-muted'
  $('notice').textContent = message
}
let request = 0
async function load(action: () => Promise<[Resource, Support]>, message = '') {
  const id = ++request
  notify('Loading…')
  try {
    const [next, resources] = await action()
    const result = await interpret(next, resources)
    if (id !== request) return
    source = next
    support = resources
    model = result
    render()
    notify(message)
  } catch (e) {
    if (id === request) notify(e instanceof Error ? e.message : String(e), true)
  }
}
async function read(file: File) {
  const text = new TextDecoder('utf-8', { ignoreBOM: true, fatal: true }).decode(
    await file.arrayBuffer(),
  )
  return { path: file.name, text }
}
$('open').onclick = () => input('file').click()
$('file').onchange = () => {
  const file = input('file').files?.[0]
  if (file) load(async () => [await read(file), support], 'Opened ' + file.name)
  input('file').value = ''
}
$('reset').onclick = () =>
  load(async () => [BUNDLE.template, defaults], 'Restored the bundled template and supporting files.')
for (const button of document.querySelectorAll<HTMLButtonElement>('[data-dialog]')) {
  button.onclick = () => {
    const d = dialog(button.dataset.dialog!)
    if (d.id === 'support') {
      d.querySelector('form')!.reset()
      input('uri').value = support.contextURI
      $('resources').replaceChildren(
        el('p', 'Vocabulary ' + (model?.vocabularyVersion || '') + ' · ' + support.vocabulary.path),
        el('p', 'Context · ' + support.context.path),
      )
    }
    d.showModal()
  }
}
for (const cancel of document.querySelectorAll<HTMLButtonElement>('.cancel'))
  cancel.onclick = () => cancel.closest('dialog')!.close()
dialog('support').onsubmit = (e) => {
  e.preventDefault()
  dialog('support').close()
  const c = input('context').files?.[0],
    v = input('vocab').files?.[0]
  const contextURI = input('uri').value
  load(
    async () => [
      source,
      {
        contextURI,
        context: c ? await read(c) : support.context,
        vocabulary: v ? await read(v) : support.vocabulary,
      },
    ],
    'Supporting files updated.',
  )
}
$('published').onclick = () => {
  input('url').value = 'https://raw.githubusercontent.com/kgrid/C3Atlas/main/' + BUNDLE.template.path
}
dialog('remote').onsubmit = (e) => {
  e.preventDefault()
  dialog('remote').close()
  const path = webLink(input('url').value)
  load(async () => {
    if (!path) throw Error('Enter an HTTP or HTTPS URL.')
    try {
      const r = await fetch(path, { credentials: 'omit', signal: AbortSignal.timeout(15000) })
      if (r.ok)
        return [
          {
            path: r.url,
            text: new TextDecoder('utf-8', { ignoreBOM: true, fatal: true }).decode(
              await r.arrayBuffer(),
            ),
          },
          support,
        ]
    } catch {}
    throw Error(
      'Unable to retrieve the template. Check the URL, connection and browser access, or use Open file.',
    )
  })
}
function save(name: string, text: string, type: string) {
  const a = el('a')
  a.href = URL.createObjectURL(new Blob([text], { type }))
  a.download = name
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href), 30000)
}
$('save').onclick = () => save('template.jsonld', source.text, 'application/ld+json')
$('export').onclick = () => save('template.md', markdown(model), 'text/markdown')
$('copy').onclick = async () => {
  try {
    await navigator.clipboard.writeText(source.text)
    notify('Source copied.')
  } catch {
    const range = document.createRange()
    range.selectNodeContents($('raw'))
    getSelection()?.removeAllRanges()
    getSelection()?.addRange(range)
    notify('Source selected. Use your browser’s Copy command.')
  }
}
load(async () => [source, support])
