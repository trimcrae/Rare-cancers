// Optional source check. Node.js 24+. Provide the two hashed upstream files locally.
// Only the named sections inspected for this check are loaded.
import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {stripTypeScriptTypes} from 'node:module';
import {runInNewContext} from 'node:vm';
import assert from 'node:assert/strict';
const src=JSON.parse(readFileSync(new URL('sources.json',import.meta.url),'utf8'));
function lines(name,start,end) {
  const b=readFileSync(resolve(process.argv[2],name));
  assert.equal(createHash('sha256').update(b).digest('hex'),src[name].sha256);
  return b.toString().split('\n').slice(start-1,end).join('\n').replace(/^export /gm,'');
}
const test=lines('StudyViewUtils.tsx',2864,2871)+'\n'+lines('StudyViewQueryExtractor.ts',134,187)+'\nnew ClinicalAttributeQueryExtractor()';
const studyId='msk_ch_2023';
const attrs=src.attributes.data;
assert.equal(new Set(attrs.map(a=>a.clinicalAttributeId)).size,attrs.length);
const parser=runInNewContext(stripTypeScriptTypes(test),{
  defaultClient:{fetchClinicalAttributesUsingPOST:async ({studyIds})=>{
    assert.deepEqual(studyIds,[studyId]); return attrs;
  }},
  DataType:{NUMBER:'NUMBER'},
  // This metadata list contains no duplicate IDs.
  _:{find:(arr,fn)=>arr.find(fn),uniqBy:arr=>arr}
});
const sampleTests=[
 ['ONCOTREE_CODE','EMCHS'],['CANCER_TYPE_DETAILED','Extraskeletal Myxoid Chondrosarcoma'],
 ['CANCER_TYPE_DETAILED','Ewing Sarcoma'],['CANCER_TYPE_DETAILED','EMCHS']
];
const results=[];
for (const [id,value] of sampleTests) {
 const url=new URL('https://www.cbioportal.org/study');
 url.search=new URLSearchParams({id:studyId,filterAttributeId:id,filterValues:value});
 const attr=attrs.find(x=>x.clinicalAttributeId===id);
 assert.equal(attr.datatype,'STRING');
 assert.equal(attr.patientAttribute,false);
 let filters;
 await parser.accept(Object.fromEntries(url.searchParams),{
   studyIds:[studyId],updateStoreByFilters:f=>{filters=JSON.parse(JSON.stringify(f));}
 });
 assert.deepEqual(filters,{clinicalDataFilters:[{attributeId:id,values:[{value}]}]});
 results.push({url:url.href,filters});
}
console.log(JSON.stringify(results,null,2));
