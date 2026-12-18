// Local-only verification page. Serve only the viewer and its test fixtures.
import { createServer } from 'node:http'
import { readFileSync } from 'node:fs'
const port = Number(process.env.PORT || 8375)
const files = new Map([
  ['/', 'template-viewer.html'],
  ['/template-viewer.html', 'template-viewer.html'],
  ['/offline-test.html', 'template-viewer.html'],
  ['/exercise.mjs', 'tests/exercise.mjs'],
  ['/template.jsonld', '../../Templates/Basic/0.6/template.jsonld'],
  ['/context.jsonld', '../../Contexts/0.6/context.jsonld'],
  ['/vocabulary.jsonld', '../../Vocabulary/0.6/vocabulary.jsonld'],
])
const test = `<!doctype html><meta charset="utf-8"><title>Viewer browser checks</title>
<h1>Template Viewer browser checks</h1>
<div id="report" role="status"></div>
<script type="module">
import {exercise} from './exercise.mjs'
const result=document.querySelector('#report')
try {
  const fixtures=await Promise.all(['template','vocabulary','context'].map(async n=>(await fetch('/'+n+'.jsonld')).text()))
  for(const offline of [false,true]) {
    const frame=document.createElement('iframe')
    frame.width='1200'
    frame.height='800'
    const loaded=new Promise(resolve=>frame.onload=resolve)
    frame.src=offline?'/offline-test.html':'/template-viewer.html'
    document.body.append(frame)
    await loaded
    const w=frame.contentWindow
    const msg=await exercise(w,...fixtures,offline?null:location.origin+'/template.jsonld')
    const d=w.document
    if(!d.querySelector('img').naturalWidth) throw Error('Missing brand image')
    for(const width of [1200,768,390,320]){
      frame.width=String(width)
      if(d.documentElement.scrollWidth>width) throw Error('Overflow at '+width)
    }
    if(offline) {
      d.querySelector('[data-dialog=remote]').click()
      d.querySelector('#url').value=location.origin+'/template.jsonld'
      d.querySelector('#remote form').requestSubmit()
      await new Promise(r=>setTimeout(r,100))
      if(!d.querySelector('#notice').textContent.includes('Unable') || d.querySelector('#raw').textContent!==fixtures[0]) throw Error('Offline recovery')
    }
    frame.remove()
    const p=document.createElement('p')
    p.textContent=(offline?'Network blocked':'Hosted with URL retrieval')+' — '+msg
    result.append(p)
  }
  result.append('Browser checks complete.')
} catch(e) {result.append('Failed '+e.message)}
</script>`
createServer((req, res) => {
  const path = req.url
  res.setHeader('Cache-Control', 'no-store')
  if (path === '/test') {
    res.setHeader('Content-Type', 'text/html')
    return res.end(test)
  }
  if (!files.has(path)) {
    res.writeHead(404)
    return res.end()
  }
  if (path === '/offline-test.html')
    res.setHeader(
      'Content-Security-Policy',
      "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; connect-src 'none'",
    )
  res.setHeader(
    'Content-Type',
    path.endsWith('mjs')
      ? 'text/javascript'
      : path.endsWith('jsonld')
        ? 'application/ld+json'
        : 'text/html',
  )
  res.end(readFileSync(files.get(path)))
}).listen(port, '127.0.0.1', () => console.log(`http://127.0.0.1:${port}/test`))
