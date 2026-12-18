// Same checks run against the built HTML in a browser or the isolated DOM test.
export async function exercise(w, basic, vocabulary, context, remote) {
  const doc = w.document
  const $ = (id) => doc.getElementById(id)
  const assert = (ok, message) => {
    if (!ok) throw Error(message + ' ' + $('notice').textContent)
  }
  const wait = async () => {
    for (let i = 0; i < 100 && $('notice').textContent === 'Loading…'; i++)
      await new Promise((r) => setTimeout(r, 10))
    assert($('notice').textContent !== 'Loading…', 'Timeout')
  }
  const files = (id, name, text) => {
    const f = new w.File([text], name, { type: 'application/ld+json' })
    if (w.DataTransfer) {
      const transfer = new w.DataTransfer()
      transfer.items.add(f)
      $(id).files = transfer.files
    } else Object.defineProperty($(id), 'files', { value: [f], configurable: true })
  }
  const open = async (text) => {
    files('file', 'test.jsonld', text)
    $('file').dispatchEvent(new w.Event('change'))
    await wait()
  }
  const submit = async (id) => {
    doc.querySelector('#' + id + ' form').requestSubmit()
    await wait()
  }
  const url = async (path) => {
    doc.querySelector('[data-dialog=remote]').click()
    $('url').value = path
    await submit('remote')
  }
  // Capture browser download payloads without saving files into the user's Downloads folder.
  let output
  w.URL.createObjectURL = (blob) => {
    output = blob
    return 'blob:test'
  }
  w.HTMLAnchorElement.prototype.click = () => {}
  const download = async (id) => {
    output = null
    $(id).click()
    assert(output, 'Missing download')
    return new Uint8Array(await output.arrayBuffer())
  }
  const template = JSON.parse(basic)
  await wait()
  assert(
    $('title').textContent === template.name && $('edition').textContent.includes(template.version),
    'Header',
  )
  assert(
    doc.querySelectorAll('.Required').length === 9 && doc.querySelectorAll('.Optional').length === 3,
    'Counts',
  )
  assert(doc.querySelectorAll('.group').length === 2, 'Groups')
  assert(
    doc.querySelector('link[rel=icon]').href.startsWith('data:image/') &&
      doc.querySelector('img').src.startsWith('data:image/'),
    'Assets',
  )
  $('toggle').click()
  const rows = [...doc.querySelectorAll('.item[open]')]
  assert(rows.length === 12, 'Expand all')
  const md = new TextDecoder().decode(await download('export')).replace(/\\([^\w])/g, '$1')
  assert(
    md.includes('derivative') && md.includes(template.version) && md.includes(template['@id']),
    'Attribution',
  )
  const check = (node, rendered) => {
    const data = [
      node.name,
      node['@id'],
      node.description,
      node.valueRequirements,
      node.cardinality,
      node.authoringGuidance,
      ...(node.examples || []),
      ...(node.isBasedOn || []),
    ]
    if (node.about)
      data.push(
        node.about
          .replace('schema:', 'https://schema.org/')
          .replace('c3atlas:', 'https://c3atlas.org/vocabulary/'),
      )
    for (const value of data.filter(Boolean)) {
      assert(rendered.includes(value), 'Rendering ' + value)
      assert(md.includes(value), 'Export ' + value)
    }
  }
  check(template, $('content').textContent)
  template.hasPart.forEach((group, i) => check(group, doc.querySelectorAll('.group')[i].textContent))
  template.hasPart.flatMap((g) => g.hasPart).forEach((item, i) => check(item, rows[i].textContent))
  $('toggle').click()
  assert(!doc.querySelector('.item[open]'), 'Collapse all')
  $('json').click()
  assert($('raw').textContent === basic && !$('source').hidden, 'Source')
  const same = async (text) => {
    const bytes = await download('save')
    const expected = new TextEncoder().encode(text)
    assert(bytes.length === expected.length && bytes.every((v, i) => v === expected[i]), 'Source bytes')
  }
  await same(basic)
  $('render').click()
  if (remote) {
    await url(remote)
    assert($('edition').textContent.includes(remote), 'URL loading')
  }
  await url('data:text/plain,invalid')
  assert($('notice').classList.contains('c3-status--error'), 'Unsupported address')
  await open('{')
  assert(
    $('notice').textContent.includes('invalid JSON') && $('raw').textContent === basic,
    'Error recovery',
  )
  await open('{"name":"wrong"}')
  assert($('notice').textContent.includes('TemplateVersion'), 'Wrong artifact')
  const ctx = JSON.parse(context)
  ctx['@context'].quantity = ctx['@context'].cardinality
  const vocab = JSON.parse(vocabulary)
  vocab['@graph'].find((t) => t['@id'] === 'c3atlas:knowledgeBasis').description =
    'Local vocabulary test.'
  const uri = 'https://example.org/context/test'
  doc.querySelector('[data-dialog=support]').click()
  files('vocab', 'v.jsonld', JSON.stringify(vocab))
  files('context', 'c.jsonld', JSON.stringify(ctx))
  $('uri').value = uri
  await submit('support')
  assert($('groups').textContent.includes('Local vocabulary test.'), 'Local vocabulary')
  template['@context'] = uri
  template.version = '7.5'
  template.hasPart[0].hasPart[2].cardinality = '1'
  template.hasPart.push({
    name: 'New group',
    hasPart: [
      { name: 'A new <element>', quantity: '0..1', isBasedOn: ['https://example.org/governance'] },
    ],
  })
  const variant = '\uFEFF' + JSON.stringify(template, null, 2).replaceAll('\n', '\r\n')
  await open(variant)
  assert(
    $('edition').textContent.includes('7.5') && doc.querySelectorAll('.Required').length === 10,
    'Changed cardinality',
  )
  assert(
    doc.querySelectorAll('.Optional').length === 3 &&
      $('groups').textContent.includes('A new <element>'),
    'Context alias',
  )
  assert(
    $('groups').textContent.includes('New group') && !$('groups').querySelector('element'),
    'Escaping',
  )
  assert(
    new TextDecoder().decode(await download('export')).includes('https://example.org/governance'),
    'Changed documentation',
  )
  await same(variant)
  delete template.hasPart[2].hasPart[0].quantity
  await open(JSON.stringify(template))
  assert(doc.querySelector('.Undetermined') && !$('warning').hidden, 'Missing cardinality')
  $('reset').click()
  await wait()
  assert($('raw').textContent === basic, 'Reset')
  return 'Passed source, metadata, groups, 12 elements, Markdown, downloads, local files, aliases, variation, error recovery and reset.'
}
