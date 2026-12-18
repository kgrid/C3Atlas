import jsonld from 'jsonld'

const schema = 'https://schema.org/'
const atlas = 'https://c3atlas.org/vocabulary/'
type Node = Record<string, any>
export type Field = { label: string; values: string[]; links?: boolean }
export type Part = {
  name: string
  fields: Field[]
  children: Part[]
  cardinality: string
  requirement: string
}
export type Resource = { text: string; path: string }
export type Support = { context: Resource; vocabulary: Resource; contextURI: string }

function parse(file: Resource) {
  try {
    return JSON.parse(file.text.replace(/^\uFEFF/, ''))
  } catch {
    throw Error(file.path + ' contains invalid JSON. Check the file and try again.')
  }
}

function values(n: Node, property: string): string[] {
  return (n[property] || []).flatMap((item: Node) => {
    const value = item['@value'] ?? item['@id']
    return value == null ? [] : [typeof value === 'object' ? JSON.stringify(value) : String(value)]
  })
}
const nameOf = (n: Node) => values(n, schema + 'name').join(' / ')
const versionOf = (n: Node) => values(n, schema + 'version').join(' / ')
function metadata(n: Node): Field[] {
  const fields: Field[] = []
  function add(label: string, items: string[], links = false) {
    if (items.length) fields.push({ label, values: items, links })
  }
  add('Description', values(n, schema + 'description'))
  add('Value requirements', values(n, atlas + 'valueRequirements'))
  add('Authoring guidance', values(n, atlas + 'authoringGuidance'))
  add('Examples', values(n, atlas + 'examples'))
  add('Semantic identifier', values(n, schema + 'about'), true)
  add('Identifier', values(n, schema + 'identifier'))
  if (n['@id']) add('Resource URI', [n['@id']], true)
  add('Type', n['@type'] || [], true)
  add('Curatorial level', values(n, atlas + 'curatorialLevel'), true)
  for (const work of n[schema + 'exampleOfWork'] || []) {
    if (nameOf(work)) add('Template name', [nameOf(work)])
    if (work['@id']) add('Template URI', [work['@id']], true)
  }
  add('Governing documents', values(n, schema + 'isBasedOn'), true)
  return fields
}

export async function interpret(source: Resource, support: Support) {
  const context = parse(support.context)
  if (!context?.['@context']) throw Error('Select a JSON-LD context containing @context.')
  const warnings: string[] = []
  const expand = async (file: Resource) => {
    let missing = ''
    const input = parse(file)
    try {
      // Never let a document cause implicit network requests.
      return (await jsonld.expand(input, {
        base: /^https?:\/\//i.test(file.path) ? file.path : '',
        documentLoader: async (url: string) => {
          if (url !== support.contextURI) {
            missing = url
            throw Error('Unavailable context')
          }
          return { documentUrl: url, document: context }
        },
      })) as Node[]
    } catch {
      if (missing) throw Error('Supply a local context for ' + missing + ' under Supporting files.')
      throw Error('Cannot interpret ' + file.path + '. Check its JSON-LD context and structure.')
    }
  }
  const graph = await expand(source)
  const parts = schema + 'hasPart'
  const roots = graph.filter((n) => n['@type']?.includes(atlas + 'TemplateVersion'))
  if (roots.length !== 1 || !roots[0][parts]?.length)
    throw Error(
      'Expected one C3Atlas TemplateVersion with information elements. Check the file and context.',
    )
  const root = roots[0]
  const byID = new Map(graph.filter((n) => n['@id']).map((n) => [n['@id'], n]))
  const terms = new Map<string, Node>()
  let vocabularyVersion = ''
  try {
    const vocab = await expand(support.vocabulary)
    for (const set of vocab) {
      if (set['@graph']) vocabularyVersion = versionOf(set)
      for (const term of set['@graph'] || [set])
        if (term['@id'] && nameOf(term)) terms.set(term['@id'], term)
    }
    if (!terms.size) throw Error('No named vocabulary terms found.')
  } catch (e) {
    warnings.push(String(e) + ' Vocabulary definitions unavailable.')
  }

  const elements: Part[] = []
  const visiting = new Set<Node>()
  function walk(ref: Node): Part {
    const node: Node = byID.get(ref['@id']) || ref
    if (visiting.has(node)) throw Error('Circular hasPart relationship. Check the template structure.')
    visiting.add(node)
    const children = (node[parts] || []).map(walk)
    visiting.delete(node)
    const name = nameOf(node) || node['@id'] || 'Name unavailable'
    const cards = values(node, atlas + 'cardinality')
    const cardinality = cards.join(', ')
    const requirement = ['1', '1..*'].includes(cardinality)
      ? 'Required'
      : ['0..1', '0..*'].includes(cardinality)
        ? 'Optional'
        : 'Undetermined'
    const part = { name, fields: metadata(node), children, cardinality, requirement }
    if (!children.length) {
      elements.push(part)
      if (requirement === 'Undetermined') warnings.push(name + ' — missing or unclear cardinality.')
    }
    return part
  }
  const template = walk(root)
  const version = versionOf(root)
  if (!version) warnings.push('Template version unavailable.')
  const level = values(root, atlas + 'curatorialLevel')[0]
  return {
    template,
    version,
    elements,
    warnings,
    level,
    vocabularyVersion,
    term: (id: string) => {
      const term = terms.get(id)
      return term && { name: nameOf(term), fields: metadata(term) }
    },
  }
}

export type Model = Awaited<ReturnType<typeof interpret>>

export function webLink(value: string) {
  try {
    const u = new URL(value)
    return ['https:', 'http:'].includes(u.protocol) ? u.href : ''
  } catch {
    return ''
  }
}

export function markdown(model: Model) {
  const escape = (s: string) => s.replace(/[\\`*_{}[\]()#+!|<>~&-]/g, '\\$&').replace(/\r?\n/g, '  \n')
  const lines = [
    '# ' + escape(model.template.name),
    '',
    'Generated Markdown derivative of the source template. Requirement labels are derived from cardinality.',
    '',
    '**Template version** ' + escape(model.version || 'Unavailable'),
    '',
  ]
  function add(part: Part, depth: number) {
    if (depth) lines.push('#'.repeat(Math.min(depth + 1, 6)) + ' ' + escape(part.name), '')
    if (!part.children.length)
      lines.push(
        '**Cardinality** ' + escape(part.cardinality || 'Unavailable') + ' · ' + part.requirement,
        '',
      )
    for (const field of part.fields) {
      lines.push('**' + field.label + '**', '')
      for (const v of field.values) {
        const link = field.links && webLink(v)
        lines.push('- ' + (link ? '[' + escape(v) + '](<' + link + '>)' : escape(v)))
      }
      lines.push('')
    }
    part.children.forEach((p) => add(p, depth + 1))
  }
  add(model.template, 0)
  return lines.join('\n')
}
