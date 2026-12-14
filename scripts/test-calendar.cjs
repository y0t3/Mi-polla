"use strict";
const assert=require("node:assert/strict");
const C=require("../polla-core.js");
const R=require("../results-source.js");
const week="2026-12-07";
const actual=["2026-12-07","2026-12-09","2026-12-10","2026-12-11","2026-12-12"];
assert.deepEqual(C.weekDates(week),actual);
assert.equal(C.dayLabel("2026-12-12"),"Sábado");
assert.equal(C.validSchedule(week,actual),true);
assert.equal(C.validSchedule(week,[...actual.slice(0,4),"2026-12-13"]),false);
assert.deepEqual(C.compensatedDates(week,1),actual);
assert.deepEqual(C.weekDates("2026-12-14"),
 ["2026-12-14","2026-12-15","2026-12-16","2026-12-17","2026-12-18"]);
const custom={"2026-12-21":C.compensatedDates("2026-12-21",2)};
assert.deepEqual(C.weekDates("2026-12-21",custom),
 ["2026-12-21","2026-12-22","2026-12-24","2026-12-25","2026-12-26"]);
assert.equal(C.nextEligibleDraw(new Date("2026-12-08T19:00:00Z"),{}),"2026-12-09");
assert.equal(C.nextEligibleDraw(new Date("2026-12-12T19:00:00Z"),{}),"2026-12-12");
assert.equal(C.nextEligibleDraw(new Date("2026-12-13T01:00:00Z"),{}),"2026-12-14");
assert.equal(C.nextEligibleDraw(new Date("2026-12-23T19:00:00Z"),{},custom),"2026-12-24");
const draw=nums=>({numbers:nums});
const mon=draw(["6249","1265","6126","4423","8885","1063","8138","1604","3350","6844","4325","3926","1976","7945","7928","3856","9415","9915","3372","0445"]);
const wed=draw(R.archivedDraw("2026-12-09").numbers);
const thu=draw(R.archivedDraw("2026-12-10").numbers);
const fri=draw(R.archivedDraw("2026-12-11").numbers);
const sat=draw(["6513","1313","2526","7766","6623","9342","8417","0757","5359","6900","6216","5822","0614","0149","2790","5140","2393","3136","2573","2164"]);
const fakeTuesday=draw(Array(20).fill("9932"));
const draws={"2026-12-07":mon,"2026-12-08":fakeTuesday,"2026-12-09":wed,
 "2026-12-10":thu,"2026-12-11":fri,"2026-12-12":sat};
const picks=["25","52","38","83","18","81","23","32","59","95"];
const rec=C.createWeek(week,picks,week);
const result=C.evaluate(rec,draws);
assert.equal(result.hitCount,9,"Debe cerrar en nueve números fijos");
assert.deepEqual(result.pending,["32"],"El martes 8 (falso) debe ser ignorado");
assert.deepEqual(result.dayReport.map(x=>x.date),actual);
assert.deepEqual(result.dayReport.map(x=>x.accumulated),[3,6,6,9,9]);
assert.deepEqual(result.dayReport.map(x=>x.newHits.sort()),
 [["23","25","38"],["52","81","95"],[],["18","59","83"],[]]);
const first=C.firstSeen(week,draws);
assert.equal(first["59"].dayIndex,3);
assert.equal(first["13"].dayIndex,4,"El sábado se colorea como quinta jornada");
assert.equal(first["32"],undefined,"La Nocturna ficticia del feriado no cuenta");
const hypothetical=C.appendSwap(rec,draws,"32","13","2026-12-12");
assert.equal(C.evaluate(hypothetical,draws).hitCount,10);
assert.equal(C.evaluate(rec,draws).hitCount,9,"El original no se modifica");
assert.throws(()=>C.appendSwap(rec,draws,"32","13","2026-12-08"),
 /jornada válida/);
const override={"2026-12-07":Array.from({length:5},(_,i)=>C.offsetDate(week,i))};
assert.equal(C.evaluate(rec,draws,null,override).hitCount,9,
 "En un calendario explícito normal, el 32 falso sí cuenta pero pierde el sábado");
assert.equal(R.archivedDraw("2026-12-10").crossChecked,true);
assert.equal(R.archivedDraw("2026-12-10").verified,true);
assert.equal(R.archivedDraw("2026-12-10").numbers.length,20);
assert.equal(R.archivedDraw("2026-12-15"),null);
console.log("✓ Semana 7–12: feriado omitido, sábado compensatorio, 9/10 real, colores, calendario futuro, respaldo.");
