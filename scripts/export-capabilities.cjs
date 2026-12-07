// Export the prototype's capability records without changing their contents.
// Run from any directory: node scripts/export-capabilities.cjs [--check]
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');

const check = process.argv.slice(2);
if (check.length > 1 || (check.length === 1 && check[0] !== '--check')) {
  console.error('Usage: node scripts/export-capabilities.cjs [--check]');
  process.exit(1);
}
const root = path.resolve(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const matches = [...html.matchAll(/<script\b[^>]*\bid=["']atlas-data["'][^>]*>([\s\S]*?)<\/script>/g)];
assert.equal(matches.length, 1, 'Expected exactly one atlas-data block');
const records = JSON.parse(matches[0][1]);
assert(Array.isArray(records) && records.length > 0, 'Expected a nonempty record array');
assert(records.every(r => r && typeof r === 'object' && typeof r.id === 'string' && r.id.length), 'Every record must have an identifier');
assert.equal(new Set(records.map(r => r.id)).size, records.length, 'Duplicate capability identifiers');
const json = JSON.stringify(records, null, 2) + '\n';
assert.deepStrictEqual(JSON.parse(json), records, 'Export must preserve every field and value');
const destination = path.join(root, 'api', 'capabilities.json');
if (check.length) {
  assert.equal(fs.readFileSync(destination, 'utf8'), json,
    'Static API is out of sync. Run node scripts/export-capabilities.cjs');
  console.log(`Verified ${records.length} complete capability records; export matches index.html.`);
} else {
  fs.mkdirSync(path.dirname(destination), { recursive: true });
  fs.writeFileSync(destination, json);
  console.log(`Exported ${records.length} complete capability records to api/capabilities.json.`);
}
