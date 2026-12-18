import { build } from 'esbuild'
import { readFileSync, writeFileSync, readdirSync } from 'node:fs'

const read = (path) => readFileSync(path, 'utf8')
const svg = (name) =>
  'data:image/svg+xml;base64,' + readFileSync('../shared/' + name + '.svg').toString('base64')
const artifact = (path) => ({ path, text: read('../../' + path) })
const bundle = {
  version: JSON.parse(read('package.json')).version,
  template: artifact('Templates/Basic/0.6/template.jsonld'),
  context: artifact('Contexts/0.6/context.jsonld'),
  vocabulary: artifact('Vocabulary/0.6/vocabulary.jsonld'),
}
const js = await build({
  entryPoints: ['src/main.ts'],
  bundle: true,
  write: false,
  metafile: true,
  target: 'es2022',
  minify: true,
  define: { BUNDLE: JSON.stringify(bundle) },
})
const packages = new Set(
  Object.keys(js.metafile.inputs)
    .map((p) => p.match(/^node_modules\/((?:@[^/]+\/)?[^/]+)/)?.[1])
    .filter(Boolean),
)
const notices = Array.from(packages, (name) => {
  const dir = 'node_modules/' + name + '/'
  const license = readdirSync(dir).find((f) => /^licen[sc]e(\.|$)/i.test(f))
  if (!license) throw Error('Check license for ' + name)
  return name + '\n' + read(dir + license)
}).join('\n\n')
const parts = {
  favicon: svg('favicon'),
  logo: svg('logo'),
  css: read('../shared/c3atlas.css') + '\n' + read('src/viewer.css'),
  js: js.outputFiles[0].text,
  notices: notices.replaceAll('&', '&amp;').replaceAll('<', '&lt;'),
}
const output = 'template-viewer.html'
const html = read('template-viewer.template.html').replace(/{{(\w+)}}/g, (_, key) => {
  if (!Object.hasOwn(parts, key)) throw Error('Unknown template placeholder ' + key)
  return parts[key]
})
if (process.argv.includes('--check')) {
  if (!readFileSync(output).equals(Buffer.from(html))) {
    throw Error(output + ' is out of date. Run npm run build and commit the updated file.')
  }
  console.log(output + ' matches the local build.')
} else {
  writeFileSync(output, html)
}
