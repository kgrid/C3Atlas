// Run with node tests/fhir-examples.test.cjs [optional-export-directory].
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const embedded = id => JSON.parse(html.match(new RegExp('<script id="'+id+'"[^>]*>([\\s\\S]*?)</script>'))[1]);
const data = embedded('atlas-data'), fhirData = embedded('fhir-data');
const ctx = vm.createContext({data, fhirData, activeRecord:null, activeFhirTab:'capability'});
vm.runInContext(html.slice(html.indexOf('function capabilityCodeSystem'),html.indexOf('function showFhir')),ctx);
const destination=process.argv[2];
if(destination)fs.mkdirSync(destination,{recursive:true});
function save(name,resource){if(destination)fs.writeFileSync(path.join(destination,name+'.json'),JSON.stringify(resource,null,2)+'\n');}
assert.equal(data.length,22);
assert.equal(Object.keys(fhirData.examples).length,2);
for(const r of data){
 ctx.activeRecord=r;ctx.activeFhirTab='capability';
 const cs=vm.runInContext('selectedFhirResource()',ctx);
 assert.equal(cs.content,'fragment');assert.equal(cs.concept.length,1);
 assert.equal(cs.concept[0].code,r.id);assert.equal(cs.status,'draft');
 assert.equal(cs.url,fhirData.base+'/CodeSystem/capabilities');save(r.id+'-capability',cs);
 const bundle=vm.runInContext('fhirBundle()',ctx);
 assert.equal(new Set(bundle.entry.map(e=>e.fullUrl)).size,bundle.entry.length);
 assert.equal(bundle.entry[0].resource.concept.length,22);
 const ex=fhirData.examples[r.id];if(!ex)continue;
 for(const resource of [ex.library,ex.observation]){
  const association=resource.extension.find(e=>e.url.endsWith('/computational-capability'));
  assert.equal(association.valueCoding.code,r.id);assert.equal(association.valueCoding.version,cs.version);
  assert(!resource.meta?.profile,'No unfinished Inference profile may be claimed');
 }
 assert.notEqual(ex.library.url,cs.url);
 const ref=ex.observation.extension.find(e=>e.url.endsWith('/knowledge-artifact')).valueCanonical;
 assert.equal(ref,ex.library.url+'|'+ex.library.version);
 assert.equal(ex.observation.extension.find(e=>e.url.endsWith('/cpg-caseFeatureType')).valueCode,'inferred');
 assert(!ex.observation.code.coding,'Do not conflate the capability with a result code');
 for(const ref of [ex.observation.subject,...ex.observation.derivedFrom])assert(ex.observation.contained.some(r=>ref.reference==='#'+r.id));
 assert.match(ex.observation.note[0].text,/Synthetic/);
 save(r.id+'-package',bundle);
}
console.log('Passed: 22 capability fragments, two linked examples, package references, draft statuses, and identity separation.');
