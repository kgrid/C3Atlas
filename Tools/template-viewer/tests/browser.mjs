import { JSDOM } from 'jsdom'
import { readFileSync, mkdtempSync, copyFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { pathToFileURL } from 'node:url'
import assert from 'node:assert/strict'
import { exercise } from './exercise.mjs'

const read = (p) => readFileSync(p, 'utf8')
const html = read('template-viewer.html')
assert(html.includes('href="template-viewer.html" download="template-viewer.html"'))
assert(html.includes(read('../shared/c3atlas.css')))
const dir = mkdtempSync(join(tmpdir(), 'template-test-'))
const file = join(dir, 'template-viewer.html')
copyFileSync('template-viewer.html', file)
let dom
try {
  dom = new JSDOM(read(file), {
    url: pathToFileURL(file).href,
    pretendToBeVisual: true,
    runScripts: 'dangerously',
    beforeParse(w) {
      Object.assign(w, { TextDecoder, TextEncoder, File, Blob, structuredClone })
      w.HTMLDialogElement.prototype.showModal = function () {
        this.open = true
      }
      w.HTMLDialogElement.prototype.close = function () {
        this.open = false
      }
      w.URL.revokeObjectURL = () => {}
    },
  })
  const header = dom.window.document.querySelector('header')
  assert.equal(header.querySelector('.c3-brand').textContent, 'C3Atlas')
  assert(!header.querySelector('.c3-brand').closest('a,button'))
  assert.deepEqual([...header.querySelectorAll('a')].map(a => a.textContent.trim()), [
    'Documentation',
    'Download Viewer',
  ])
  assert(dom.window.document.querySelector('#viewer').hidden)
  assert(!dom.window.document.querySelector('script[src],link[rel=stylesheet],img:not([src^="data:"])'))
  console.log(
    await exercise(
      dom.window,
      read('../../Templates/Basic/0.6/template.jsonld'),
      read('../../Vocabulary/0.6/vocabulary.jsonld'),
      read('../../Contexts/0.6/context.jsonld'),
    ),
  )
} finally {
  dom?.window.close()
  rmSync(dir, { recursive: true })
}
