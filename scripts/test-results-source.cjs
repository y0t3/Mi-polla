const assert=require("node:assert/strict");
const C=require("../polla-core.js");
const R=require("../results-source.js");
const date="2026-11-24";
const nums=["6557","5474","8217","3161","9754","7531","0370","9374","8924","1013",
 "7178","2826","3425","7933","4332","9420","3443","6884","9350","6144"];
const payload=(validado)=>({fecha:date,turnos:[{
 turno:"nocturna",validado,numeros:nums
}]});
const response=(status,data)=>({ok:status>=200&&status<300,status,async json(){return data}});
const apiContent=(p)=>({
 encoding:"base64",content:Buffer.from(JSON.stringify(p),"utf8").toString("base64").replace(/(.{60})/g,"$1\n")
});
(async()=>{
 let calls=[];
 const main=async url=>{
  calls.push(url);
  return response(200,payload(true));
 };
 let result=await R.loadNocturna(date,C,main,123);
 assert.equal(result.status,"ready");
 assert.equal(result.channel,"archivo directo");
 assert.equal(result.draw.numbers.length,20);
 assert.equal(result.draw.numbers[1],"5474");
 assert.equal(calls.length,1);
 assert.equal(calls[0].includes("ver=123"),true);
 calls=[];
 const stale=async url=>{
  calls.push(url);
  if(url.includes("raw.githubusercontent.com"))
   return response(200,payload(false));
  return response(200,apiContent(payload(true)));
 };
 result=await R.loadNocturna(date,C,stale,456);
 assert.equal(result.status,"ready");
 assert.equal(result.channel,"consulta alternativa");
 assert.equal(result.draw.verified,true);
 assert.equal(result.draw.numbers[17],"6884");
 assert.equal(calls.length,2);
 calls=[];
 const missing=async url=>{
  calls.push(url);
  if(url.includes("raw.githubusercontent.com"))return response(404,{});
  return response(200,apiContent(payload(true)));
 };
 result=await R.loadNocturna(date,C,missing,789);
 assert.equal(result.status,"ready");
 assert.equal(result.draw.numbers.length,20);
 calls=[];
 const ownPayload={schema:"mi-polla-nocturna-v1",fecha:date,turno:"nocturna",
  estado:"cotejado",numeros:nums,fuentes:["https://fuente-a.test","https://fuente-b.test"]};
 const ownMirror=async url=>{
  calls.push(url);
  if(url.includes("Mi-polla/main/results/ciudad/"))return response(200,ownPayload);
  return response(404,{});
 };
 result=await R.loadNocturna(date,C,ownMirror,101);
 assert.equal(result.status,"ready");
 assert.equal(result.channel,"respaldo cotejado");
 assert.equal(result.draw.crossChecked,true);
 assert.equal(result.draw.numbers[5],"7531");
 assert.equal(calls.length,3);
 calls=[];
 const pending=async url=>{
  calls.push(url);
  return response(200,url.includes("raw.githubusercontent.com")?
   payload(false):apiContent(payload(false)));
 };
 result=await R.loadNocturna(date,C,pending);
 assert.equal(result.status,"pending");
 assert.equal(result.draw,undefined);
 assert.equal(calls.length,4);
 calls=[];
 const both404=async url=>{
  calls.push(url);return response(404,{});
 };
 result=await R.loadNocturna(date,C,both404);
 assert.equal(result.status,"not_found");
 assert.equal(calls.length,4);
 const off=async()=>{throw Error("sin internet")};
 result=await R.loadNocturna(date,C,off);
 assert.equal(result.status,"error");
 assert.equal(result.draw,undefined);
 const mismatch=async url=>response(200,url.includes("raw.githubusercontent.com")?
  {...payload(true),fecha:"2026-11-23"}:apiContent({...payload(true),fecha:"2026-11-23"}));
 result=await R.loadNocturna(date,C,mismatch);
 assert.equal(result.status,"error");
 assert.equal(R.formatTimestamp(new Date("2026-11-25T00:36:00Z")).includes("21:36"),true);
 // Viví Tu Suerte: API real de pizarras, juego Ciudad, momento 4=Nocturna.
 // Orden estricto de los veinte puestos, sin mezclar 1 y 11 ni otra fecha.
 const viviDate="2026-12-18";
 const viviNums=[
 "2770","0439","9147","5365","8570","0641","6793","5911","0054","2108",
 "6195","7678","3083","7082","2402","0266","1964","4887","3998","3347"
 ];
 const viviRow=Object.fromEntries(viviNums.map((n,i)=>["momento_dato_"+(i+1),n]));
 const viviPayload={error:0,datos:{"4":viviRow,"3":Object.fromEntries(viviNums.map((n,i)=>["momento_dato_"+(i+1),"9999"]))}};
 let direct=R.inspectVivi(viviPayload,viviDate);
 assert.equal(direct.status,"ready");
 assert.equal(direct.draw.source,"Viví Tu Suerte · Ciudad Nocturna");
 assert.deepEqual(direct.draw.numbers,viviNums);
 assert.equal(direct.draw.numbers[0],"2770");
 assert.equal(direct.draw.numbers[10],"6195");
 assert.equal(R.inspectVivi({error:0,datos:{"4":{momento_dato_1:"2770"}}},viviDate).status,"pending");
 assert.equal(R.inspectVivi({error:1,datos:{}},viviDate).status,"pending");
 const previousLocation=global.location;
 global.location={hostname:"appassets.androidplatform.net"};
 let viviCalls=[];
 const viviFetcher=async url=>{
  viviCalls.push(url);
  assert.ok(url.includes("/vivi/"+viviDate+".json"));
  return response(200,viviPayload);
 };
 result=await R.loadNocturna(viviDate,C,viviFetcher,98765);
 assert.equal(result.status,"ready");
 assert.equal(result.channel,"Viví Tu Suerte");
 assert.deepEqual(result.draw.numbers,viviNums);
 assert.equal(viviCalls.length,1,"No debe esperar las fuentes GitHub si Viví Tu Suerte ya publicó");
 const fallbackFetcher=async url=>{
  if(url.includes("/vivi/"))return response(200,{error:1,datos:{}});
  if(url.includes("raw.githubusercontent.com"))return response(200,payload(true));
  throw Error("El respaldo no debería ser necesario");
 };
 result=await R.loadNocturna(date,C,fallbackFetcher,98766);
 assert.equal(result.status,"ready");
 assert.equal(result.channel,"archivo directo");
 if(previousLocation===undefined)delete global.location;else global.location=previousLocation;

 console.log("✓ Actualización: consulta directa, fallback GitHub API, validación, error y conexión.");
})().catch(e=>{console.error(e);process.exitCode=1});
