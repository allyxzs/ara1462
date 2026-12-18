"""Trilingual page for ARA 1462 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1462 — Climate Satellites Atlas</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 85% -10%,#14532d,transparent),radial-gradient(800px 520px at -10% 110%,#052e2b,transparent),#030f08;color:#ecfdf5;overflow-x:hidden}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#d1fae5;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#4ade80,#22d3ee);color:#052e16}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;line-height:1.05}.sub{color:#a7d7c0;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1fr 1.15fr;gap:18px;margin-top:22px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:28px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.orbits{position:relative;width:min(430px,86vw);aspect-ratio:1;margin:8px auto}
.ring{position:absolute;inset:0;border:1px dashed rgba(74,222,128,.45);border-radius:50%;animation:spin 46s linear infinite}
.ring.r2{inset:15%;border-color:rgba(34,211,238,.4);animation-duration:32s;animation-direction:reverse}
.ring.r3{inset:30%;border-color:rgba(190,242,100,.4);animation-duration:22s}
@keyframes spin{to{transform:rotate(360deg)}}
@media(prefers-reduced-motion:reduce){.ring{animation:none}}
.sentinel{position:absolute;width:16px;height:16px;border-radius:50%;background:#4ade80;border:2px solid #fff;box-shadow:0 0 16px #4ade80;transform:translate(-50%,-50%)}
.sentinel small{position:absolute;left:18px;top:-4px;white-space:nowrap;font-weight:700;font-size:12px;color:#bbf7d0}
.earth{position:absolute;inset:39%;border-radius:50%;background:radial-gradient(circle at 32% 30%,#86efac,#16a34a 45%,#075985 78%,#082f49);box-shadow:0 0 60px rgba(74,222,128,.55),inset -18px -14px 34px rgba(0,0,0,.55)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:clamp(24px,4vw,34px);display:block;color:#4ade80}.kpi span{color:#a7d7c0;font-size:12px;text-transform:uppercase;letter-spacing:.07em}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
.filters button{border:1px solid rgba(74,222,128,.5);border-radius:999px;padding:8px 14px;background:rgba(74,222,128,.08);color:#d1fae5;font-weight:700;cursor:pointer}
.filters button.on{background:#4ade80;color:#052e16}
.missions{display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:12px}
.mission{border-radius:20px;padding:16px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);min-width:0}
.mission h3{margin:0 0 6px;font-size:19px}.mission p{margin:3px 0;color:#b9e4cd;font-size:14px;line-height:1.45;overflow-wrap:anywhere}
.tag{display:inline-block;border-radius:999px;padding:3px 10px;background:rgba(74,222,128,.18);color:#86efac;font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.06em}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#03120a;color:#ecfdf5;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#4ade80,#22d3ee);color:#052e16;cursor:pointer;margin-top:12px}
.note{color:#93c5ab;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1462</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="orbits"></h2>
<div class="orbits" aria-hidden="true"><div class="ring"><span class="sentinel" style="left:50%;top:0"><small>GOES-16</small></span><span class="sentinel" style="left:100%;top:50%"><small>Himawari-9</small></span></div>
<div class="ring r2"><span class="sentinel" style="left:12%;top:16%"><small>Sentinel-2</small></span><span class="sentinel" style="left:88%;top:84%"><small>Landsat 9</small></span></div>
<div class="ring r3"><span class="sentinel" style="left:50%;top:100%"><small>ICESat-2</small></span></div>
<div class="earth"></div></div>
<p class="note" data-i18n="orbitshint"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="missions"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="variables"></span><b id="k-vars">–</b></div>
<div class="kpi"><span data-i18n="score"></span><b id="k-score">–</b></div>
<div class="kpi"><span data-i18n="median"></span><b id="k-median">–</b></div></div>
<p class="note" id="gaps"></p></section>
<section class="card"><h2 data-i18n="cards"></h2><div class="filters" id="filters"></div><div class="missions" id="cards"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Climate Satellites Atlas",subtitle:"Orbiting sentinels watching land, ocean, ice and air — a local atlas of well-known Earth-observing missions, private and offline.",orbits:"Orbiting sentinels",orbitshint:"Geostationary weather sentinels on the outer ring; sun-synchronous and low-Earth mappers inside. Rings are schematic, not to scale.",missions:"Missions",variables:"Variables",score:"Coverage score",median:"Median altitude km",cards:"Mission cards",all:"All",try:"Build your atlas",tryhint:"Paste JSON like the example ({\\"missions\\":[...]}) and analyze locally.",analyze:"Analyze",limits:"Honest limits: an educational atlas with rounded, summarized public figures. It does not replace space agencies or official climate and weather bodies.",agency:"Agency",altitude:"Altitude",revisit:"Revisit",launched:"Launched",age:"Age",years:"years",days:"days",gaps:"Revisit gaps vs 3-day target",none:"none",ok:"Atlas updated.",err:"Invalid JSON or missions.",land:"Land",ocean:"Ocean",ice:"Ice",atmosphere:"Atmosphere",gravity:"Gravity",soil:"Soil moisture",weather:"Weather"},
pt:{title:"Atlas de Satélites do Clima",subtitle:"Sentinelas em órbita vigiando terra, oceano, gelo e ar — atlas local de missões conhecidas de observação da Terra, privado e offline.",orbits:"Sentinelas em órbita",orbitshint:"Sentinelas meteorológicas geoestacionárias no anel externo; mapeadores heliossíncronos e de órbita baixa por dentro. Anéis esquemáticos, sem escala.",missions:"Missões",variables:"Variáveis",score:"Pontuação de cobertura",median:"Altitude mediana km",cards:"Fichas de missões",all:"Todas",try:"Monte seu atlas",tryhint:"Cole JSON como o exemplo ({\\"missions\\":[...]}) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: atlas educacional com dados públicos resumidos e arredondados. Não substitui agências espaciais nem órgãos oficiais de clima e meteorologia.",agency:"Agência",altitude:"Altitude",revisit:"Revisita",launched:"Lançamento",age:"Idade",years:"anos",days:"dias",gaps:"Lacunas de revisita vs meta de 3 dias",none:"nenhuma",ok:"Atlas atualizado.",err:"JSON ou missões inválidos.",land:"Terra",ocean:"Oceano",ice:"Gelo",atmosphere:"Atmosfera",gravity:"Gravidade",soil:"Umidade do solo",weather:"Tempo"},
es:{title:"Atlas de Satélites del Clima",subtitle:"Centinelas en órbita vigilando tierra, océano, hielo y aire — atlas local de misiones conocidas de observación de la Tierra, privado y sin conexión.",orbits:"Centinelas en órbita",orbitshint:"Centinelas meteorológicos geoestacionarios en el anillo exterior; cartógrafos heliosíncronos y de órbita baja dentro. Anillos esquemáticos, sin escala.",missions:"Misiones",variables:"Variables",score:"Puntuación de cobertura",median:"Altitud mediana km",cards:"Fichas de misiones",all:"Todas",try:"Crea tu atlas",tryhint:"Pega JSON como el ejemplo ({\\"missions\\":[...]}) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: atlas educativo con datos públicos resumidos y redondeados. No sustituye a las agencias espaciales ni a los organismos oficiales de clima y meteorología.",agency:"Agencia",altitude:"Altitud",revisit:"Revisita",launched:"Lanzamiento",age:"Edad",years:"años",days:"días",gaps:"Brechas de revisita vs meta de 3 días",none:"ninguna",ok:"Atlas actualizado.",err:"JSON o misiones no válidos.",land:"Tierra",ocean:"Océano",ice:"Hielo",atmosphere:"Atmósfera",gravity:"Gravedad",soil:"Humedad del suelo",weather:"Tiempo"}};
let lang=localStorage.getItem("ara1462-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,filter="all";
const VARS=["land","ocean","ice","atmosphere","gravity","soil","weather"];
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-vars").textContent=d.variables_covered+"/"+d.variables_total;
 document.getElementById("k-score").textContent=d.coverage_score;
 document.getElementById("k-median").textContent=d.median_altitude_km;
 document.getElementById("gaps").textContent=t.gaps+": "+(d.revisit_gaps.length?d.revisit_gaps.map(g=>t[g.variable]+" ("+(g.fastest_revisit_days===null?t.none:g.fastest_revisit_days+" "+t.days)+")").join(" · "):t.none);
 document.getElementById("filters").innerHTML=["all"].concat(VARS).map(v=>'<button data-filter="'+v+'" class="'+(filter===v?"on":"")+'">'+t[v==="all"?"all":v]+'</button>').join("");
 document.querySelectorAll("[data-filter]").forEach(b=>b.onclick=()=>{filter=b.dataset.filter;render();});
 const list=d.missions.filter(m=>filter==="all"||m.variable===filter);
 document.getElementById("cards").innerHTML=list.map(m=>'<article class="mission"><span class="tag">'+t[m.variable]+'</span><h3>'+m.name+'</h3><p>'+t.agency+': '+m.agency+' · '+m.orbit+'</p><p>'+t.altitude+': '+m.altitude_km+' km · '+t.revisit+': '+m.revisit_days+' '+t.days+'</p><p>'+t.launched+': '+m.launch_year+' · '+t.age+': '+m.age_years+' '+t.years+'</p></article>').join("");}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1462-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/atlas",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); filter="all"; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({missions:[{name:"Landsat 9",agency:"NASA",variable:"land",orbit:"sun-synchronous",altitude_km:705,revisit_days:16,launch_year:2021}]},null,2);
apply();
</script></body></html>
"""
