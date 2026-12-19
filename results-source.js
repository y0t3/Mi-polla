/*
 * Mi Polla — actualización de sorteos con fuentes redundantes.
 * Acepta la Nocturna validado=true (20 premios exactos) y las tres fechas
 * históricas con extracto de 20 puestos cotejado externamente.
 */
(function(root, factory){
 const api=factory();
 if(typeof module==="object"&&module.exports)module.exports=api;
 root.PollaResults=api;
})(typeof globalThis!=="undefined"?globalThis:this,function(){
 "use strict";
 const VIVI_LOCAL="https://appassets.androidplatform.net/vivi/";
 const RAW="https://raw.githubusercontent.com/nfgalindez-aiko/sorteos-ar/main/data/quiniela/ciudad/";
 const GITHUB_API="https://api.github.com/repos/nfgalindez-aiko/sorteos-ar/contents/data/quiniela/ciudad/";
 // Respaldo propio, alimentado por cotejo de dos fuentes externas independientes.
 const MIRROR="https://raw.githubusercontent.com/y0t3/Mi-polla/main/results/ciudad/";
 const MIRROR_API="https://api.github.com/repos/y0t3/Mi-polla/contents/results/ciudad/";
 // Archivo histórico excepcional: el proveedor todavía indica validado:false
 // para estas tres Nocturnas. Sus veinte puestos se cotejaron completos
 // contra pizarras independientes: alacabeza.com y quinieleando.com.ar.
 // Solo se incluyen fechas fijas verificadas; NUNCA aplicar este criterio
 // a un sorteo nuevo sin cotejo independiente.
 const ARCHIVE=Object.freeze({
  "2026-12-09":["2146","8422","0062","7152","6747","9355","2595","8157","7123","5615","0381","7860","2451","0490","2521","0321","3337","5421","4097","7786"],
  "2026-12-10":["2358","1605","8557","7033","7246","2944","5691","8773","5595","5572","5480","1897","6621","5026","0701","6043","9645","1624","7950","8392"],
  "2026-12-11":["3291","8092","3078","2946","5952","6318","6253","1492","0500","4659","6385","1537","5473","4305","9626","6314","6101","7549","9183","1269"]
 });
 function archivedDraw(date){
  if(!Object.hasOwn(ARCHIVE,date))return null;
  return {date,numbers:[...ARCHIVE[date]],source:"Archivo histórico cotejado (A la Cabeza + Quinieleando)",verified:true,crossChecked:true,updatedAt:new Date().toISOString()};
 }
 function formatTimestamp(d=new Date()){
  return new Intl.DateTimeFormat("es-AR",{
   timeZone:"America/Argentina/Buenos_Aires",hour:"2-digit",minute:"2-digit",
   hour12:false
  }).format(d);
 }
 function toUtf8(base64){
  const bytes=Uint8Array.from(atob(String(base64).replace(/\s/g,"")),c=>c.charCodeAt(0));
  return new TextDecoder().decode(bytes);
 }
 function inspectVivi(payload,date){
  // Viví Tu Suerte utiliza 4=Nocturna para Ciudad. No confundir con
  // las cabezasDiarias (que solo ofrece el primer premio por turno).
  const night=payload?.datos?.["4"];
  if(payload?.error!==0||!night||typeof night!=="object")
   return {status:"pending",reason:"Viví Tu Suerte todavía no publicó la Nocturna."};
  const numbers=Array.from({length:20},(_,i)=>night["momento_dato_"+(i+1)]);
  if(!numbers.every(n=>typeof n==="string"&&/^\d{4}$/.test(n)))
   return {status:"pending",reason:"Viví Tu Suerte aún no tiene los 20 puestos completos."};
  return {status:"ready",draw:{
    date,numbers,verified:true,
    source:"Viví Tu Suerte · Ciudad Nocturna",
    sourceVerified:true,updatedAt:new Date().toISOString()
  }};
 }
 function inspectMirror(payload,date){
  if(!payload||payload.schema!=="mi-polla-nocturna-v1"||payload.fecha!==date||
    payload.turno!=="nocturna"||payload.estado!=="cotejado"||
    !Array.isArray(payload.numeros)||payload.numeros.length!==20||
    !payload.numeros.every(n=>typeof n==="string"&&/^\d{4}$/.test(n))||
    !Array.isArray(payload.fuentes)||new Set(payload.fuentes).size<2)
    return {status:"invalid",reason:"El respaldo independiente no está cotejado o está incompleto."};
  return {status:"ready",draw:{
    date,numbers:[...payload.numeros],source:"Mi Polla · cotejo de 2 pizarras",
    verified:true,crossChecked:true,updatedAt:new Date().toISOString(),
    referenceSources:payload.fuentes
   }};
 }
 function inspect(payload,date,core){
  if(!payload||payload.fecha!==date||!Array.isArray(payload.turnos))
   return {status:"invalid",reason:"La fecha del archivo no coincide con la consultada."};
  const turn=payload.turnos.find(x=>x.turno==="nocturna");
  if(!turn)return {status:"pending",reason:"Todavía no se publicó la Nocturna."};
  if(!Array.isArray(turn.numeros)||turn.numeros.length!==20||
   !turn.numeros.every(n=>typeof n==="string"&&/^\d{4}$/.test(n)))
   return {status:"pending",reason:"Aún no figuran los 20 premios completos."};
  if(turn.validado!==true)
   return {status:"pending",reason:"Los veinte premios existen, pero la fuente aún no los validó."};
  try{return {status:"ready",draw:core.normalizeDraw(payload,date)}}
  catch(e){return {status:"invalid",reason:String(e.message||e)}}
 }
 async function request(fetcher,url,mode,date,core,parser=inspect){
  let response;
  try{
   response=await fetcher(url,{
    cache:"no-store",
    headers:{Accept:"application/json"}
   });
  }catch(e){return {status:"error",reason:"Error de conexión: "+String(e.message||e)}}
  if(response.status===404)return {status:"not_found",reason:"Todavía no se publicó el archivo de esa fecha."};
  if(!response.ok)return {status:"error",reason:"La fuente respondió HTTP "+response.status};
  try{
   let payload=await response.json();
   if(mode==="api"&&typeof payload.content==="string"){
    payload=JSON.parse(toUtf8(payload.content));
   }
   return parser(payload,date,core);
  }catch(e){return {status:"error",reason:"No se pudo leer la respuesta: "+String(e.message||e)}}
 }
 async function loadNocturna(date,core,fetcher=fetch,now=Date.now()){
  if(!/^\d{4}-\d{2}-\d{2}$/.test(date))
   return {status:"invalid",reason:"Fecha inválida.",date};
  const crossChecked=archivedDraw(date);
  if(crossChecked)return {status:"ready",date,draw:crossChecked,channel:"archivo cotejado"};
  const stamp=encodeURIComponent(String(now));
  // Android intercepta esta URL local y obtiene directamente la API de Vivi.
  // Es el MISMO origen que la app; no depende de CORS ni de GitHub Actions.
  if(typeof location!=="undefined"&&location.hostname==="appassets.androidplatform.net"){
   const vivi=await request(fetcher,VIVI_LOCAL+date+".json?ver="+stamp,
    "raw",date,core,inspectVivi);
   if(vivi.status==="ready")
    return {status:"ready",date,draw:vivi.draw,channel:"Viví Tu Suerte"};
  }
  const raw=await request(fetcher,RAW+date+".json?ver="+stamp,"raw",date,core);
  if(raw.status==="ready")
   return {status:"ready",date,draw:raw.draw,channel:"archivo directo"};
  // A veces raw.githubusercontent.com conserva la versión previa del JSON.
  // El Contents API consulta el contenido del commit actual y permite
  // recuperar la validación más reciente sin usar datos sin confirmar.
  const api=await request(fetcher,GITHUB_API+date+".json?ref=main&ver="+stamp,
   "api",date,core);
  if(api.status==="ready"){
   const draw={...api.draw,source:"Sorteos AR · GitHub actualizado"};
   return {status:"ready",date,draw,channel:"consulta alternativa"};
  }
  // Respaldo permanente de Mi Polla, publicado únicamente cuando dos sitios
  // muestran los veinte puestos en el mismo orden.
  const mirror=await request(fetcher,MIRROR+date+".json?ver="+stamp,"raw",date,core,inspectMirror);
  if(mirror.status==="ready")
   return {status:"ready",date,draw:mirror.draw,channel:"respaldo cotejado"};
  const mirrorApi=await request(fetcher,MIRROR_API+date+".json?ref=main&ver="+stamp,
   "api",date,core,inspectMirror);
  if(mirrorApi.status==="ready")
   return {status:"ready",date,draw:mirrorApi.draw,channel:"respaldo cotejado GitHub"};
  if(raw.status==="pending"||api.status==="pending")
   return {status:"pending",date,reason:api.status==="pending"?api.reason:raw.reason,
    channels:[raw.status,api.status,mirror.status,mirrorApi.status]};
  if([raw,api,mirror,mirrorApi].every(r=>r.status==="not_found"))
   return {status:"not_found",date,reason:"Todavía no se publicó el extracto en ninguna fuente."};
  return {status:"error",date,
   reason:[raw.reason,api.reason].filter(Boolean).join(" · "),
   channels:[raw.status,api.status,mirror.status,mirrorApi.status]};
 }
 return {loadNocturna,inspect,inspectMirror,inspectVivi,formatTimestamp,archivedDraw};
});
