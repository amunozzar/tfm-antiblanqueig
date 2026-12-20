# ruff: noqa: E501
"""Bloc 10b (D27): pàgina del quadre de comandament (HTML, CSS i JavaScript en un sol fitxer)."""

HTML = r"""<!doctype html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Detecció de blanqueig en flux</title>
<style>
:root{color-scheme:light;--surface-1:#ffffff;--surface-2:#f4f6f9;--surface-3:#e6eaf0;--line:#cdd4dd;
--fons:#eceff3;--marca:#13294b;--marca-fosc:#0c1d36;--marca-text:#c9d5e4;--enllac:#1f5fa8;--actiu-fons:#13294b;--actiu-text:#ffffff;
--text-primary:#1d2733;--text-secondary:#5a6573;--s1:#257de0;--s2:#f47230;--s3:#00b894;
--s4:#f2a600;--s7:#6a4ce2;--up:#ec4647;--down:#257de0;--ok:#0aac23;--crit:#dc3c3d;
--t1:#84b9f3;--t2:#338ced;--t3:#2370cd;--t4:#1757ac;--t5:#0e3d7e;
--f-blau:#257de0;--f-rosa:#e24d8b;--f-lila:#b4a4f5;--f-groc:#f2a600;--f-verd:#008a17;--f-taronja:#f47230}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--surface-1:#171d25;
--surface-2:#1e252f;--surface-3:#232c38;--line:#313b48;--fons:#11161d;--marca:#13294b;--marca-fosc:#0c1d36;--marca-text:#b7c6d9;
--enllac:#7fb0ea;--actiu-fons:#2c4f86;--actiu-text:#ffffff;--text-primary:#e6ebf1;--text-secondary:#9aa6b4;
--s1:#338ced;--s2:#e76624;--s3:#00a888;--s4:#d28e05;--s7:#9887ef;--up:#eb6263;--down:#338ced;--ok:#0aac23;
--crit:#dc3c3d;--t1:#1757ac;--t2:#2370cd;--t3:#338ced;--t4:#6aabf1;--t5:#b6d5f8;
--f-blau:#539af2;--f-rosa:#e9609e;--f-lila:#7f57d1;--f-groc:#bf8f34;--f-verd:#2b8a36;--f-taronja:#e76624}}
*{box-sizing:border-box}
body{margin:0;background:var(--surface-1)}
.viz-root{background:var(--surface-1);color:var(--text-primary);
font:14px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;max-width:1320px;
margin:0 auto;padding:20px 16px 48px}
h1{font-size:22px;margin:0 0 2px}h2{font-size:15px;margin:0 0 8px}h3{font-size:13.5px;margin:14px 0 6px}
.sub,.nota{color:var(--text-secondary);font-size:12px;margin:0 0 10px}
a{color:var(--s1)}a.compte{color:inherit;text-decoration:underline dotted;text-underline-offset:2px}
.barra{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:12px 0}
.pill{padding:3px 10px;border-radius:12px;background:var(--surface-2);font-weight:600}
.pill.viu::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;
background:var(--ok);margin-right:6px;animation:batec 1.2s infinite}
@keyframes batec{50%{opacity:.25}}
.rellotge{font-variant-numeric:tabular-nums;font-size:18px;font-weight:600}
button{font:inherit;border:1px solid var(--line);background:var(--surface-2);
color:var(--text-primary);border-radius:6px;padding:3px 10px;cursor:pointer}
button.actiu{border-color:var(--s1);box-shadow:inset 0 0 0 1px var(--s1)}
button.petit{font-size:12px;padding:1px 8px}
select,input{font:inherit;font-size:12.5px;color:var(--text-primary);background:var(--surface-1);
border:1px solid var(--line);border-radius:6px;padding:3px 6px}
input[type=number]{width:110px}input[type=search]{width:190px}
.progres{height:6px;background:var(--surface-2);border-radius:3px;overflow:hidden;margin:4px 0 12px}
.progres div{height:100%;width:0;background:var(--s1);transition:width .4s}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:14px}
.kpi{background:var(--surface-2);border-radius:8px;padding:10px 12px}
.kpi b{display:block;font-size:22px;font-weight:600;font-variant-numeric:tabular-nums}
.kpi span{color:var(--text-secondary);font-size:12px}
.kpis.petits .kpi b{font-size:17px}
.fix{position:sticky;top:0;z-index:4;background:var(--surface-1);margin:4px 0 14px;border-bottom:1px solid var(--line)}
.pestanyes{display:flex;gap:4px;border-bottom:1px solid var(--line)}
.navega{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;padding:6px 0;font-size:12.5px}
.navega button:disabled{opacity:.4;cursor:default}
.cami{color:var(--text-secondary);display:flex;flex-wrap:wrap;gap:3px;align-items:center}
.cami a{color:var(--text-secondary);text-decoration:none;padding:1px 7px;border-radius:9px;background:var(--surface-2)}
.cami a.actual{color:var(--text-primary);font-weight:600;box-shadow:inset 0 0 0 1px var(--line)}
.cami a:not(.actual):hover{color:var(--text-primary);box-shadow:inset 0 0 0 1px var(--s1)}
.cami a.endavant{opacity:.6;font-style:italic}
.kpi.enllac{cursor:pointer}.kpi.enllac:hover{box-shadow:inset 0 0 0 1px var(--s1)}
.latencia-tx{font-size:12.5px;margin:2px 0 8px}.latencia-tx table{max-width:360px}
.regla{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;padding:5px 0;border-bottom:1px solid var(--line);font-size:12.5px}
.regla small{display:block;color:var(--text-secondary)}.regla .tag{align-self:start;margin-top:2px}
#raons .segment{margin:0 0 8px}
.modes{display:flex;flex-wrap:wrap;gap:4px;align-items:center;font-size:12px;color:var(--text-secondary);margin:0 0 6px}
.obre-comptes{display:flex;flex-wrap:wrap;gap:6px;margin:-4px 0 10px}
.revisio{background:var(--surface-2);border-radius:6px;padding:8px 10px;margin:0 0 10px;font-size:12.5px;display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center}
.revisio b{flex-basis:100%}.revisio details{flex-basis:100%}.revisio ol{margin:4px 0;padding-left:20px}
button.perill{color:var(--crit);border-color:var(--crit)}button.perill:disabled{opacity:.45}
.avis{border:1px solid var(--crit);border-radius:6px;padding:8px 12px;margin:6px 0;font-size:12.5px}.avis p{margin:6px 0 0}
.avis input{font:inherit;padding:3px 6px;border:1px solid var(--line);border-radius:4px;background:var(--surface-1);color:var(--text-primary)}
.ajuda{background:var(--surface-2);border-radius:6px;padding:8px 12px;margin:0 0 10px;font-size:12.5px;columns:2}
.ajuda kbd{display:inline-block;min-width:22px;text-align:center;padding:0 5px;margin-right:6px;border:1px solid var(--line);border-radius:4px;background:var(--surface-1);font:inherit;font-weight:600}.revisio label{display:flex;gap:6px;align-items:center}
.revisio textarea{flex-basis:100%;font:inherit;padding:4px 6px;border:1px solid var(--line);border-radius:4px;background:var(--surface-1);color:var(--text-primary);resize:vertical}
td.rev{text-align:center;white-space:nowrap}td.rev input{cursor:pointer;width:15px;height:15px;vertical-align:middle}
tr.revisada td{color:var(--text-secondary)}
.pestanyes a{padding:7px 14px;color:var(--text-secondary);text-decoration:none;
border-bottom:2px solid transparent;font-weight:600;margin-bottom:-1px}
.pestanyes a.actiu{color:var(--text-primary);border-bottom-color:var(--s1)}
.filtres{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:0 0 10px;
font-size:12.5px;color:var(--text-secondary)}
.filtres label{display:flex;gap:6px;align-items:center}
[hidden]{display:none !important}
.segment{display:flex;flex-wrap:wrap;gap:4px}
.segment .n{color:var(--text-secondary);font-variant-numeric:tabular-nums;margin-left:4px}
.graella2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:14px;margin-bottom:14px}
.graella2.iguals{grid-template-columns:minmax(0,1.4fr) minmax(0,1fr)}
.panell,#detall,#fitxa-compte{scroll-margin-top:96px}
.panell{background:var(--surface-1);border:1px solid var(--line);border-radius:8px;padding:12px 14px;margin-bottom:14px}
.graella2 .panell{margin-bottom:0}
.cap-detall{display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap}
table{border-collapse:collapse;width:100%;font-size:12.5px}
th,td{text-align:left;padding:5px 6px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--text-secondary);font-weight:600;background:var(--surface-1);position:sticky;top:0}
th.n{text-align:right}td.h{white-space:nowrap}
td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
th.ord{cursor:pointer;user-select:none}th.ord.actiu::after{content:" \25BE"}
th.ord.actiu.asc::after{content:" \25B4"}
tr.clic{cursor:pointer}tr.clic:hover,tr.sel{background:var(--surface-2)}
.cua{max-height:430px;overflow-y:auto}
.fitxa{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:18px}
td.comptes small{display:block;color:var(--text-secondary);font-size:11.5px;margin-top:2px}
.tag{display:inline-block;padding:0 6px;border-radius:9px;font-size:11px;background:var(--surface-2);white-space:nowrap}
.tag.si{outline:1px solid var(--crit)}
.xip{display:inline-flex;align-items:center;gap:4px;padding:0 6px 0 4px;margin:0 3px 2px 0;
border-radius:9px;background:var(--surface-2);font-size:11px;white-space:nowrap}
.xip i{width:8px;height:8px;border-radius:50%;display:inline-block}
.sistemes{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:8px 0}
.sistema{display:grid;grid-template-columns:10px minmax(0,1fr) auto auto;gap:6px;align-items:center;
background:var(--surface-2);border-radius:6px;padding:5px 8px;font-size:12.5px}
.sistema .punt{width:8px;height:8px;border-radius:50%}
.sistema small{color:var(--text-secondary);font-weight:400}
.condicio{background:var(--surface-2);border-radius:6px;padding:6px 8px;margin:6px 0 10px;font-size:12.5px}
.rao{display:grid;grid-template-columns:minmax(0,1fr) 130px 50px;gap:8px;align-items:center;
padding:4px 0;border-bottom:1px solid var(--line);font-size:12.5px}
.rao small{display:block;color:var(--text-secondary)}
.rao.context{cursor:pointer}.rao.context:hover{background:var(--surface-2)}
.graf svg{display:block;background:var(--surface-2);border-radius:8px}
.llegenda{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:11.5px;color:var(--text-secondary);margin:6px 0}
.llegenda span{display:inline-flex;align-items:center;gap:2px}
.llegenda svg{vertical-align:middle;margin-right:4px;flex:none}
.accions{min-height:22px;font-size:12.5px;margin:6px 0}
.forma{background:var(--surface-2);border-radius:6px;padding:8px 10px;margin-top:10px;font-size:12.5px}
.forma ul{margin:4px 0;padding-left:18px}.forma p{margin:4px 0 0}
.etiq-aresta{font-size:11px;fill:var(--text-primary);paint-order:stroke;stroke:var(--surface-2);stroke-width:3px}
.nom-node{font-size:10.5px;fill:var(--text-primary);paint-order:stroke;stroke:var(--surface-2);stroke-width:3px;pointer-events:none}
g.aresta.ressalta path.visible{stroke-width:7px}
.eix{stroke:var(--text-secondary);stroke-width:1}
.grid{stroke:var(--line);stroke-width:1}
.tick{fill:var(--text-secondary);font-size:11px}
.etiq{fill:var(--text-primary);font-size:12px}
.tip{position:fixed;pointer-events:none;background:var(--surface-1);color:var(--text-primary);
border:1px solid var(--line);border-radius:6px;padding:5px 8px;font-size:12px;white-space:pre-line;
box-shadow:0 2px 8px rgba(0,0,0,.15);max-width:360px;z-index:5}
details summary{cursor:pointer;color:var(--text-secondary);font-size:12px;margin-top:6px}
.resultats{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}
.rao .tag{margin-left:4px}
@media (max-width:900px){.graella2,.graella2.iguals,.fitxa{grid-template-columns:1fr}.sistemes{grid-template-columns:1fr}}

/* Aparença d'eina interna d'una entitat financera: banda institucional, rectes, filets fins i taules denses. */
body{background:var(--fons);color:var(--text-primary);font:13.5px/1.45 "Segoe UI","Helvetica Neue",Arial,sans-serif}
.viz-root{background:transparent;font:inherit;padding:16px 20px 28px}
a{color:var(--enllac)}
:focus-visible{outline:2px solid var(--enllac);outline-offset:1px}
.capcalera{background:var(--marca);color:#ffffff;border-bottom:3px solid var(--marca-fosc)}
.capcalera .utilitats{max-width:1320px;margin:0 auto;padding:7px 20px;display:flex;justify-content:space-between;gap:12px;
flex-wrap:wrap;font-size:12px;color:var(--marca-text);border-bottom:1px solid rgba(255,255,255,.12)}
.capcalera .utilitats b{color:#ffffff;font-weight:600}
.capcalera h1{max-width:1320px;margin:0 auto;padding:22px 20px 4px;text-align:center;font-size:32px;line-height:1.15;
font-weight:600;letter-spacing:.2px;color:#ffffff}
.capcalera .sub{max-width:760px;margin:0 auto;padding:0 20px 20px;text-align:center;font-size:13.5px;color:var(--marca-text)}
.rail{background:var(--surface-1);border-bottom:1px solid var(--line)}
.rail .barra{max-width:1320px;margin:0 auto;padding:8px 20px}
.pill{border-radius:2px;border:1px solid var(--line);background:var(--surface-2);font-size:12.5px}
.rellotge{font-size:17px}
button{border-radius:2px;background:var(--surface-1);border-color:var(--line)}
button:hover:not(:disabled){background:var(--surface-2)}
button.actiu{background:var(--actiu-fons);color:var(--actiu-text);border-color:var(--actiu-fons);box-shadow:none}
button.actiu .n,button.actiu small{color:inherit}
select,input{border-radius:2px}
.kpis{gap:8px}
.kpi{background:var(--surface-1);border:1px solid var(--line);border-top:3px solid var(--marca);border-radius:2px;padding:9px 12px}
.kpi b{font-size:23px}
.kpi.enllac:hover{box-shadow:none;border-color:var(--enllac);border-top-color:var(--enllac)}
.fix{background:var(--fons);border-bottom:none}
.pestanyes{background:var(--surface-1);border:1px solid var(--line);padding:0 6px;gap:0}
.pestanyes a{padding:9px 16px;border-bottom:3px solid transparent}
.pestanyes a.actiu{border-bottom-color:var(--marca);color:var(--text-primary)}
.navega{padding:6px 2px}
.cami a{border-radius:2px;background:var(--surface-1);border:1px solid var(--line)}
.panell{border-radius:2px;padding:12px 14px}
.panell>h2:first-child,.panell>.cap-detall:first-child{margin:-12px -14px 10px;padding:8px 14px;background:var(--surface-3);
border-bottom:1px solid var(--line)}
.panell>h2:first-child,.panell>.cap-detall h2{font-size:14px;margin-bottom:0}
.panell>.cap-detall:first-child{align-items:center}
th{background:var(--surface-3);color:var(--text-primary)}
tbody tr:nth-child(even) td,table tr:nth-child(even) td{background:color-mix(in srgb,var(--surface-2) 70%,transparent)}
tr.clic:hover td,tr.sel td{background:color-mix(in srgb,var(--enllac) 12%,var(--surface-1))}
.tag,.xip{border-radius:2px}
.sistema,.condicio,.revisio,.forma,.ajuda{border-radius:2px;border:1px solid var(--line)}
.graf>svg{border-radius:2px;border:1px solid var(--line)}
.avis{border-radius:2px}
.tip{border-radius:2px}
.peu{max-width:1320px;margin:0 auto;padding:14px 20px 26px;border-top:1px solid var(--line);text-align:center;
font-size:12px;color:var(--text-secondary)}
.peu b{color:var(--text-primary);font-weight:600}
@media (max-width:700px){.capcalera h1{font-size:25px}.capcalera .utilitats{justify-content:center}}
</style>
</head>
<body>
<header class="capcalera">
<div class="utilitats"><span>Unitat de Prevenció del Blanqueig de Capitals. Monitoratge de transaccions</span>
<span>Analista: <b>Ainhoa Muñoz Zarate</b></span></div>
<h1>Detecció de blanqueig en flux</h1>
<p class="sub">Model servit: comb_s6_e6 (e4_s6 i l'E6 combinats), lots d'un minut i llindar de
validació per a 240 alertes al dia. Dades sintètiques (IBM AML HI-Small, plec F3).</p>
</header>
<div class="rail"><div class="barra">
<span id="fase" class="pill">Connectant</span>
<span class="rellotge" id="rellotge"></span>
<span id="controls"></span>
</div></div>
<main class="viz-root">
<div class="progres" id="progres"><div></div></div>
<section class="kpis" id="kpis"></section>
<div class="fix">
<nav class="pestanyes">
<a href="#alertes" data-vista="alertes">Alertes</a>
<a href="#comptes" data-vista="comptes">Comptes</a>
<a href="#sistema" data-vista="sistema">Sistema i rendiment</a>
</nav>
<div class="navega">
<button class="petit" id="enrere" disabled title="Torna a la vista anterior (també Alt i fletxa esquerra)">&larr; Enrere</button>
<button class="petit" id="endavant" disabled title="Ves a la vista següent">Endavant &rarr;</button>
<span class="cami" id="cami"></span>
</div>
</div>

<section id="vista-alertes">
<div class="filtres"><span>Sistema</span><div class="segment" id="sel-model"></div></div>
<div class="filtres">
<label>Format <select id="f-format"><option value="">Tots</option></select></label>
<label>Període <select id="f-periode">
<option value="tot">Tot el període</option><option value="1">Darrera hora</option>
<option value="6">Darreres 6 h</option><option value="24">Darreres 24 h</option></select></label>
<label>Import mínim (USD) <input id="f-minim" type="number" min="0" step="1000"></label>
<label>Compte <input id="f-compte" type="search" placeholder="part de l'identificador"></label>
<label id="l-etiqueta" hidden>Etiqueta <select id="f-etiqueta">
<option value="">Totes</option><option value="blanqueig">Blanqueig o injectat</option>
<option value="licita">Lícites (falsos positius)</option><option value="injectat">Patrons injectats</option>
</select></label>
<label title="Probabilitat calibrada del sistema triat (comb_s6_e6 si la selecció en combina diversos)">Confiança <select id="f-confianca">
<option value="">Totes</option><option value="0.5">Probabilitat &ge; 0,5</option><option value="0.8">Probabilitat &ge; 0,8</option>
<option value="0.95">Probabilitat &ge; 0,95</option><option value="top10">Les 10 % amb més puntuació</option></select></label>
<label>Revisió <select id="f-revisio">
<option value="">Totes</option><option value="pendent">Pendents de revisar</option><option value="investigada">Investigades</option>
<option value="sospitosa">Sospitoses (es comuniquen)</option><option value="falsa_alarma">Falses alarmes</option></select></label>
<label id="l-cec" hidden title="Amaga les etiquetes per revisar les alertes sense saber la resposta"><input type="checkbox" id="f-cec"> Revisió a cegues</label>
<span id="xip-hora"></span>
<button class="petit" id="f-neteja">Neteja els filtres</button>
</div>
<div class="panell"><h2 id="titol-hores"></h2>
<p class="nota" id="nota-hores"></p>
<div id="grafic-sel"></div></div>
<div class="panell"><div class="cap-detall"><h2>Cua d'alertes</h2><span class="nota" id="recompte"></span></div>
<p class="nota">Fes clic en una alerta per obrir-ne la fitxa (a sota) i en una capçalera per ordenar. Els xips diuen quins sistemes hi alerten.
Amb el teclat: J i K per passar d'una alerta a l'altra, I per marcar-la com a investigada, S o F per al resultat; prem ? per veure totes les dreceres.</p>
<div class="ajuda" id="ajuda-teclat" hidden></div>
<div class="cua" id="caixa-cua"><table id="cua"></table></div>
<p><button class="petit" id="mes" hidden>Mostra'n més</button></p></div>
<div class="panell" id="detall"><h2>Fitxa de la transacció</h2>
<p class="nota">Tria una alerta de la cua.</p></div>
</section>

<section id="vista-comptes" hidden>
<div class="panell"><h2>Cerca un compte</h2>
<div class="filtres"><input id="cerca-compte" type="search" placeholder="identificador del compte (almenys 2 caràcters)"></div>
<div class="resultats" id="resultats-cerca"></div></div>
<div class="panell" id="fitxa-compte" hidden></div>
<div class="panell"><h2>Comptes amb més alertes</h2>
<p class="nota" id="nota-comptes"></p><table id="taula-comptes"></table></div>
</section>

<section id="vista-sistema" hidden>
<section class="graella2 iguals">
<div class="panell"><h2>Alertes per hora de comb_s6_e6</h2>
<p class="nota">Les darreres 48 hores simulades. La línia marca la capacitat dels analistes
(240 alertes al dia, 10 per hora).</p>
<div id="grafic-hores"></div>
<details><summary>Taula de dades</summary><div id="taula-hores"></div></details></div>
<div class="panell"><h2>Alertes per sistema</h2>
<p class="nota">Les mateixes transaccions puntuades en paral·lel pels quatre sistemes. Fes clic en un sistema per veure'n les alertes.</p>
<div id="grafic-models"></div></div>
</section>
<div class="panell" id="panell-revisions"><h2>Revisions de l'analista</h2><div id="cos-revisions"></div></div>
<div class="panell" id="panell-latencia"><h2>Latència</h2>
<p class="nota">El temps fins a la decisió d'una transacció és l'espera fins que es tanca el seu lot d'un minut
més el càlcul del lot. Com que les marques de temps són al minut, l'espera és d'uns 60 s; el càlcul és la part
que depèn del sistema. La regla AK de D27 demana que el p95 del temps fins a la decisió no passi de 120 s.</p>
<section class="kpis petits" id="kpis-latencia"></section>
<section class="graella2 iguals">
<div><h3>Càlcul per etapa (mediana i p95)</h3><div id="grafic-etapes"></div></div>
<div><h3>Càlcul de cada lot</h3><div id="grafic-lots"></div></div>
</section>
<details><summary>Taula de dades (mil·lisegons per lot)</summary><table id="latencia"></table></details></div>
<section class="panell" id="retro" hidden></section>
</section>

<section id="vista-patro" hidden></section>
<div class="tip" id="tip" hidden></div>
</main>
<footer class="peu">Treball Final de Màster del Màster universitari en Ciència de Dades de la Universitat Oberta de Catalunya.
Autora: <b>Ainhoa Muñoz Zarate</b>. Entorn de demostració amb dades sintètiques: no conté cap dada de clients reals.</footer>
<script>
let DADES = /*DADES*/null;
const NS = "http://www.w3.org/2000/svg";
const SERVIT = "comb_s6_e6";
const MODELS = [SERVIT, "e4_s6", "e6", "regles"];
const SELECCIONS = [...MODELS, "comunes", "qualsevol"];
const NOM = {comb_s6_e6: "comb_s6_e6", e4_s6: "e4_s6", e6: "E6", regles: "regles E0",
  comunes: "comunes als tres models", qualsevol: "qualsevol sistema"};
const CURT = {comb_s6_e6: "comb", e4_s6: "e4", e6: "E6", regles: "regles"};
// «de» davant de cada sistema, amb l'apostrofació i la contracció del català.
const DE = {comb_s6_e6: "de comb_s6_e6", e4_s6: "d'e4_s6", e6: "de l'E6", regles: "de les regles E0",
  comunes: "dels tres models", qualsevol: "de qualsevol sistema"};
const COLOR = {comb_s6_e6: "var(--s1)", e4_s6: "var(--s2)", e6: "var(--s3)", regles: "var(--s4)"};
const FLAG = {comb_s6_e6: "alerta_comb", e4_s6: "alerta_e4", e6: "alerta_e6", regles: "alerta_regles"};
const FASES = {preparant: "Preparant", escalfant: "Preparant l'estat dels comptes",
  directe: "En directe", avaluant: "Avaluant", acabat: "Acabat", rapida: "Processant"};
const ETAPES = {variables: "Variables", e4_puntuacio: "Puntuació e4_s6",
  gnn_preparacio: "E6: atributs i ports", gnn_puntuacio: "E6: graf i puntuació",
  combinacio: "Combinació", calibratge: "Calibratge", regles: "Regles E0",
  explicacio: "Explicació", emmagatzematge: "Base de dades", actualitzacio: "Actualització"};
const S = {estat: null, fase: null, ultim: 0, tx: new Map(), model: SERVIT,
  filtres: {format: "", periode: "tot", minim: "", compte: "", etiqueta: "", confianca: "", revisio: "", hora: null},
  ordre: {clau: "lot", desc: true}, limit: 100, seleccio: null, raons: null,
  cache: new Map(), canvis: true, formats: "", colorGraf: "alerta", hist: [], pos: -1, rev: new Map(), revCarregades: false,
  cec: false, obert: null, llistaActual: [], substitueix: false, histLocal: []};

// Utilitats

function nombre(x, d) {
  if (x === null ? true : (x === undefined ? true : Number.isNaN(Number(x)))) { return ""; }
  return Number(x).toLocaleString("ca-ES", {minimumFractionDigits: d, maximumFractionDigits: d});
}
const COMPACTE = new Intl.NumberFormat("ca-ES", {notation: "compact", maximumFractionDigits: 1});
function compacte(x) { return COMPACTE.format(x); }
function prob(p) { return (p === null ? true : p === undefined) ? "" : (p > 0.95 ? "> 0,95" : nombre(p, 3)); }
function esc(t) {
  return String((t === null ? true : t === undefined) ? "" : t).replace(/&/g, "&amp;")
    .replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}
function el(nom, atributs) {
  const e = document.createElementNS(NS, nom);
  for (const k in atributs) { e.setAttribute(k, atributs[k]); }
  return e;
}
function tip(ev, text) {
  const t = document.getElementById("tip");
  t.hidden = false; t.textContent = text;
  const x = Math.min(ev.clientX + 14, window.innerWidth - 370);
  t.style.left = x + "px"; t.style.top = (ev.clientY + 14) + "px";
}
function amaga() { document.getElementById("tip").hidden = true; }
function barra(x, y, w, h, r) {
  r = Math.min(r, w / 2, h);
  const b = y + h;
  return "M" + x + "," + b + " V" + (y + r) + " Q" + x + "," + y + " " + (x + r) + "," + y +
    " H" + (x + w - r) + " Q" + (x + w) + "," + y + " " + (x + w) + "," + (y + r) + " V" + b + " Z";
}
function barraAvall(x, y, w, h, r) {
  r = Math.min(r, w / 2, h);
  const b = y + h;
  return "M" + x + "," + y + " V" + (b - r) + " Q" + x + "," + b + " " + (x + r) + "," + b +
    " H" + (x + w - r) + " Q" + (x + w) + "," + b + " " + (x + w) + "," + (b - r) + " V" + y + " Z";
}
function amplada(caixa, defecte) {
  const w = caixa.clientWidth;
  return w > 200 ? Math.round(w) : defecte;
}
function hash(s) {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) { h = Math.imul(h ^ s.charCodeAt(i), 16777619); }
  return (h >>> 0) / 4294967296;
}
function horaLot(lot) { return new Date(lot * 1000).toISOString().slice(5, 16).replace("T", " "); }
function etiquetaHora(h) { return new Date(h * 1000).toISOString().slice(5, 13).replace("T", " ") + "h"; }
function enllacCompte(c) {
  return "<a class='compte' href='#comptes/" + encodeURIComponent(c) + "'>" + esc(c) + "</a>";
}
function curt(id) { return id.length > 13 ? id.slice(0, 5) + "\u2026" + id.slice(-4) : id; }
function xip(m) {
  return "<span class='xip'><i style='background:" + COLOR[m] + "'></i>" + CURT[m] + "</span>";
}
function xipsTx(t) { return MODELS.filter(m => t.models[m] !== undefined).map(xip).join(""); }
function xipsFlags(r) { return MODELS.filter(m => r[FLAG[m]] > 0).map(xip).join(""); }
function qualsevol(llista) { return llista.some(Boolean); }

async function api(cami, parametres) {
  if (DADES) {
    const r = DADES.respostes[cami + "/" + parametres.id];
    return r === undefined ? null : r;
  }
  const qs = new URLSearchParams(parametres).toString();
  const r = await fetch("/api/" + cami + (qs ? "?" + qs : ""), {cache: "no-store"});
  return r.ok ? r.json() : null;
}

// Alertes en memòria (agrupades per transacció)

function afegeixAlertes(llista) {
  for (const a of llista) {
    S.ultim = Math.max(S.ultim, a.id_alerta);
    let t = S.tx.get(a.id);
    if (!t) {
      t = {id: a.id, lot: a.lot, ts: a.ts, origen: a.origen, desti: a.desti,
        import_usd: a.import_usd, format: a.format, p_e4: a.p_e4, p_e6: a.p_e6,
        p_comb: a.p_comb, punts: a.punts, models: {}, etiqueta: null, tipologia: null, patro: null};
      S.tx.set(a.id, t);
    }
    t.models[a.model] = {id_alerta: a.id_alerta, puntuacio: a.puntuacio,
      probabilitat: a.probabilitat, motiu: a.motiu};
    if (a.etiqueta !== null) { t.etiqueta = a.etiqueta; t.tipologia = a.tipologia; }
    if (a.patro !== null) { t.patro = a.patro; }
  }
  if (llista.length) { S.canvis = true; }
}
async function carregaAlertes() {
  if (DADES) { if (S.tx.size === 0) { afegeixAlertes(DADES.alertes); } return; }
  const noves = await api("alertes", {des_de: S.ultim});
  if (noves) { afegeixAlertes(noves); }
}
function comuna(t) { return MODELS.slice(0, 3).every(m => t.models[m] !== undefined); }
function pertany(t, m) {
  if (m === "comunes") { return comuna(t); }
  if (m === "qualsevol") { return true; }
  return t.models[m] !== undefined;
}
function puntuacio(t, m) {
  if (m === "e4_s6") { return t.models.e4_s6 ? t.models.e4_s6.probabilitat : null; }
  if (m === "e6") { return t.p_e6; }
  if (m === "regles") { return t.punts; }
  return t.p_comb;
}
function textPuntuacio(t, m) {
  const v = puntuacio(t, m);
  if (m === "e6") { return nombre(v, 3); }
  if (m === "regles") { return nombre(v, 0); }
  return prob(v);
}
function capPuntuacio(m) {
  if (m === "e6") { return "Probabilitat (E6)"; }
  if (m === "regles") { return "Punts de regles"; }
  if (m === "e4_s6") { return "Probabilitat (e4_s6)"; }
  return "Probabilitat (comb)";
}
function motiu(t, m) {
  const ordre = m === "e4_s6" ? ["e4_s6", SERVIT, "regles"] :
    (m === "regles" ? ["regles", SERVIT, "e4_s6"] : [SERVIT, "e4_s6", "regles"]);
  for (const k of ordre) {
    if (t.models[k] ? t.models[k].motiu : false) { return t.models[k].motiu; }
  }
  return "l'E6 no té explicació en directe; obre la fitxa per veure'n el veïnatge";
}
function etiquetaTx(t) {
  if (t.patro) { return "<span class='tag si'>Injectat " + esc(t.patro) + "</span>"; }
  if (t.etiqueta === 1) { return "<span class='tag si'>Blanqueig</span> <small>" + esc(t.tipologia) + "</small>"; }
  if (t.etiqueta === 0) { return "<span class='tag'>Lícita</span>"; }
  return "";
}
function filtra(ambHora, ambPeriode) {
  const f = S.filtres, sortida = [];
  const q = f.compte.trim().toUpperCase();
  const lotMax = S.estat ? Number(S.estat.lot_max) : 0;
  for (const t of S.tx.values()) {
    if (!pertany(t, S.model)) { continue; }
    if (f.format !== "" && t.format !== f.format) { continue; }
    if (f.minim !== "" && t.import_usd < Number(f.minim)) { continue; }
    if (q !== "" && !t.origen.toUpperCase().includes(q) && !t.desti.toUpperCase().includes(q)) { continue; }
    if (ambPeriode && f.periode !== "tot" && t.lot <= lotMax - Number(f.periode) * 3600) { continue; }
    if (ambHora && f.hora !== null && Math.floor(t.lot / 3600) * 3600 !== f.hora) { continue; }
    if (f.etiqueta === "blanqueig" && !(t.etiqueta === 1 ? true : t.patro !== null)) { continue; }
    if (f.etiqueta === "licita" && !(t.etiqueta === 0 && t.patro === null)) { continue; }
    if (f.etiqueta === "injectat" && t.patro === null) { continue; }
    if (f.revisio !== "" && !compleixRevisio(S.rev.get(t.id), f.revisio)) { continue; }
    if (llindarConfianca() !== null) {
      const v = puntuacio(t, S.model);
      if (v === null ? true : v < llindarConfianca()) { continue; }
    }
    sortida.push(t);
  }
  if (f.confianca === "top10" && sortida.length) {
    // Les 10 % amb més puntuació de la selecció (amb tots els altres filtres aplicats).
    const n = Math.ceil(0.1 * sortida.length);
    return sortida.sort((a, b) => valorOrdre(puntuacio(b, S.model)) - valorOrdre(puntuacio(a, S.model))).slice(0, n);
  }
  return sortida;
}
function valorOrdre(v) { return v === null ? -Infinity : v; }
function llindarConfianca() {
  const c = S.filtres.confianca;
  // A les regles la puntuació són punts, no una probabilitat: només s'hi aplica «les 10 %».
  return c === "" ? null : (c === "top10" ? null : (S.model === "regles" ? null : Number(c)));
}
function compleixRevisio(r, filtre) {
  const inv = r ? r.investigada : false;
  if (filtre === "pendent") { return !inv; }
  if (filtre === "investigada") { return inv; }
  return r ? r.resultat === filtre : false;
}
function ordena(llista) {
  const {clau, desc} = S.ordre, s = desc ? -1 : 1;
  const valor = t => clau === "import" ? t.import_usd : (clau === "puntuacio" ? puntuacio(t, S.model) : t.lot);
  return llista.sort((a, b) => {
    const va = valor(a), vb = valor(b);
    const x = (va === null ? -Infinity : va), y = (vb === null ? -Infinity : vb);
    return x !== y ? s * (x - y) : b.id - a.id;
  });
}

// Capçalera comuna

function kpis(e) {
  const l = e.latencia ? e.latencia : {};
  const retard = (e.lot_produit !== null) && (e.lot_processat !== null) ?
    Math.max(0, (Number(e.lot_produit) - Number(e.lot_processat)) / 60) : null;
  const k = [
    ["Transaccions analitzades", nombre(e.transaccions, 0)],
    ["Alertes de comb_s6_e6", nombre(e.alertes, 0)],
    ["Alertes per dia", nombre(e.alertes_dia, 0)],
    ["Ús de la capacitat (240 al dia)", nombre(100 * e.us_capacitat, 0) + " %"],
    ["Temps fins a la decisió (p95)", nombre(l.decisio_p95_s, 1) + " s", true],
    ["Càlcul d'un lot (p95)", nombre(l.lot_p95_ms, 0) + " ms", true]];
  if (retard !== null) { k.push(["Lots pendents de processar", nombre(retard, 0), true]); }
  document.getElementById("kpis").innerHTML = k.map(([t, v, enllac]) =>
    "<div class='kpi" + (enllac ? " enllac' title='Obre el detall de la latència" : "") + "'><b>" + v + "</b><span>" + t + "</span></div>").join("");
  document.querySelectorAll("#kpis .kpi.enllac").forEach(d => d.onclick = () => {
    location.hash = "#sistema";
    setTimeout(() => document.getElementById("panell-latencia").scrollIntoView({block: "start"}), 50);
  });
}
function controls(e) {
  const c = document.getElementById("controls");
  if (!DADES && e.fase === "acabat" && !e.control) {
    c.innerHTML = "<span class='nota'>Execució acabada: no hi ha cap rellotge per accelerar. Per veure-la en marxa amb 1\u00D7, 10\u00D7, 60\u00D7 o 600\u00D7: " +
      "<code>.\\tasks.ps1 bloc10 directe --dispositiu cpu --velocitat 60</code></span>";
    return;
  }
  if (DADES ? true : (!e.control ? true : e.fase === "acabat")) { c.textContent = ""; return; }
  const v = e.control.velocitat, p = e.control.pausa, mx = e.control.maxim;
  const clau = v + "-" + p + "-" + mx;
  if (c.dataset.clau === clau) { return; }
  c.dataset.clau = clau;
  c.innerHTML = "<button id='pausa'>" + (p ? "Continua" : "Pausa") + "</button> " +
    [1, 10, 60, 600].map(x => "<button data-v='" + x + "' class='" + (x === v && !mx ? "actiu" : "") +
    "'>" + x + "\u00D7</button>").join(" ") + " <button id='maxim' class='" + (mx ? "actiu" : "") +
    "' title='Tan de pressa com el servei pot processar els lots, sense acumular-ne de pendents'>M\u00E0xim</button>" +
    " <span class='nota'>" + (mx ? "Al ritme del servei: cada minut simulat entra quan s'ha processat l'anterior" : "Minuts simulats per minut real") + "</span>";
  c.querySelector("#pausa").onclick = () => ordre({accio: p ? "continua" : "pausa"});
  c.querySelector("#maxim").onclick = () => ordre({accio: "maxim"});
  c.querySelectorAll("button[data-v]").forEach(b => b.onclick = () =>
    ordre({accio: "velocitat", valor: Number(b.dataset.v)}));
}
async function ordre(o) {
  await fetch("/api/control", {method: "POST", body: JSON.stringify(o)});
  refresca();
}
function pintaComu(e) {
  const f = document.getElementById("fase");
  const pausa = e.control ? e.control.pausa : false;
  f.textContent = pausa ? "En pausa" : (FASES[e.fase] ? FASES[e.fase] : e.fase);
  f.classList.toggle("viu", e.fase === "directe" && !pausa);
  document.getElementById("rellotge").textContent = e.rellotge ? "Hora simulada: " + e.rellotge : "";
  const pr = document.getElementById("progres");
  pr.style.display = e.fase === "escalfant" ? "block" : "none";
  pr.firstElementChild.style.width = Math.round(100 * e.progres) + "%";
  // En directe les etiquetes no es mostren (refresca() torna a llegir les alertes quan acaba).
  document.getElementById("l-etiqueta").hidden = e.fase !== "acabat" ? true : S.cec;
  document.getElementById("l-cec").hidden = e.fase !== "acabat";
  kpis(e); controls(e);
}

// Gràfics de barres

function hores48(llista) {
  const e = S.estat;
  if (!e ? true : e.lot_max === null) { return []; }
  const final = Math.floor(e.lot_max / 3600) * 3600;
  const inici = Math.max(Math.floor(e.lot_min / 3600) * 3600, final - 47 * 3600);
  const n = new Map();
  for (const t of llista) {
    const h = Math.floor(t.lot / 3600) * 3600;
    n.set(h, (n.has(h) ? n.get(h) : 0) + 1);
  }
  const sortida = [];
  for (let h = inici; h <= final; h += 3600) { sortida.push({h: h, n: n.has(h) ? n.get(h) : 0}); }
  return sortida;
}
function graficHores(caixa, hores, op) {
  caixa.textContent = "";
  const W = amplada(caixa, 760), H = op.alt ? op.alt : 220, E = 34, B = 26, T = 10;
  const svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img",
    "aria-label": "Alertes per hora"});
  const maxim = Math.max(op.capacitat ? 12 : 4, ...hores.map(h => h.n));
  const y = v => T + (H - T - B) * (1 - v / maxim);
  for (const v of [0, Math.round(maxim / 2), maxim]) {
    svg.append(el("line", {x1: E, x2: W, y1: y(v), y2: y(v), class: "grid"}));
    const t = el("text", {x: E - 6, y: y(v) + 4, "text-anchor": "end", class: "tick"});
    t.textContent = v; svg.append(t);
  }
  const n = Math.max(hores.length, 48), pas = (W - E) / n, ample = Math.max(pas - 2, 1);
  hores.forEach((h, i) => {
    const x = E + i * pas + 1, alt = (H - T - B) * h.n / maxim;
    const obert = op.enCurs && i === hores.length - 1;
    const apagat = op.seleccionada !== null && op.seleccionada !== undefined && op.seleccionada !== h.h;
    if (alt > 0) {
      svg.append(el("path", {d: barra(x, y(h.n), ample, alt, 4), fill: op.color ? op.color : "var(--s1)",
        "fill-opacity": obert ? 0.45 : (apagat ? 0.3 : 1)}));
    }
    const zona = el("rect", {x: E + i * pas, y: T, width: pas, height: H - T - B, fill: "transparent",
      style: op.clic ? "cursor:pointer" : ""});
    zona.addEventListener("mousemove", ev => tip(ev, etiquetaHora(h.h) + ": " + h.n + " alertes" +
      (obert ? " (hora en curs)" : "") + (op.clic ? "\nfes clic per filtrar aquesta hora" : "")));
    zona.addEventListener("mouseleave", amaga);
    if (op.clic) { zona.addEventListener("click", () => op.clic(h.h)); }
    svg.append(zona);
    if (i % 6 === 0) {
      const t = el("text", {x: x, y: H - 8, class: "tick"});
      t.textContent = etiquetaHora(h.h); svg.append(t);
    }
  });
  if (op.capacitat) {
    svg.append(el("line", {x1: E, x2: W, y1: y(10), y2: y(10), stroke: "var(--text-secondary)",
      "stroke-dasharray": "4 4", "pointer-events": "none"}));
  }
  svg.append(el("line", {x1: E, x2: W, y1: H - B, y2: H - B, class: "eix"}));
  caixa.append(svg);
}
function graficModels(models) {
  const caixa = document.getElementById("grafic-models");
  caixa.textContent = "";
  const W = amplada(caixa, 420), fila = 34, H = models.length * fila + 6, E = 150;
  const svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img",
    "aria-label": "Alertes per sistema"});
  const maxim = Math.max(1, ...models.map(m => m.alertes));
  models.forEach((m, i) => {
    const y = i * fila + 6, w = (W - E - 60) * m.alertes / maxim;
    const g = el("g", {style: "cursor:pointer"});
    g.append(el("rect", {x: 0, y: y - 4, width: W, height: fila - 2, fill: "transparent"}));
    const nom = el("text", {x: 0, y: y + 17, class: "etiq"});
    nom.textContent = m.nom; g.append(nom);
    if (w > 0) {
      const r = Math.min(4, w);
      g.append(el("path", {fill: COLOR[m.model], d: "M" + E + "," + y + " H" +
        (E + w - r) + " Q" + (E + w) + "," + y + " " + (E + w) + "," + (y + r) + " V" +
        (y + 22 - r) + " Q" + (E + w) + "," + (y + 22) + " " + (E + w - r) + "," + (y + 22) +
        " H" + E + " Z"}));
    }
    const v = el("text", {x: E + w + 6, y: y + 16, class: "etiq"});
    v.textContent = nombre(m.alertes, 0); g.append(v);
    g.addEventListener("click", () => { canviaModel(m.model); location.hash = "#alertes"; });
    svg.append(g);
  });
  caixa.append(svg);
}
function graficFlux(caixa, files) {
  caixa.textContent = "";
  if (!files.length) { return; }
  const per = new Map(files.map(f => [f.h, f]));
  const hores = [];
  for (let h = files[0].h; h <= files[files.length - 1].h; h += 3600) {
    hores.push(per.has(h) ? per.get(h) : {h: h, entrades: 0, sortides: 0, n_entrades: 0, n_sortides: 0, alertes: 0});
  }
  const W = amplada(caixa, 760), H = 200, E = 52, T = 14, B = 22, mig = T + (H - T - B) / 2;
  const svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img",
    "aria-label": "Entrades i sortides per hora"});
  const maxim = Math.max(1, ...hores.map(h => Math.max(h.entrades, h.sortides)));
  const esc_ = v => (H - T - B) / 2 * v / maxim;
  for (const [v, yy] of [[maxim, mig - esc_(maxim)], [0, mig], [maxim, mig + esc_(maxim)]]) {
    svg.append(el("line", {x1: E, x2: W, y1: yy, y2: yy, class: v === 0 ? "eix" : "grid"}));
    const t = el("text", {x: E - 6, y: yy + 4, "text-anchor": "end", class: "tick"});
    t.textContent = v === 0 ? "0" : compacte(v); svg.append(t);
  }
  const n = Math.max(hores.length, 24), pas = (W - E) / n, ample = Math.max(pas - 2, 1);
  hores.forEach((h, i) => {
    const x = E + i * pas + 1;
    if (h.entrades > 0) {
      const a = esc_(h.entrades);
      svg.append(el("path", {d: barra(x, mig - a, ample, a, 3), fill: "var(--s1)"}));
    }
    if (h.sortides > 0) {
      const a = esc_(h.sortides);
      svg.append(el("path", {d: barraAvall(x, mig, ample, a, 3), fill: "var(--s2)"}));
    }
    if (h.alertes > 0) {
      svg.append(el("circle", {cx: x + ample / 2, cy: T - 6, r: 3.5, fill: "var(--crit)"}));
    }
    const zona = el("rect", {x: E + i * pas, y: 0, width: pas, height: H - B, fill: "transparent"});
    zona.addEventListener("mousemove", ev => tip(ev, etiquetaHora(h.h) + "\nentrades: " +
      nombre(h.entrades, 2) + " USD (" + h.n_entrades + ")\nsortides: " + nombre(h.sortides, 2) +
      " USD (" + h.n_sortides + ")" + (h.alertes ? "\ntransaccions amb alerta: " + h.alertes : "")));
    zona.addEventListener("mouseleave", amaga);
    svg.append(zona);
    if (i % 6 === 0) {
      const t = el("text", {x: x, y: H - 6, class: "tick"});
      t.textContent = etiquetaHora(h.h); svg.append(t);
    }
  });
  caixa.append(svg);
  const ll = document.createElement("div");
  ll.className = "llegenda";
  ll.innerHTML = "<span><svg width='12' height='12'><rect width='12' height='12' rx='2' fill='var(--s1)'/></svg>Entrades (cap amunt)</span>" +
    "<span><svg width='12' height='12'><rect width='12' height='12' rx='2' fill='var(--s2)'/></svg>Sortides (cap avall)</span>" +
    "<span><svg width='10' height='10'><circle cx='5' cy='5' r='4' fill='var(--crit)'/></svg>Hora amb alguna alerta</span>";
  caixa.append(ll);
}

// Gràfic del moviment de diners

function clauAresta(a) { return a.origen + "\u0001" + a.desti; }
function alertaVisible(a) {
  if (MODELS.includes(S.model)) { return a.alertes[S.model] > 0; }
  if (S.model === "comunes") { return MODELS.slice(0, 3).every(m => a.alertes[m] > 0); }
  return qualsevol(MODELS.map(m => a.alertes[m] > 0));
}
function dibuixaGraf(caixa, g, op) {
  caixa._G = {nodes: new Map(), arestes: new Map(), op: op, ini: g.ini, fi: g.fi,
    seleccio: null, omeses: g.omeses, relacions: g.relacions, ampliats: new Set(),
    ampliades: new Set(), arestaSel: null, original: g};
  afegeixAGraf(caixa._G, g);
  redibuixa(caixa);
}
function afegeixAGraf(G, g, ambCentres) {
  // ambCentres: false quan s'amplia, perquè els comptes centrals continuïn sent els de la fitxa.
  const centres = ambCentres === undefined ? true : ambCentres;
  for (const n of g.nodes) {
    const v = G.nodes.get(n.id);
    if (v) { v.centre = v.centre ? true : (centres && n.centre); } else { G.nodes.set(n.id, {id: n.id, centre: centres && n.centre}); }
  }
  for (const a of g.arestes) {
    const k = clauAresta(a), v = G.arestes.get(k);
    if (!v) { G.arestes.set(k, a); }
    // La mateixa parella vista en una finestra més àmplia: es queda la que té més transferències,
    // però conserva el paper que tenia al gràfic (transacció de la fitxa, context, cicle i posterior).
    else if (a.n > v.n) { G.arestes.set(k, {...a, focus: v.focus, context: v.context, cicle: v.cicle, posterior: v.posterior}); }
  }
}
function disposa(nodes, arestes, W, H, fixos) {
  const per = new Map(nodes.map(n => [n.id, n]));
  const veins = new Map(nodes.map(n => [n.id, []]));
  for (const a of arestes) {
    if (a.origen !== a.desti) { veins.get(a.origen).push(a.desti); veins.get(a.desti).push(a.origen); }
  }
  let nous = 0;
  for (const n of nodes) {
    const f = fixos[n.id];
    if (f) { n.x = f[0] * W; n.y = f[1] * H; n.fix = true; continue; }
    n.fix = false;
    if (n.x === undefined) {
      nous++;
      const v = veins.get(n.id).map(i => per.get(i)).find(p => p.x !== undefined);
      const ang = 2 * Math.PI * hash(n.id), rad = v ? 45 + 35 * hash(n.id + "r") : Math.min(W, H) * 0.38;
      n.x = (v ? v.x : W / 2) + Math.cos(ang) * rad;
      n.y = (v ? v.y : H / 2) + Math.sin(ang) * rad;
    }
  }
  if (!nous) { return; }
  const k = Math.max(40, Math.sqrt(W * H / Math.max(nodes.length, 1)) * 0.6);
  const passos = 320, m = 30;
  for (let it = 0; it < passos; it++) {
    const temp = 16 * (1 - it / passos) + 0.3;
    for (const n of nodes) { n.dx = 0; n.dy = 0; }
    for (let i = 0; i < nodes.length; i++) {
      for (let j = i + 1; j < nodes.length; j++) {
        const a = nodes[i], b = nodes[j];
        let vx = a.x - b.x, vy = a.y - b.y, d = Math.hypot(vx, vy);
        if (d < 0.01) { vx = hash(a.id + b.id) - 0.5; vy = 0.5 - hash(b.id + a.id); d = Math.hypot(vx, vy); }
        const f = k * k / d;
        a.dx += vx / d * f; a.dy += vy / d * f; b.dx -= vx / d * f; b.dy -= vy / d * f;
      }
    }
    for (const e of arestes) {
      if (e.origen === e.desti) { continue; }
      const a = per.get(e.origen), b = per.get(e.desti);
      const vx = a.x - b.x, vy = a.y - b.y, d = Math.max(Math.hypot(vx, vy), 0.01), f = d * d / k;
      a.dx -= vx / d * f; a.dy -= vy / d * f; b.dx += vx / d * f; b.dy += vy / d * f;
    }
    for (const n of nodes) {
      if (n.fix) { continue; }
      n.dx += (W / 2 - n.x) * k * 0.004; n.dy += (H / 2 - n.y) * k * 0.006;
      const d = Math.hypot(n.dx, n.dy);
      if (d > 0) { const p = Math.min(d, temp); n.x += n.dx / d * p; n.y += n.dy / d * p; }
      n.x = Math.max(m, Math.min(W - m, n.x)); n.y = Math.max(m - 6, Math.min(H - m, n.y));
    }
  }
}
const MODES_GRAF = {alerta: "Alertes", sentit: "Sentit dels diners", temps: "Moment"};
// Sense gris, negre ni vermell. Els cinc colors del mode «alertes» passen la comprovació de daltonisme
// per a totes les parelles (validador de dataviz, superfície clara i fosca); el mode «sentit» n'usa quatre.
const COLOR_FLETXA = {focus: "var(--f-blau)", entre: "var(--f-lila)", crit: "var(--f-rosa)",
  altre: "var(--f-lila)", ctx: "var(--f-groc)", gris: "var(--f-verd)", entra: "var(--f-blau)", surt: "var(--f-groc)",
  t1: "var(--t1)", t2: "var(--t2)", t3: "var(--t3)", t4: "var(--t4)", t5: "var(--t5)"};
function algunaAlerta(a) { return qualsevol(MODELS.map(m => a.alertes[m] > 0)); }
function classeFletxa(a, mode, centres, G, temps) {
  if (mode === "sentit") {
    const co = centres.has(a.origen), cd = centres.has(a.desti);
    if (co && cd) { return "entre"; }
    if (cd) { return "entra"; }
    return co ? "surt" : "gris";
  }
  if (mode === "temps") {
    const k = temps.max > temps.min ? Math.min(4, Math.floor(5 * (a.primer - temps.min) / (temps.max - temps.min + 1))) : 4;
    return "t" + (k + 1);
  }
  if (a.focus && G.op.transaccio) { return "focus"; }
  if (a.context) { return "ctx"; }
  if (alertaVisible(a)) { return "crit"; }
  return algunaAlerta(a) ? "altre" : "gris";
}
function redibuixa(caixa) {
  const G = caixa._G;
  // L'alçada creix amb el nombre de comptes: un gràfic de quatre comptes no necessita tot el llenç.
  const alcada = Math.round(Math.min(G.nodes.size > 30 ? 900 : 520, Math.max(240, 150 + 9 * G.nodes.size),
    (G.W ? G.W : 680) * (G.nodes.size > 30 ? 1.1 : 0.66)));
  if (!G.W) { G.W = amplada(caixa, 680); }
  G.H = Math.max(G.H ? G.H : 0, alcada);
  const W = G.W, H = G.H;
  const nodes = [...G.nodes.values()], arestes = [...G.arestes.values()];
  for (const n of nodes) { n.entrades = 0; n.sortides = 0; n.alertes = 0; n.pes = 0; }
  for (const a of arestes) {
    const o = G.nodes.get(a.origen), d = G.nodes.get(a.desti);
    const k = alertaVisible(a) ? Math.max(...MODELS.map(m => a.alertes[m])) : 0;
    o.sortides += a.total; d.entrades += a.total; o.alertes += k;
    if (o !== d) { d.alertes += k; }
  }
  for (const n of nodes) { n.pes = n.entrades + n.sortides; }
  disposa(nodes, arestes, W, H, G.op.fixos ? G.op.fixos : {});
  const centres = new Set(nodes.filter(n => n.centre).map(n => n.id));
  const modes = Object.keys(MODES_GRAF).filter(m => m !== "sentit" ? true : centres.size > 0);
  const mode = modes.includes(S.colorGraf) ? S.colorGraf : "alerta";
  const temps = {min: Math.min(...arestes.map(a => a.primer)), max: Math.max(...arestes.map(a => a.primer))};
  caixa.textContent = "";
  const sel = document.createElement("div");
  sel.className = "modes";
  const ampliat = G.ampliades.size > 0 ? true : G.ampliats.size > 0;
  sel.innerHTML = (ampliat ? "<button class='petit' data-inicial='1' title='Treu les ampliacions i torna al gràfic de la transacció'>Torna al gràfic inicial</button> " : "") +
    "<span>Color de les fletxes:</span>" + modes.map(m => "<button class='petit" + (m === mode ? " actiu" : "") +
    "' data-mode='" + m + "'>" + MODES_GRAF[m] + "</button>").join("");
  const inicial = sel.querySelector("button[data-inicial]");
  if (inicial) { inicial.onclick = () => dibuixaGraf(caixa, G.original, G.op); }
  sel.querySelectorAll("button[data-mode]").forEach(b => b.onclick = () => {
    S.colorGraf = b.dataset.mode;
    document.querySelectorAll(".graf").forEach(c => { if (c._G) { redibuixa(c); } });
  });
  caixa.append(sel);
  const svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img",
    "aria-label": "Moviment de diners entre comptes"});
  const defs = el("defs", {});
  for (const [nom, color] of Object.entries(COLOR_FLETXA)) {
    const mk = el("marker", {id: "fl-" + nom + caixa.id, viewBox: "0 0 10 10", refX: 8, refY: 5,
      markerWidth: 8, markerHeight: 8, markerUnits: "userSpaceOnUse", orient: "auto"});
    mk.append(el("path", {d: "M0,0 L10,5 L0,10 Z", style: "fill:" + color}));
    defs.append(mk);
  }
  svg.append(defs);
  const maxTotal = Math.max(1, ...arestes.map(a => a.total));
  const claus = new Set(arestes.map(clauAresta));
  const radi = n => n.centre ? 9 : 6.5;
  const capaArestes = el("g", {}), capaMarques = el("g", {}), capaNodes = el("g", {});
  const presents = new Set();
  let ambPunt = false;
  for (const a of arestes) {
    const o = G.nodes.get(a.origen), d = G.nodes.get(a.desti);
    const w = (a.focus ? 1.5 : 1) * (1.2 + 4.3 * Math.log1p(a.total) / Math.log1p(maxTotal));
    const tipus = classeFletxa(a, mode, centres, G, temps);
    presents.add(tipus);
    let cami, mx, my;
    if (o === d) {
      const r = radi(o);
      cami = "M" + (o.x - 5) + "," + (o.y - r) + " C" + (o.x - 34) + "," + (o.y - 48) + " " +
        (o.x + 34) + "," + (o.y - 48) + " " + (o.x + 5) + "," + (o.y - r - 2);
      mx = o.x; my = o.y - 40;
    } else {
      const dx = d.x - o.x, dy = d.y - o.y, len = Math.max(Math.hypot(dx, dy), 1);
      const corba = claus.has(a.desti + "\u0001" + a.origen) ? 0.2 : 0.06;
      const cx = (o.x + d.x) / 2 - dy / len * len * corba, cy = (o.y + d.y) / 2 + dx / len * len * corba;
      const u1x = cx - o.x, u1y = cy - o.y, l1 = Math.max(Math.hypot(u1x, u1y), 1);
      const u2x = d.x - cx, u2y = d.y - cy, l2 = Math.max(Math.hypot(u2x, u2y), 1);
      const sx = o.x + u1x / l1 * (radi(o) + 1), sy = o.y + u1y / l1 * (radi(o) + 1);
      const ex = d.x - u2x / l2 * (radi(d) + 3), ey = d.y - u2y / l2 * (radi(d) + 3);
      cami = "M" + sx + "," + sy + " Q" + cx + "," + cy + " " + ex + "," + ey;
      mx = 0.25 * sx + 0.5 * cx + 0.25 * ex; my = 0.25 * sy + 0.5 * cy + 0.25 * ey;
    }
    const g = el("g", {class: "aresta", "data-ids": " " + a.ids.join(" ") + " ", style: "cursor:pointer"});
    if (G.arestaSel === clauAresta(a)) {
      g.append(el("path", {d: cami, fill: "none", stroke: "var(--f-taronja)", "stroke-opacity": 0.55,
        "stroke-width": w + 8, "stroke-linecap": "round"}));
    }
    if (a.focus && mode !== "alerta") {
      g.append(el("path", {d: cami, fill: "none", stroke: "var(--f-blau)", "stroke-opacity": 0.3,
        "stroke-width": w + 6, "stroke-linecap": "round"}));
    }
    g.append(el("path", {d: cami, fill: "none", class: "visible", stroke: COLOR_FLETXA[tipus], "stroke-width": w,
      "stroke-opacity": tipus === "gris" ? 0.6 : 0.95, "stroke-dasharray": a.posterior ? "6 4" : "none",
      "marker-end": "url(#fl-" + tipus + caixa.id + ")"}));
    g.append(el("path", {d: cami, fill: "none", stroke: "transparent", "stroke-width": 12}));
    const alertes = MODELS.filter(m => a.alertes[m] > 0).map(m => NOM[m] + " " + a.alertes[m]).join(", ");
    const text = a.origen + " a " + a.desti + "\n" + a.n + (a.n === 1 ? " transferència, " : " transferències, ") +
      nombre(a.total, 2) + " USD\n" + (a.n === 1 ? a.ts_primer : a.ts_primer + " a " + a.ts_darrer) +
      (alertes ? "\nalertes: " + alertes : "\nsense alerta de cap sistema") + (a.context ? "\ncontext de l'explicació de l'E6" : "") +
      (a.cicle ? "\nforma part del cicle de tornada" : "") + (a.posterior ? "\nposterior a la transacció" : "") +
      (a.focus ? "\naquesta és la transacció de la fitxa" : (DADES ? "\nfes clic per veure'n les transaccions" :
        (G.ampliades.has(clauAresta(a)) ? "\nja ampliada" : "\nfes clic per afegir al gràfic el veïnatge dels dos comptes")));
    g.addEventListener("mousemove", ev => tip(ev, text));
    g.addEventListener("mouseleave", amaga);
    g.addEventListener("click", () => seleccionaAresta(caixa, a));
    capaArestes.append(g);
    if (mode !== "alerta" && alertaVisible(a)) {
      ambPunt = true;
      capaMarques.append(el("circle", {cx: mx, cy: my, r: 4, fill: "var(--f-rosa)", stroke: "var(--surface-2)",
        "stroke-width": 2, "pointer-events": "none"}));
    }
    if (a.focus) {
      const t = el("text", {x: mx, y: my - 12, "text-anchor": "middle", class: "etiq-aresta"});
      t.textContent = compacte(a.total) + " USD"; capaMarques.append(t);
    }
  }
  const etiquetats = new Set(nodes.filter(n => !n.centre).sort((a, b) => b.pes - a.pes)
    .slice(0, nodes.length <= 14 ? nodes.length : 6).map(n => n.id));
  for (const n of nodes) {
    const r = radi(n);
    const g = el("g", {style: "cursor:pointer"});
    if (G.seleccio === n.id) {
      g.append(el("circle", {cx: n.x, cy: n.y, r: r + 5, fill: "none", stroke: "var(--f-taronja)", "stroke-width": 2}));
    }
    const ampliatN = !n.centre && G.ampliats.has(n.id);
    g.append(el("circle", {cx: n.x, cy: n.y, r: ampliatN ? r + 1.5 : r, fill: n.centre ? "var(--f-blau)" : (ampliatN ? "var(--f-lila)" : "var(--surface-1)"),
      stroke: n.alertes > 0 ? "var(--f-rosa)" : "var(--f-verd)", "stroke-width": n.centre ? 3 : 2}));
    g.append(el("circle", {cx: n.x, cy: n.y, r: r + 6, fill: "transparent"}));
    const text = n.id + "\nrep " + nombre(n.entrades, 2) + " USD i paga " + nombre(n.sortides, 2) +
      " USD dins el gràfic" + (n.alertes ? "\ntransaccions amb alerta: " + n.alertes : "") +
      "\nun clic: accions; doble clic: obre la fitxa del compte";
    g.addEventListener("mousemove", ev => tip(ev, text));
    g.addEventListener("mouseleave", amaga);
    g.addEventListener("click", () => clicNode(caixa, n.id));
    capaNodes.append(g);
    if (n.centre ? true : etiquetats.has(n.id)) {
      const t = el("text", {x: n.x, y: n.y + r + 12, "text-anchor": "middle", class: "nom-node",
        "font-weight": n.centre ? 600 : 400});
      t.textContent = n.centre ? n.id : curt(n.id); capaNodes.append(t);
    }
  }
  svg.append(capaArestes, capaMarques, capaNodes);
  caixa.append(svg);
  const de = DE[S.model];
  const ll = document.createElement("div");
  ll.className = "llegenda";
  const linia = (tipus, dash) => "<svg width='26' height='10'><line x1='0' y1='5' x2='26' y2='5' stroke='" +
    COLOR_FLETXA[tipus] + "' stroke-width='3'" + (dash ? " stroke-dasharray='5 3'" : "") + "/></svg>";
  const entrada = (tipus, text) => presents.has(tipus) ? "<span>" + linia(tipus) + text + "</span>" : "";
  let h = "";
  if (mode === "alerta") {
    h += entrada("focus", "La transacció de la fitxa") + entrada("crit", "Amb alerta " + de) +
      entrada("altre", "Amb alerta només d'altres sistemes") + entrada("ctx", "Context de l'explicació de l'E6") +
      entrada("gris", "Sense alerta de cap sistema");
  } else if (mode === "sentit") {
    h += entrada("entre", "Entre els comptes centrals") + entrada("entra", "Entra als comptes centrals") +
      entrada("surt", "Surt dels comptes centrals") + entrada("gris", "Entre altres comptes");
  } else {
    h += "<span>Més antiga (" + esc(horaLot(temps.min)) + ") <svg width='75' height='10' style='margin:0 4px'>" +
      ["t1", "t2", "t3", "t4", "t5"].map((t, i) => "<rect x='" + (i * 15) + "' y='1' width='14' height='8' rx='2' fill='" + COLOR_FLETXA[t] + "'/>").join("") +
      "</svg> més recent (" + esc(horaLot(temps.max)) + "): primera transferència de cada parella</span>";
  }
  if (ambPunt) {
    h += "<span><svg width='12' height='12'><circle cx='6' cy='6' r='4' fill='var(--f-rosa)'/></svg>Amb alerta " + de + "</span>";
  }
  if (G.op.transaccio) { h += "<span>" + linia("gris", true) + "Tota posterior a la transacció</span>"; }
  h += "<span>Gruix: import total de la parella</span>" +
    (centres.size ? "<span><svg width='12' height='12'><circle cx='6' cy='6' r='5' fill='var(--f-blau)'/></svg>Comptes centrals</span>" : "") +
    "<span><svg width='12' height='12'><circle cx='6' cy='6' r='4.5' fill='var(--surface-1)' stroke='var(--f-rosa)' stroke-width='2'/></svg>Compte amb alertes " + de + "</span>" +
    "<span><svg width='12' height='12'><circle cx='6' cy='6' r='4.5' fill='var(--surface-1)' stroke='var(--f-verd)' stroke-width='2'/></svg>Compte sense alertes</span>" +
    (G.ampliats.size ? "<span><svg width='12' height='12'><circle cx='6' cy='6' r='5' fill='var(--f-lila)'/></svg>Compte ampliat</span>" : "") +
    (G.arestaSel ? "<span><svg width='26' height='10'><line x1='0' y1='5' x2='26' y2='5' stroke='var(--f-taronja)' stroke-opacity='.55' stroke-width='8'/></svg>Fletxa seleccionada</span>" : "");
  ll.innerHTML = h;
  caixa.append(ll);
  const info = document.createElement("p");
  info.className = "nota";
  info.textContent = "Es mostren " + arestes.length + " relacions (parelles de comptes)" +
    (G.omeses > 0 ? " de " + G.relacions + (G.op.transaccio ? ": primer la transacció, el context de l'E6, el cicle i les que tenen alertes, i després per import" :
      ": primer les que tenen alertes i després per import") : "") +
    ". Passa el ratolí per sobre d'una fletxa o d'un compte per veure'n el detall. " +
    (DADES ? "" : "Fes clic en una fletxa per afegir al gràfic els moviments dels seus dos comptes (el gràfic va creixent); ") +
    "fes doble clic en un compte per obrir-ne la fitxa.";
  caixa.append(info);
  const acc = document.createElement("div");
  acc.className = "accions";
  caixa.append(acc);
}
function clicNode(caixa, id) {
  const G = caixa._G, ara = Date.now();
  // Doble clic fet a mà: el primer clic torna a dibuixar el gràfic i el navegador perd el dblclick.
  if (G.seleccio === id && ara - (G.tClic ? G.tClic : 0) < 450) { location.hash = "#comptes/" + encodeURIComponent(id); return; }
  G.tClic = ara;
  seleccionaNode(caixa, id);
}
function seleccionaNode(caixa, id) {
  const G = caixa._G;
  G.seleccio = id;
  redibuixa(caixa);
  const acc = caixa.querySelector(".accions");
  const obert = ruta().vista === "comptes" && ruta().arg === id;
  acc.innerHTML = "<b>" + esc(id) + "</b> " +
    (obert ? "<span class='nota'>(és el compte d'aquesta fitxa)</span> " : "<button class='petit' data-a='obre'>Obre la fitxa del compte</button> ") +
    (DADES ? "" : (G.ampliats.has(id) ? "<span class='nota'>Veïnat ja ampliat</span>" : "<button class='petit' data-a='amplia'>Amplia'n el veïnatge al gràfic</button>"));
  const obre = acc.querySelector("button[data-a='obre']");
  if (obre) { obre.onclick = () => { location.hash = "#comptes/" + encodeURIComponent(id); }; }
  const b = acc.querySelector("button[data-a='amplia']");
  if (b) {
    b.onclick = async () => {
      b.disabled = true; b.textContent = "Ampliant\u2026";
      const g = await api("veinat", {compte: id, ini: G.ini, fi: G.fi});
      if (g) { afegeixAGraf(G, g); G.ampliats.add(id); }
      seleccionaNode(caixa, id);
    };
  }
}
function posaAccions(caixa, html) {
  const acc = caixa.querySelector(".accions");
  if (!acc) { return; }
  acc.innerHTML = html;
  acc.querySelectorAll("button[data-obre]").forEach(b => b.onclick = () => { location.hash = "#alertes/" + b.dataset.obre; });
}
// Un clic en una fletxa afegeix al gràfic el veïnatge dels seus dos comptes (24 h abans de la primera
// transferència i 24 h després de la darrera). El gràfic va creixent; per tornar a començar amb una
// transacció al centre, s'obre des de la cua o des del camí, o es prem «Torna al gràfic inicial».
async function seleccionaAresta(caixa, a) {
  const G = caixa._G, clau = clauAresta(a);
  G.arestaSel = clau;
  const ids = a.ids.map(i => "<a href='#alertes/" + i + "'>" + i + "</a>").join(", ") + (a.n > a.ids.length ? " i més" : "");
  const cap = "<b>" + esc(a.origen) + " a " + esc(a.desti) + "</b>: " + a.n + (a.n === 1 ? " transferència, " : " transferències, ") +
    nombre(a.total, 2) + " USD. Transaccions: " + ids + ". ";
  const centra = a.focus ? "" : " <button class='petit' data-obre='" + a.ids[0] + "'>Centra el gràfic en " + (a.n === 1 ? "aquesta transacció" : "la primera") + "</button>";
  if (DADES ? true : G.ampliades.has(clau)) {
    redibuixa(caixa);
    posaAccions(caixa, cap + (DADES ? "A la còpia estàtica no es pot ampliar el gràfic." : "El veïnatge d'aquesta fletxa ja és al gràfic.") + centra);
    return;
  }
  redibuixa(caixa);
  posaAccions(caixa, cap + "Afegint els moviments dels dos comptes\u2026");
  const abans = {n: G.nodes.size, a: G.arestes.size}, ini = a.primer - 86400, fi = a.darrer + 86400;
  const comptes = a.origen === a.desti ? [a.origen] : [a.origen, a.desti];
  const respostes = await Promise.all(comptes.filter(c => !G.ampliats.has(c)).map(c => api("veinat", {compte: c, ini: ini, fi: fi})));
  for (const g of respostes) { if (g) { afegeixAGraf(G, g, false); } }
  for (const c of comptes) { G.ampliats.add(c); }
  G.ampliades.add(clau);
  redibuixa(caixa);
  const nn = G.nodes.size - abans.n, na = G.arestes.size - abans.a;
  posaAccions(caixa, cap + (nn + na ? "Afegits " + nn + (nn === 1 ? " compte" : " comptes") + " i " + na + (na === 1 ? " relació" : " relacions") +
    " (24 h abans i després de la fletxa)." : "No hi ha moviments nous d'aquests comptes en aquesta finestra.") + centra);
}
function ressalta(caixa, id, si) {
  caixa.querySelectorAll("g.aresta[data-ids~='" + id + "']").forEach(g => g.classList.toggle("ressalta", si));
}

// Vista Alertes

function iniciaFiltres() {
  const sel = document.getElementById("sel-model");
  sel.innerHTML = SELECCIONS.map(m => "<button data-m='" + m + "'>" +
    (MODELS.includes(m) ? "<span class='xip' style='background:none;padding:0'><i style='background:" + COLOR[m] + "'></i></span>" : "") +
    maj(NOM[m]) + (m === SERVIT ? " (servit)" : "") + "<span class='n' id='n-" + m + "'></span></button>").join("");
  sel.querySelectorAll("button").forEach(b => b.onclick = () => canviaModel(b.dataset.m));
  const lliga = (id, clau, esdeveniment) => {
    const e = document.getElementById(id);
    e.addEventListener(esdeveniment, () => { S.filtres[clau] = e.value; S.limit = 100; S.canvis = true; pintaAlertes(); });
  };
  lliga("f-format", "format", "change");
  lliga("f-periode", "periode", "change");
  lliga("f-minim", "minim", "input");
  lliga("f-compte", "compte", "input");
  lliga("f-etiqueta", "etiqueta", "change");
  lliga("f-confianca", "confianca", "change");
  lliga("f-revisio", "revisio", "change");
  document.getElementById("f-cec").addEventListener("change", ev => {
    S.cec = ev.target.checked;
    if (S.cec) { S.filtres.etiqueta = ""; document.getElementById("f-etiqueta").value = ""; }
    document.getElementById("l-etiqueta").hidden = S.cec;
    S.canvis = true; pintaAlertes();
    if (S.seleccio !== null) { obreTransaccio(S.seleccio); }
  });
  document.getElementById("ajuda-teclat").innerHTML = "<b>Dreceres de teclat</b><br>" +
    DRECERES.map(([k, t]) => "<div><kbd>" + esc(k) + "</kbd>" + esc(t) + "</div>").join("");
  document.addEventListener("keydown", tecla);
  document.getElementById("f-neteja").onclick = () => {
    S.filtres = {format: "", periode: "tot", minim: "", compte: "", etiqueta: "", confianca: "", revisio: "", hora: null};
    for (const [id, v] of [["f-format", ""], ["f-periode", "tot"], ["f-minim", ""], ["f-compte", ""], ["f-etiqueta", ""],
      ["f-confianca", ""], ["f-revisio", ""]]) {
      document.getElementById(id).value = v;
    }
    S.limit = 100; S.canvis = true; pintaAlertes();
  };
  document.getElementById("mes").onclick = () => { S.limit += 100; S.canvis = true; pintaAlertes(); };
}
function canviaModel(m) {
  S.model = m; S.limit = 100; S.canvis = true;
  if (MODELS.includes(m) ? false : ["e4_s6", "e6", "regles"].includes(S.ordre.clau)) { S.ordre.clau = "lot"; }
  pintaAlertes();
  document.querySelectorAll(".graf").forEach(c => { if (c._G) { redibuixa(c); } });
  pintaLlistaComptes();
}
function pintaAlertes() {
  document.querySelectorAll("#f-confianca option").forEach(o => { o.disabled = S.model === "regles" && o.value !== "" && o.value !== "top10"; });
  const recompte = {};
  for (const m of SELECCIONS) { recompte[m] = 0; }
  const formats = new Set();
  for (const t of S.tx.values()) {
    for (const m of SELECCIONS) { if (pertany(t, m)) { recompte[m]++; } }
    formats.add(t.format);
  }
  for (const m of SELECCIONS) {
    document.getElementById("n-" + m).textContent = nombre(recompte[m], 0);
    document.querySelector("#sel-model button[data-m='" + m + "']").classList.toggle("actiu", m === S.model);
  }
  const llistaFormats = [...formats].sort().join(",");
  if (llistaFormats !== S.formats) {
    S.formats = llistaFormats;
    const f = document.getElementById("f-format"), actual = f.value;
    f.innerHTML = "<option value=''>Tots</option>" + [...formats].sort().map(x => "<option>" + esc(x) + "</option>").join("");
    f.value = actual;
  }
  if (!S.canvis) { return; }
  S.canvis = false;
  const xh = document.getElementById("xip-hora");
  xh.innerHTML = S.filtres.hora === null ? "" : "<button class='petit actiu' title='treu el filtre'>Hora " +
    etiquetaHora(S.filtres.hora) + " \u2715</button>";
  if (S.filtres.hora !== null) { xh.firstChild.onclick = () => { S.filtres.hora = null; S.canvis = true; pintaAlertes(); }; }
  const senseHora = filtra(false, false);
  const unic = MODELS.includes(S.model);
  document.getElementById("titol-hores").textContent = "Alertes per hora: " + NOM[S.model] + (S.model === SERVIT ? " (servit)" : "");
  document.getElementById("nota-hores").textContent = "Transaccions amb alerta que compleixen els filtres (sense el període), les darreres 48 hores." +
    (unic ? " La línia marca la capacitat de 10 alertes per hora." : "") + " Fes clic en una barra per quedar-te amb aquella hora.";
  graficHores(document.getElementById("grafic-sel"), hores48(senseHora), {alt: 160, capacitat: unic,
    enCurs: S.fase === "directe", seleccionada: S.filtres.hora, color: unic ? COLOR[S.model] : "var(--text-secondary)",
    clic: h => { S.filtres.hora = S.filtres.hora === h ? null : h; S.canvis = true; pintaAlertes(); }});
  const llista = ordena(filtra(true, true));
  const acabat = veuEtiquetes();
  S.llistaActual = llista;
  const capOrd = (clau, text, n) => "<th class='ord" + (n ? " n" : "") + (S.ordre.clau === clau ? " actiu" + (S.ordre.desc ? "" : " asc") : "") +
    "' data-ordre='" + clau + "'>" + text + "</th>";
  let h = "<tr>" + capOrd("lot", "Hora", false) + "<th>Comptes i motiu principal</th>" + capOrd("import", "Import (USD)", true) +
    "<th>Format</th><th>Sistemes</th>" + capOrd("puntuacio", capPuntuacio(S.model), true) + (acabat ? "<th>Etiqueta</th>" : "") +
    "<th title='Marca-la quan un analista l&apos;hagi investigada'>Investigada</th></tr>";
  for (const t of llista.slice(0, S.limit)) {
    const r = S.rev.get(t.id), inv = r ? r.investigada : false;
    h += "<tr class='clic" + (t.id === S.seleccio ? " sel" : "") + (inv ? " revisada" : "") + "' data-id='" + t.id + "'><td class='h'>" + esc(horaLot(t.lot)) +
      "</td><td class='comptes'>" + enllacCompte(t.origen) + " a " + enllacCompte(t.desti) + "<small>" + esc(maj(motiu(t, S.model))) +
      "</small></td><td class='n'>" + nombre(t.import_usd, 2) + "</td><td>" + esc(t.format) + "</td><td>" + xipsTx(t) +
      "</td><td class='n'>" + textPuntuacio(t, S.model) + "</td>" + (acabat ? "<td>" + etiquetaTx(t) + "</td>" : "") +
      "<td class='rev'><input type='checkbox' data-rev='" + t.id + "'" + (inv ? " checked" : "") + " title='Investigada per un analista'>" +
      (r && r.resultat ? " <span class='tag" + (r.resultat === "sospitosa" ? " si" : "") + "'>" + RESULTAT[r.resultat] + "</span>" : "") + "</td></tr>";
  }
  const caixa = document.getElementById("caixa-cua"), scroll = caixa.scrollTop;
  const taula = document.getElementById("cua");
  taula.innerHTML = h;
  caixa.scrollTop = scroll;
  taula.querySelectorAll("tr.clic").forEach(f => f.addEventListener("click", ev => {
    if (ev.target.closest("a") ? true : ev.target.closest("td.rev")) { return; }
    // Si ja és la transacció oberta, la torna a obrir: gràfic nou amb ella al centre.
    if (Number(f.dataset.id) === S.seleccio && location.hash === "#alertes/" + f.dataset.id) { obreTransaccio(S.seleccio); return; }
    location.hash = "#alertes/" + f.dataset.id;
  }));
  taula.querySelectorAll("input[data-rev]").forEach(c => c.addEventListener("change", () => {
    const id = Number(c.dataset.rev), r = S.rev.get(id);
    desaRevisio(id, {investigada: c.checked, resultat: c.checked && r ? r.resultat : "", nota: r ? r.nota : ""});
  }));
  taula.querySelectorAll("th.ord").forEach(c => c.onclick = () => {
    const clau = c.dataset.ordre;
    S.ordre = {clau: clau, desc: S.ordre.clau === clau ? !S.ordre.desc : true};
    S.canvis = true; pintaAlertes();
  });
  const investigades = llista.filter(t => S.rev.has(t.id) && S.rev.get(t.id).investigada).length;
  let rc = nombre(llista.length, 0) + " transaccions" + (llista.length > S.limit ? ", se'n mostren " + nombre(S.limit, 0) : "") +
    "; " + nombre(investigades, 0) + " investigades";
  if (acabat && llista.length) {
    // (acabat vol dir aquí que les etiquetes es poden veure: simulació acabada i sense revisió a cegues)
    // Comprovació retrospectiva del filtre: quantes de les seleccionades són blanqueig de debò.
    const positives = llista.filter(t => t.etiqueta === 1 ? true : t.patro !== null).length;
    rc += "; blanqueig o injectades (etiqueta): " + nombre(positives, 0) + " (" + nombre(100 * positives / llista.length, 1) + " %)";
  }
  if (S.filtres.confianca !== "" && S.filtres.confianca !== "top10" && S.model === "regles") {
    rc += ". El filtre de probabilitat no s'aplica a les regles (puntuen amb punts)";
  }
  document.getElementById("recompte").textContent = rc;
  document.getElementById("mes").hidden = llista.length <= S.limit;
  if (S.seleccio === null && llista.length && ruta().vista === "alertes") { obreTransaccio(llista[0].id); }
}
function marcaFila() {
  document.querySelectorAll("#cua tr.clic").forEach(f => f.classList.toggle("sel", Number(f.dataset.id) === S.seleccio));
}
async function obreTransaccio(id, forca) {
  if (S.obert === null ? true : S.obert.id !== id) { S.obert = {id: id, t: Date.now()}; }
  S.seleccio = id; marcaFila();
  const caixa = document.getElementById("detall");
  const clau = "transaccio/" + id;
  let t = forca ? null : S.cache.get(clau);
  if (!t) {
    caixa.innerHTML = "<h2>Transacció " + id + "</h2><p class='nota'>Carregant\u2026</p>";
    t = await api("transaccio", {id: id});
    if (t ? t.id !== undefined : false) { S.cache.set(clau, t); }
  }
  if (S.seleccio !== id) { return; }
  if (!t ? true : t.id === undefined) {
    caixa.innerHTML = "<h2>Transacció " + id + "</h2><p class='nota'>" + (DADES ?
      "La còpia estàtica només conté les transaccions amb alguna alerta. Obre el quadre amb «bloc10 quadre» per veure-la." :
      "No s'ha trobat aquesta transacció.") + "</p>";
    return;
  }
  pintaTransaccio(caixa, t);
}
function fitxaSistema(t, m) {
  const a = t.alertes[m];
  let v;
  if (m === SERVIT) { v = prob(t.p_comb) + " <small>z = " + nombre(t.z_comb, 2) + "</small>"; }
  else if (m === "e4_s6") { v = a ? prob(a.probabilitat) : nombre(t.p_e4, 3) + " <small>sense calibrar</small>"; }
  else if (m === "e6") { v = nombre(t.p_e6, 3); }
  else { v = nombre(t.punts, 0) + " <small>punts</small>"; }
  return "<div class='sistema'><span class='punt' style='background:" + COLOR[m] + "'></span><span>" + maj(NOM[m]) +
    "</span><b>" + v + "</b><span class='tag" + (a ? " si" : "") + "'>" + (a ? "Alerta" : "Sense alerta") + "</span></div>";
}
function pintaTransaccio(caixa, t) {
  // Cada transacció nova s'obre amb les raons del sistema triat (o del primer que hi alerta).
  if (S.raonsTx !== t.id) { S.raons = null; S.raonsTx = t.id; }
  let h = "<div class='cap-detall'><h2>Transacció " + t.id + "</h2>" +
    (DADES ? "" : "<button class='petit' id='actualitza-tx'>Actualitza</button>") + "</div>";
  h += "<p>" + esc(t.ts) + ": " + enllacCompte(t.origen) + " paga " + "<b>" + nombre(t.import_usd, 2) + " USD</b> a " +
    enllacCompte(t.desti) + " (" + esc(t.format) + ").</p>";
  h += "<div class='obre-comptes'><button class='petit' data-c='" + esc(t.origen) + "'>Fitxa del compte d'origen</button>" +
    (t.desti !== t.origen ? "<button class='petit' data-c='" + esc(t.desti) + "'>Fitxa del compte de destí</button>" : "") + "</div>";
  h += "<div class='fitxa'><div><div class='revisio' id='revisio'></div><div class='sistemes'>" + MODELS.map(m => fitxaSistema(t, m)).join("") + "</div>" + textLatencia(t.latencia);
  if ((t.etiqueta !== null ? true : t.patro !== null) && !S.cec) {
    h += "<p class='nota'>Etiqueta retrospectiva: " + (t.patro ? "patró injectat <a href='#patro/" + esc(t.patro) + "'>" + esc(t.patro) + "</a>" :
      (t.etiqueta ? "blanqueig (" + esc(t.tipologia) + ")" : "lícita")) + ".</p>";
  }
  h += "<div id='raons'></div>";
  h += textForma(t.forma) + "</div>";
  h += "<div><h3 style='margin-top:4px'>Moviment de diners al voltant de la transacció</h3><p class='nota'>Transaccions de l'origen i del destí entre " +
    esc(t.graf.ts_ini) + " i " + esc(t.graf.ts_fi) + " (24 h abans i després, sense passar del rellotge), més el context de l'E6 i el cicle de tornada si n'hi ha." +
    (S.estat && t.graf.ini < S.estat.lot_min ? " El període simulat comença a " + esc(horaLot(S.estat.lot_min)) + ": les transaccions anteriors no són a la base de dades i no hi surten." : "") + "</p>" +
    "<div id='graf-tx' class='graf'></div></div></div>";
  caixa.innerHTML = h;
  pintaRaons(t);
  pintaRevisio(t.id);
  caixa.querySelectorAll(".obre-comptes button").forEach(b => b.onclick = () => { location.hash = "#comptes/" + encodeURIComponent(b.dataset.c); });
  const fixos = {};
  if (t.origen === t.desti) { fixos[t.origen] = [0.5, 0.5]; } else { fixos[t.origen] = [0.3, 0.5]; fixos[t.desti] = [0.7, 0.5]; }
  dibuixaGraf(document.getElementById("graf-tx"), t.graf, {fixos: fixos, transaccio: true});
  const b = document.getElementById("actualitza-tx");
  if (b) { b.onclick = () => obreTransaccio(t.id, true); }
}
const RESULTAT = {sospitosa: "Sospitosa", falsa_alarma: "Falsa alarma"};
// Revisió a cegues: amb la simulació acabada, l'analista pot amagar les etiquetes per revisar
// (i cronometrar) les alertes sense saber la resposta.
function veuEtiquetes() { return S.fase === "acabat" && !S.cec; }
function mitjana(v) { return v.length ? v.reduce((a, b) => a + b, 0) / v.length : null; }
function quantil(v, q) {
  if (!v.length) { return null; }
  const o = [...v].sort((a, b) => a - b), i = (o.length - 1) * q, b = Math.floor(i);
  return o[b] + (o[Math.min(b + 1, o.length - 1)] - o[b]) * (i - b);
}
function durada(s) {
  if (s === null ? true : s === undefined) { return "sense dada"; }
  if (s < 60) { return nombre(s, 0) + " s"; }
  if (s < 3600) { return Math.floor(s / 60) + " min " + nombre(s % 60, 0) + " s"; }
  return Math.floor(s / 3600) + " h " + Math.floor((s % 3600) / 60) + " min";
}
// Temps de revisió: el primer canvi a «investigada» de cada alerta que porta els segons.
function tempsRevisio(hist) {
  const vist = new Set(), temps = [];
  for (const c of hist) {
    if (!c.investigada ? true : vist.has(c.id)) { continue; }
    vist.add(c.id);
    if (c.segons !== null && c.segons !== undefined) { temps.push(c.segons); }
  }
  return temps;
}
async function carregaHistorial() {
  if (DADES) { return (DADES.historial ? DADES.historial : []).concat(S.histLocal); }
  const h = await api("historial", {});
  return h ? h : [];
}
async function pintaRevisions() {
  const caixa = document.getElementById("panell-revisions");
  if (!caixa) { return; }
  // Mentre s'està confirmant l'esborrat, el refresc periòdic no ha de tornar a pintar el panell.
  if (document.querySelector("#confirma-esborrat .avis")) { return; }
  const hist = await carregaHistorial();
  const temps = tempsRevisio(hist);
  const totes = [...S.rev.entries()].filter(([, r]) => r.investigada);
  const n = res => totes.filter(([, r]) => r.resultat === res).length;
  const med = quantil(temps, 0.5);
  const k = [["Alertes investigades", nombre(totes.length, 0)], ["Sospitoses (es comuniquen)", nombre(n("sospitosa"), 0)],
    ["Falses alarmes", nombre(n("falsa_alarma"), 0)], ["Temps de revisió: mediana", durada(med)],
    ["Temps de revisió: p90", durada(quantil(temps, 0.9))], ["Temps total cronometrat", durada(temps.length ? temps.reduce((a, b) => a + b, 0) : null)],
    ["Ritme amb la mediana", med ? nombre(3600 / med, 0) + " alertes per hora" : "sense dada"]];
  let h = "<section class='kpis petits'>" + k.map(([t, v]) => "<div class='kpi'><b>" + v + "</b><span>" + t + "</span></div>").join("") + "</section>";
  h += "<p class='nota'>Temps de revisió: segons des que s'obre la fitxa d'una alerta fins que es marca com a investigada, la primera vegada " +
    "(" + nombre(temps.length, 0) + " alertes cronometrades; les marcades des de la cua sense obrir la fitxa no tenen temps). És una mesura " +
    "d'una sola persona i depèn de com coneix el sistema: serveix d'indicació, no com a estimació general.</p>";
  if (S.fase === "acabat") {
    // Concordança amb l'etiqueta del conjunt de dades (només es pot saber quan la simulació ha acabat).
    const ambEtiq = totes.map(([id, r]) => [S.tx.get(id), r]).filter(([t, r]) => t !== undefined && r.resultat !== "");
    const sosp = ambEtiq.filter(([, r]) => r.resultat === "sospitosa"), falses = ambEtiq.filter(([, r]) => r.resultat === "falsa_alarma");
    const blanq = t => t.etiqueta === 1 ? true : t.patro !== null;
    h += S.cec ? "<p class='nota'>La concordança amb les etiquetes està amagada (revisió a cegues).</p>" :
      "<p>Concordança amb l'etiqueta del conjunt de dades. Sospitoses que són blanqueig o injectades: " +
      nombre(sosp.filter(([t]) => blanq(t)).length, 0) + " de " + nombre(sosp.length, 0) + ". Falses alarmes que són lícites: " +
      nombre(falses.filter(([t]) => !blanq(t)).length, 0) + " de " + nombre(falses.length, 0) + ".</p>";
  }
  h += "<p><button class='petit' id='exp-decisions'>Exporta les decisions (CSV)</button> <button class='petit' id='exp-historial'>Exporta l'historial de canvis (CSV)</button>" +
    (DADES ? "" : " <button class='petit perill' id='esborra-revisions'>Esborra totes les revisions</button>") + "</p><div id='confirma-esborrat'></div>" +
    "<p class='nota'>CSV separat per punt i coma i amb coma decimal, per obrir-lo amb l'Excel en català o castellà. " +
    "Les decisions (sospitosa o falsa alarma) són etiquetes noves que es podrien fer servir per tornar a entrenar el model.</p>";
  caixa.querySelector("#cos-revisions").innerHTML = h;
  caixa.querySelector("#exp-decisions").onclick = () => exportaDecisions(hist);
  caixa.querySelector("#exp-historial").onclick = () => exportaHistorial(hist);
  const b = caixa.querySelector("#esborra-revisions");
  if (b) { b.onclick = () => confirmaEsborrat(1); }
}
// Esborrar totes les revisions demana dues confirmacions: un avís i, després, escriure «esborra».
function confirmaEsborrat(pas) {
  const c = document.getElementById("confirma-esborrat");
  if (!c) { return; }
  const n = [...S.rev.values()].filter(r => r.investigada).length;
  if (pas === 0) { c.innerHTML = ""; return; }
  if (pas === 1) {
    c.innerHTML = "<div class='avis'><b>Primera confirmació.</b> S'esborraran les " + nombre(S.rev.size, 0) + " revisions (" + nombre(n, 0) +
      " investigades) i tot l'historial de canvis, també els temps de revisió. Si encara no les has exportades, fes-ho abans." +
      "<p><button class='petit perill' id='esb-1'>Continua</button> <button class='petit' id='esb-cancel'>Cancel·la</button></p></div>";
    c.querySelector("#esb-1").onclick = () => confirmaEsborrat(2);
  } else {
    c.innerHTML = "<div class='avis'><b>Segona confirmació.</b> Escriu <kbd>esborra</kbd> i prem el botó. El quadre no les destrueix: " +
      "en desa una còpia amb la data al costat de la base de dades, per si les has de recuperar." +
      "<p><input id='esb-text' autocomplete='off' placeholder='esborra'> <button class='petit perill' id='esb-2' disabled>Esborra-les</button> " +
      "<button class='petit' id='esb-cancel'>Cancel·la</button></p></div>";
    const t = c.querySelector("#esb-text"), b2 = c.querySelector("#esb-2");
    t.oninput = () => { b2.disabled = t.value.trim().toLowerCase() !== "esborra"; };
    t.focus();
    b2.onclick = async () => {
      b2.disabled = true;
      const resp = await fetch("/api/revisions/esborra", {method: "POST", body: JSON.stringify({confirmacio: t.value})});
      if (!resp.ok) { c.innerHTML = "<p class='nota'>No s'han pogut esborrar (" + resp.status + ").</p>"; return; }
      const r = await resp.json();
      S.rev = new Map(); S.histLocal = []; S.canvis = true;
      if (S.seleccio !== null) { pintaRevisio(S.seleccio); }
      await pintaRevisions();
      document.getElementById("confirma-esborrat").innerHTML = "<p class='nota'>" + (r.arxiu ? "Esborrades " + nombre(r.revisions, 0) +
        " revisions. Còpia desada a " + esc(r.arxiu) + "." : "No hi havia cap revisió desada.") + "</p>";
    };
  }
  c.querySelector("#esb-cancel").onclick = () => confirmaEsborrat(0);
}
function csvCamp(v) {
  if (v === null ? true : v === undefined) { return ""; }
  const x = typeof v === "number" ? String(Math.round(v * 1e6) / 1e6).replace(".", ",") : String(v);
  return /[";\n\r]/.test(x) ? "\"" + x.replace(/"/g, "\"\"") + "\"" : x;
}
function baixa(nom, files) {
  const text = "\uFEFF" + files.map(f => f.map(csvCamp).join(";")).join("\r\n") + "\r\n";
  const url = URL.createObjectURL(new Blob([text], {type: "text/csv;charset=utf-8"}));
  const a = document.createElement("a");
  a.href = url; a.download = nom; document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function exportaDecisions(hist) {
  const temps = new Map();
  const vist = new Set();
  for (const c of hist) {
    if (c.investigada && !vist.has(c.id)) { vist.add(c.id); temps.set(c.id, c.segons); }
  }
  const etiq = veuEtiquetes();
  const files = [["id", "hora_transaccio", "origen", "desti", "import_usd", "format", "sistemes", "probabilitat_comb",
    "investigada", "resultat", "nota", "darrer_canvi", "segons_revisio"].concat(etiq ? ["etiqueta", "tipologia", "patro"] : [])];
  for (const [id, r] of [...S.rev.entries()].sort((a, b) => a[0] - b[0])) {
    const t = S.tx.get(id);
    files.push([id, t ? t.ts : "", t ? t.origen : "", t ? t.desti : "", t ? t.import_usd : "", t ? t.format : "",
      t ? MODELS.filter(m => t.models[m] !== undefined).map(m => CURT[m]).join(" ") : "", t ? t.p_comb : "",
      r.investigada ? "sí" : "no", r.resultat, r.nota, r.quan, temps.has(id) && temps.get(id) !== null ? Math.round(temps.get(id) * 10) / 10 : ""]
      .concat(etiq ? [t ? t.etiqueta : "", t ? t.tipologia : "", t ? t.patro : ""] : []));
  }
  baixa("decisions_analista.csv", files);
}
function exportaHistorial(hist) {
  baixa("historial_revisions.csv", [["canvi", "id", "quan", "investigada", "resultat", "nota", "segons_revisio"]]
    .concat(hist.map((c, i) => [c.id_canvi ? c.id_canvi : i + 1, c.id, c.quan, c.investigada ? "sí" : "no", c.resultat, c.nota,
      c.segons === null ? null : Math.round(c.segons * 10) / 10])));
}

// Dreceres de teclat de la cua
const DRECERES = [["J o \u2193", "alerta següent de la cua"], ["K o \u2191", "alerta anterior"], ["I", "marca o desmarca com a investigada"],
  ["S", "resultat: sospitosa (es comunica)"], ["F", "resultat: falsa alarma"], ["N", "escriu una nota"], ["O", "obre el compte d'origen"],
  ["D", "obre el compte de destí"], ["Esc", "torna a la cua"], ["?", "mostra o amaga aquesta ajuda"]];
function mouSeleccio(pas) {
  const llista = S.llistaActual ? S.llistaActual : [];
  if (!llista.length) { return; }
  let i = llista.findIndex(t => t.id === S.seleccio);
  i = i < 0 ? 0 : Math.max(0, Math.min(llista.length - 1, i + pas));
  if (i >= S.limit) { S.limit = i + 50; S.canvis = true; pintaAlertes(); }
  // Si ja hi ha una transacció oberta, el pas substitueix l'entrada del camí (no l'omple de passes).
  S.substitueix = location.hash.startsWith("#alertes/");
  location.replace("#alertes/" + llista[i].id);
  const fila = document.querySelector("#cua tr.clic[data-id='" + llista[i].id + "']");
  if (fila) { fila.scrollIntoView({block: "nearest"}); }
}
function tecla(ev) {
  if (ev.ctrlKey ? true : (ev.metaKey ? true : ev.altKey)) { return; }
  const on = ev.target.tagName;
  // Mentre s'escriu (camps de text, llistes i la nota) les tecles són per al camp; les caselles no.
  if (["TEXTAREA", "SELECT"].includes(on) ? true : (on === "INPUT" && ev.target.type !== "checkbox")) {
    if (ev.key === "Escape") { ev.target.blur(); }
    return;
  }
  const k = ev.key;
  if (k === "?") { const a = document.getElementById("ajuda-teclat"); a.hidden = !a.hidden; ev.preventDefault(); return; }
  if (ruta().vista !== "alertes") { return; }
  const id = S.seleccio, r = id === null ? undefined : S.rev.get(id);
  if (k === "j" ? true : k === "ArrowDown") { mouSeleccio(1); ev.preventDefault(); }
  else if (k === "k" ? true : k === "ArrowUp") { mouSeleccio(-1); ev.preventDefault(); }
  else if (id === null) { return; }
  else if (k === "i") { const inv = r ? r.investigada : false; desaRevisio(id, {investigada: !inv, resultat: inv ? "" : (r ? r.resultat : ""), nota: r ? r.nota : ""}); }
  else if (k === "s" ? true : k === "f") { const res = k === "s" ? "sospitosa" : "falsa_alarma"; desaRevisio(id, {investigada: true, resultat: r && r.resultat === res ? "" : res, nota: r ? r.nota : ""}); }
  else if (k === "n") { const n = document.getElementById("rev-nota"); if (n) { n.focus(); n.scrollIntoView({block: "center"}); ev.preventDefault(); } }
  else if (k === "o" ? true : k === "d") {
    const t = S.cache.get("transaccio/" + id);
    if (t) { location.hash = "#comptes/" + encodeURIComponent(k === "o" ? t.origen : t.desti); }
  }
  else if (k === "Escape") { document.getElementById("caixa-cua").scrollIntoView({block: "start"}); }
}

function clauLocal() { return "tfm_revisions_" + location.pathname; }
async function carregaRevisions() {
  if (S.revCarregades) { return; }
  let r = {};
  if (DADES) {
    r = DADES.revisions ? {...DADES.revisions} : {};
    try { Object.assign(r, JSON.parse(localStorage.getItem(clauLocal()) ? localStorage.getItem(clauLocal()) : "{}")); } catch (err) { /* sense emmagatzematge */ }
  } else {
    const x = await api("revisions", {});
    if (!x) { return; }
    r = x;
  }
  S.rev = new Map(Object.entries(r).filter(([, v]) => v !== null).map(([k, v]) => [Number(k), v]));
  S.revCarregades = true; S.canvis = true;
}
async function desaRevisio(id, r) {
  let nova = null;
  const abans = S.rev.get(id), ara = r.investigada ? true : r.resultat !== "";
  // Temps de revisió: només quan passa a investigada i la fitxa és la que s'ha obert.
  if (ara && !(abans ? abans.investigada : false) && S.obert !== null && S.obert.id === id) {
    r = {...r, segons: Math.min(86400, (Date.now() - S.obert.t) / 1000)};
  }
  if (DADES) {
    nova = {investigada: ara, resultat: r.resultat, nota: r.nota,
      quan: new Date().toISOString().slice(0, 19).replace("T", " ")};
    S.histLocal.push({id: id, ...nova, segons: r.segons === undefined ? null : r.segons});
    try {
      const totes = JSON.parse(localStorage.getItem(clauLocal()) ? localStorage.getItem(clauLocal()) : "{}");
      totes[id] = nova.investigada ? nova : (nova.nota ? nova : null);
      localStorage.setItem(clauLocal(), JSON.stringify(totes));
    } catch (err) { /* sense emmagatzematge: només queda en memòria */ }
  } else {
    const resp = await fetch("/api/revisio", {method: "POST", body: JSON.stringify({id: id, ...r})});
    if (!resp.ok) { return; }
    nova = await resp.json();
  }
  if (nova.investigada ? true : nova.nota !== "") { S.rev.set(id, nova); } else { S.rev.delete(id); }
  S.canvis = true;
  if (ruta().vista === "alertes") { pintaAlertes(); }
  if (ruta().vista === "sistema") { pintaRevisions(); }
  if (S.seleccio === id) { pintaRevisio(id); }
}
function pintaRevisio(id) {
  const caixa = document.getElementById("revisio");
  if (!caixa) { return; }
  const r = S.rev.get(id), inv = r ? r.investigada : false;
  caixa.innerHTML = "<b>Revisió de l'analista</b><label><input type='checkbox' id='rev-inv'" + (inv ? " checked" : "") + "> Investigada per un analista</label>" +
    "<label>Resultat <select id='rev-res'><option value=''>Sense decidir</option><option value='sospitosa'>Sospitosa: es comunica</option>" +
    "<option value='falsa_alarma'>Falsa alarma</option></select></label>" +
    "<textarea id='rev-nota' rows='2' placeholder='Nota (opcional): què s&apos;ha mirat i per què'></textarea>" +
    "<button class='petit' id='rev-desa'>Desa la nota</button><span class='nota' style='margin:0'>" +
    (r ? "Darrer canvi: " + esc(r.quan) : "Encara no s'ha revisat") + (DADES ? ". A la còpia estàtica, les revisions només es desen en aquest navegador." : "") + "</span>";
  const res = caixa.querySelector("#rev-res"), nota = caixa.querySelector("#rev-nota"), chk = caixa.querySelector("#rev-inv");
  res.value = r ? r.resultat : ""; nota.value = r ? r.nota : "";
  const desa = () => desaRevisio(id, {investigada: chk.checked, resultat: res.value, nota: nota.value});
  chk.onchange = () => { if (!chk.checked) { res.value = ""; } desa(); };
  res.onchange = () => { if (res.value !== "") { chk.checked = true; } desa(); };
  caixa.querySelector("#rev-desa").onclick = desa;
  historialFitxa(id);
}
async function historialFitxa(id) {
  const llista = DADES ? (DADES.historial ? DADES.historial : []).concat(S.histLocal).filter(c => c.id === id) : await api("historial", {id: id});
  const caixa = document.getElementById("revisio");
  if (!llista ? true : (!llista.length ? true : (!caixa ? true : S.seleccio !== id))) { return; }
  const d = document.createElement("details");
  d.innerHTML = "<summary>Historial de canvis (" + llista.length + ")</summary><ol>" + llista.map(c => "<li>" + esc(c.quan) + ": " +
    (c.investigada ? "investigada" : "no investigada") + (c.resultat ? ", " + RESULTAT[c.resultat].toLowerCase() : "") +
    (c.nota ? ", nota: «" + esc(c.nota) + "»" : "") + (c.segons !== null && c.segons !== undefined ? " (revisada en " + durada(c.segons) + ")" : "") +
    "</li>").join("") + "</ol>";
  caixa.append(d);
}
function maj(t) {
  const x = t === null ? "" : String(t === undefined ? "" : t);
  // Els identificadors (comb_s6_e6, e4_s6) es queden com són.
  return ["comb_", "e4_", "e6_"].some(p => x.startsWith(p)) ? x : x.charAt(0).toUpperCase() + x.slice(1);
}
function comptes(n) { return nombre(n, 0) + (n === 1 ? " compte" : " comptes"); }
function textForma(f) {
  const i = f.indicis, ll = f.llindar_abanic, gran = f.gran_volum;
  const cicle = f.suggerides.find(s => s.forma === "CYCLE");
  const formes = [
    ["FAN-OUT", "Dispersió", "L'origen paga a " + comptes(i.sortides_origen) + " (cal " + ll + " o més).", i.sortides_origen >= ll, i.sortides_origen > gran],
    ["FAN-IN", "Concentració", "El destí rep de " + comptes(i.entrades_desti) + " (cal " + ll + " o més).", i.entrades_desti >= ll, i.entrades_desti > gran],
    ["SCATTER-GATHER", "Dispersió i concentració", (i.intermediaris === 1 ? "1 compte rep de l'origen i paga al destí" :
      nombre(i.intermediaris, 0) + " comptes reben de l'origen i paguen al destí") + " (cal 2 o més).", i.intermediaris >= 2, false],
    ["CYCLE", "Cicle", cicle ? "Els diners tornen a l'origen: " + cicle.text.replace(/^cicle de /, "") + "." :
      "Els diners no tornen a l'origen en 4 salts o menys.", i.cicle > 0, false]];
  let h = "<div class='forma'><b>Forma del moviment</b><p class='nota'>Compta els comptes que hi ha al voltant de la transacció (els del gràfic) i " +
    "mira a quina de les quatre formes de blanqueig s'assembla. No és una predicció de cap model: és un resum del gràfic perquè l'analista vegi " +
    "l'estructura d'un cop d'ull. Els llindars són nostres, no de la literatura.</p>";
  for (const [codi, nom, text, si, granVolum] of formes) {
    const tag = granVolum ? "<span class='tag'>Gran volum</span>" : (si ? "<span class='tag si'>S'hi assembla</span>" : "<span class='tag'>No</span>");
    h += "<div class='regla'><div><b>" + codi + "</b> " + nom + "<small>" + esc(text) +
      (granVolum ? " Té més de " + gran + " contraparts: és el seu comportament habitual i, per si sol, no indica cap forma." : "") + "</small></div>" + tag + "</div>";
  }
  return h + "<p class='nota'>A més, l'origen rep de " + comptes(i.entrades_origen) + " i el destí paga a " + comptes(i.sortides_desti) + ".</p></div>";
}
function textLatencia(l) {
  if (!l ? true : l.lot_ms === null) { return ""; }
  const files = Object.keys(ETAPES).filter(k => l.etapes_ms[k] !== undefined).map(k =>
    "<tr><td>" + ETAPES[k] + "</td><td class='n'>" + nombre(l.etapes_ms[k], 1) + "</td></tr>").join("");
  return "<div class='latencia-tx'><b>Temps fins a la decisió: " + nombre(l.decisio_s, 1) + " s</b> " +
    "<span style='color:var(--text-secondary)'>(" + nombre(l.espera_s, 0) + " s d'espera fins que es tanca el lot d'un minut i " +
    nombre(l.lot_ms, 0) + " ms de càlcul del lot, de " + nombre(l.files_lot, 0) + " transaccions). " +
    "<a href='#sistema'>Latència del sistema</a></span><details><summary>Càlcul d'aquest lot per etapa</summary>" +
    "<table><tr><th>Etapa</th><th class='n'>ms</th></tr>" + files + "</table></details></div>";
}
function filaRao(r) {
  const w = Math.round(120 * Math.min(1, Math.abs(r.contribucio) / r._maxim));
  const color = r.contribucio >= 0 ? "var(--up)" : "var(--down)";
  const context = r.transaccio !== null && !r._fora;
  const tipus = r.transaccio !== null ? "Transacció de context (E6)" : "Variable (e4_s6)";
  const ajuda = context ? ", fes clic per obrir-la" : (r._fora ? ", anterior al període simulat: l'E6 la tenia en memòria, però no és a la base de dades del quadre" : "");
  return "<div class='rao" + (context ? " context" : "") + "'" + (context ? " data-tx='" + r.transaccio + "'" : "") + "><div>" + esc(maj(r.descripcio)) +
    "<small>" + tipus + ajuda + "</small></div><svg width='130' height='14'><rect x='" + (r.contribucio >= 0 ? 0 : 130 - w) +
    "' y='2' width='" + Math.max(w, 1) + "' height='10' rx='2' fill='" + color + "'/></svg><div class='n'>" +
    (r.contribucio >= 0 ? "+" : "") + nombre(r.contribucio, 2) + "</div></div>";
}
function llistaRaons(raons, fora) {
  const maxim = Math.max(1e-9, ...raons.map(r => Math.abs(r.contribucio)));
  const f = new Set(fora ? fora : []);
  return raons.map(r => filaRao({...r, _maxim: maxim, _fora: f.has(r.transaccio)})).join("");
}
function raonsModel(t, m) {
  const raons = t.raons[m];
  const cond = raons.find(r => r.tipus === "condicio");
  const resta = raons.filter(r => r.tipus !== "condicio");
  let h = "";
  if (cond) {
    const ach = String(cond.descripcio).endsWith("ACH");
    h += "<div class='condicio'><b>" + (ach ? "Condició comuna:" : "Format:") + "</b> " + esc(cond.descripcio) +
      (ach ? ". Gairebé totes les alertes la compleixen (D24 i D25), de manera que no distingeix aquesta alerta de les altres." : ".") + "</div>";
  }
  h += "<p class='nota'>" + (m === SERVIT ? "Els cinc elements que més l'empenyen a l'escala de la combinació: variables d'e4_s6 (TreeSHAP) i transaccions de context de l'E6 (oclusió)" :
    "Les cinc variables amb més TreeSHAP d'e4_s6") + ". Vermell, cap a l'alerta; blau, en contra.</p>";
  return h + llistaRaons(resta, t.context_fora);
}
function raonsE6(t) {
  const a = t.alertes.e6;
  let h = "<p class='nota'>L'E6 dona " + nombre(t.p_e6, 3) + (a ? " i hi alerta" : " i no hi alerta") + ". No té una explicació pròpia desada: a D27, " +
    "l'oclusió de les transaccions de context de l'E6 només es calcula dins l'explicació de comb_s6_e6, i se'n desen els cinc elements que més pesen " +
    "entre les dues parts (variables d'e4_s6 i context de l'E6).</p>";
  const comb = t.raons[SERVIT] ? t.raons[SERVIT] : [];
  const context = comb.filter(r => r.transaccio !== null);
  if (context.length) {
    h += "<p class='nota'>Transaccions de context de l'E6 que són entre les raons de comb_s6_e6 (també ressaltades en aqua al gràfic, si són dins el període simulat):</p>" + llistaRaons(context, t.context_fora);
  } else if (comb.length) {
    h += "<p class='nota'>Cap transacció de context de l'E6 és entre els cinc elements principals de comb_s6_e6: en aquesta alerta hi pesen més les variables d'e4_s6.</p>";
  } else {
    h += "<p class='nota'>Com que comb_s6_e6 no hi alerta, no s'ha calculat cap explicació.</p>";
  }
  return h + "<p class='nota'>L'E6 només veu transaccions anteriors: al gràfic, les fletxes contínues. Les discontínues són posteriors.</p>";
}
function raonsRegles(t) {
  const totes = t.regles_totes ? t.regles_totes : [];
  const n = t.regles.length;
  let h = "<p class='nota'>Cada regla activada suma el seu pes i el motor alerta amb almenys una regla (D10 i D27). Aquí: " +
    nombre(t.punts, 0) + " punts, " + (n ? n + (n === 1 ? " regla activada." : " regles activades.") : "cap regla activada.") +
    " Només es desa quines regles s'activen, no el valor de cada variable.</p>";
  if (!totes.length) {
    return h + t.regles.map(r => "<div class='regla'><div><b>" + esc(r.nom) + "</b><small>" + esc(r.senyal) + "</small></div><span class='tag si'>Activada</span></div>").join("");
  }
  for (const r of totes) {
    h += "<div class='regla'><div><b>" + esc(r.nom) + "</b><small>" + esc(r.senyal) + "</small><small>Condició: " +
      r.condicions.map(esc).join(r.mode === "totes" ? " i " : " o ") + "</small></div><span class='tag" + (r.activada ? " si'>Activada" : "'>No") + "</span></div>";
  }
  return h;
}
function pintaRaons(t) {
  const caixa = document.getElementById("raons");
  const pestanyes = MODELS.filter(m => (m === "e6" ? true : m === "regles") ? true : t.raons[m] !== undefined);
  const ambAlerta = pestanyes.filter(m => t.alertes[m] !== undefined);
  if (!pestanyes.includes(S.raons)) {
    S.raons = pestanyes.includes(S.model) ? S.model : (ambAlerta.length ? ambAlerta[0] : pestanyes[0]);
  }
  let h = "<h3>Per què salta l'alerta</h3><div class='segment'><span class='nota' style='margin:0 4px 0 0'>Raons:</span>" +
    pestanyes.map(m => "<button class='petit" + (m === S.raons ? " actiu" : "") + "' data-r='" + m + "'>" +
    "<span class='xip' style='background:none;padding:0'><i style='background:" + COLOR[m] + "'></i></span>" + maj(NOM[m]) +
    (t.alertes[m] !== undefined ? "" : " <small>(sense alerta)</small>") + "</button>").join("") + "</div>";
  if (S.raons === "e6") { h += raonsE6(t); }
  else if (S.raons === "regles") { h += raonsRegles(t); }
  else { h += raonsModel(t, S.raons); }
  caixa.innerHTML = h;
  caixa.querySelectorAll("button[data-r]").forEach(b => b.onclick = () => { S.raons = b.dataset.r; pintaRaons(t); });
  caixa.querySelectorAll(".rao.context").forEach(d => {
    const graf = () => document.getElementById("graf-tx");
    d.addEventListener("mouseenter", () => ressalta(graf(), d.dataset.tx, true));
    d.addEventListener("mouseleave", () => ressalta(graf(), d.dataset.tx, false));
    d.addEventListener("click", () => { location.hash = "#alertes/" + d.dataset.tx; });
  });
}

// Vista Comptes

function pintaLlistaComptes() {
  const per = new Map();
  for (const t of filtra(true, true)) {
    for (const [c, rol] of [[t.origen, "origen"], [t.desti, "desti"]]) {
      if (rol === "desti" && t.desti === t.origen) { continue; }
      let r = per.get(c);
      if (!r) { r = {compte: c, alertes: 0, origen: 0, desti: 0, import_usd: 0, maxim: null, darrer: 0}; per.set(c, r); }
      r.alertes++; r[rol]++; r.import_usd += t.import_usd;
      const p = puntuacio(t, S.model);
      if (p !== null && (r.maxim === null ? true : p > r.maxim)) { r.maxim = p; }
      r.darrer = Math.max(r.darrer, t.lot);
    }
  }
  const files = [...per.values()].sort((a, b) => b.alertes - a.alertes ? b.alertes - a.alertes : b.import_usd - a.import_usd).slice(0, 50);
  document.getElementById("nota-comptes").textContent = "Segons el sistema (" + NOM[S.model] + ") i els filtres de la pestanya Alertes. " +
    "Es compten les transaccions amb alerta on el compte paga o cobra. Fes clic en un compte per obrir-ne la fitxa.";
  document.getElementById("taula-comptes").innerHTML = "<tr><th>Compte</th><th class='n'>Transaccions amb alerta</th><th class='n'>Com a origen</th>" +
    "<th class='n'>Com a destí</th><th class='n'>Import (USD)</th><th class='n'>" + capPuntuacio(S.model) + " màxima</th><th>Darrera</th></tr>" +
    files.map(r => "<tr class='clic' data-c='" + esc(r.compte) + "'><td>" + enllacCompte(r.compte) + "</td><td class='n'>" + r.alertes +
      "</td><td class='n'>" + r.origen + "</td><td class='n'>" + r.desti + "</td><td class='n'>" + nombre(r.import_usd, 2) +
      "</td><td class='n'>" + (S.model === "e6" ? nombre(r.maxim, 3) : (S.model === "regles" ? nombre(r.maxim, 0) : prob(r.maxim))) +
      "</td><td class='h'>" + horaLot(r.darrer) + "</td></tr>").join("");
  document.querySelectorAll("#taula-comptes tr.clic").forEach(f => f.addEventListener("click", ev => {
    if (ev.target.closest("a")) { return; }
    location.hash = "#comptes/" + encodeURIComponent(f.dataset.c);
  }));
}
let temporitzador = null;
function iniciaCerca() {
  const e = document.getElementById("cerca-compte");
  e.addEventListener("input", () => {
    clearTimeout(temporitzador);
    temporitzador = setTimeout(async () => {
      const q = e.value.trim().toUpperCase();
      let r = [];
      if (q.length >= 2) {
        if (DADES) {
          r = Object.keys(DADES.respostes).filter(k => k.startsWith("compte/") && k.slice(7).toUpperCase().includes(q)).map(k => k.slice(7)).slice(0, 20);
        } else {
          r = await api("cerca", {q: q});
        }
      }
      document.getElementById("resultats-cerca").innerHTML = q.length < 2 ? "" : (r && r.length ?
        r.map(c => enllacCompte(c)).join(" ") : "<span class='nota'>Cap compte coincideix" + (DADES ? " (la còpia estàtica només té els comptes amb alertes)" : "") + ".</span>");
    }, 250);
  });
}
async function obreCompte(id, forca) {
  const caixa = document.getElementById("fitxa-compte");
  caixa.hidden = false;
  const clau = "compte/" + id;
  let c = forca ? null : S.cache.get(clau);
  if (!c) {
    caixa.innerHTML = "<h2>Compte " + esc(id) + "</h2><p class='nota'>Carregant\u2026</p>";
    c = await api("compte", {id: id});
    if (c ? c.compte !== undefined : false) { S.cache.set(clau, c); }
  }
  if (!c ? true : c.compte === undefined) {
    caixa.innerHTML = "<h2>Compte " + esc(id) + "</h2><p class='nota'>" + (DADES ?
      "La còpia estàtica només conté els comptes que intervenen en alguna alerta. Obre el quadre amb «bloc10 quadre» per veure'l." :
      "Aquest compte no té cap transacció puntuada.") + "</p>";
    return;
  }
  pintaCompte(caixa, c);
  caixa.scrollIntoView({block: "start"});
}
function taulaTx(files, buit) {
  if (!files.length) { return "<p class='nota'>" + buit + "</p>"; }
  return "<table><tr><th>Hora</th><th>Origen</th><th>Destí</th><th class='n'>Import (USD)</th><th>Format</th><th>Sistemes</th>" +
    "<th class='n'>Probabilitat (comb)</th></tr>" + files.map(r => "<tr class='clic' data-id='" + r.id + "'><td class='h'>" +
    esc(String(r.ts).slice(5)) + "</td><td>" + enllacCompte(r.origen) + "</td><td>" + enllacCompte(r.desti) + "</td><td class='n'>" +
    nombre(r.import_usd, 2) + "</td><td>" + esc(r.format) + "</td><td>" + xipsFlags(r) + "</td><td class='n'>" + prob(r.p_comb) +
    "</td></tr>").join("") + "</table>";
}
function pintaCompte(caixa, c) {
  const net = c.entrades.total - c.sortides.total;
  let h = "<div class='cap-detall'><h2>Compte " + esc(c.compte) + "</h2><span>" +
    (DADES ? "" : "<button class='petit' id='actualitza-compte'>Actualitza</button> ") +
    "<button class='petit' id='cua-compte'>Veure'n les alertes a la cua</button> <button class='petit' id='tanca-compte'>Tanca</button></span></div>";
  h += "<p class='nota'>" + (c.banc ? "Banc " + esc(c.banc) + ". " : "") + "Activitat puntuada entre " + esc(c.primer) + " i " + esc(c.darrer) +
    ". Formats: " + Object.entries(c.formats).map(([f, n]) => esc(f) + " " + n).join(", ") + ".</p>";
  h += "<section class='kpis petits'>" + [
    ["Cobraments: " + nombre(c.entrades.n, 0) + " de " + nombre(c.entrades.contraparts, 0) + " comptes", nombre(c.entrades.total, 0) + " USD"],
    ["Pagaments: " + nombre(c.sortides.n, 0) + " a " + nombre(c.sortides.contraparts, 0) + " comptes", nombre(c.sortides.total, 0) + " USD"],
    ["Saldo del període (cobrat menys pagat)", (net < 0 ? "menys " : "") + nombre(Math.abs(net), 0) + " USD"],
    ["Transaccions amb alerta per sistema", MODELS.map(m => CURT[m] + " " + c.alertes_per_model[m]).join(", ")]
  ].map(([t, v]) => "<div class='kpi'><b>" + v + "</b><span>" + t + "</span></div>").join("") + "</section>";
  if (c.patrons.length) {
    h += "<p>Participa en els patrons injectats: " + c.patrons.map(p => "<a href='#patro/" + esc(p) + "'>" + esc(p) + "</a>").join(", ") + ".</p>";
  }
  h += "<h3>Diners que entren i surten per hora</h3><div id='flux-compte'></div>";
  h += "<h3>Relacions del compte</h3><p class='nota'>Tot el període processat. Fes clic en un compte per obrir-lo o ampliar-ne el veïnatge, i en una fletxa per obrir la transacció.</p><div id='graf-compte' class='graf'></div>";
  h += "<h3>Contraparts principals (per import)</h3><p class='nota'>Fes clic en una fila per obrir el compte.</p><table><tr><th>Compte</th><th class='n'>Li paga</th><th class='n'>USD pagats</th>" +
    "<th class='n'>En cobra</th><th class='n'>USD cobrats</th><th class='n'>Amb alerta</th></tr>" +
    c.contraparts.map(r => "<tr class='clic' data-c='" + esc(r.compte) + "'><td>" + enllacCompte(r.compte) + "</td><td class='n'>" + r.n_sortides + "</td><td class='n'>" +
      nombre(r.sortides, 2) + "</td><td class='n'>" + r.n_entrades + "</td><td class='n'>" + nombre(r.entrades, 2) +
      "</td><td class='n'>" + r.alertes + "</td></tr>").join("") + "</table>";
  h += "<h3>Transaccions amb alerta</h3>" + taulaTx(c.alertades, "Cap transacció amb alerta.");
  if (!DADES) { h += "<details><summary>Darreres transaccions del compte</summary>" + taulaTx(c.recents, "Cap transacció.") + "</details>"; }
  caixa.innerHTML = h;
  graficFlux(document.getElementById("flux-compte"), c.per_hora);
  const fixos = {}; fixos[c.compte] = [0.5, 0.5];
  dibuixaGraf(document.getElementById("graf-compte"), c.graf, {fixos: fixos});
  caixa.querySelectorAll("tr.clic").forEach(f => f.addEventListener("click", ev => {
    if (ev.target.closest("a")) { return; }
    location.hash = f.dataset.c !== undefined ? "#comptes/" + encodeURIComponent(f.dataset.c) : "#alertes/" + f.dataset.id;
  }));
  document.getElementById("tanca-compte").onclick = () => { location.hash = "#comptes"; };
  document.getElementById("cua-compte").onclick = () => {
    S.filtres.compte = c.compte; document.getElementById("f-compte").value = c.compte;
    S.limit = 100; S.canvis = true; S.seleccio = null; location.hash = "#alertes";
  };
  const b = document.getElementById("actualitza-compte");
  if (b) { b.onclick = () => obreCompte(c.compte, true); }
}

// Vista Sistema i patrons

function pintaSistema() {
  const e = S.estat;
  if (!e) { return; }
  if (!S.revPintat ? true : Date.now() - S.revPintat > 5000) { S.revPintat = Date.now(); pintaRevisions(); }
  const servides = [...S.tx.values()].filter(t => t.models[SERVIT] !== undefined);
  const hores = hores48(servides);
  graficHores(document.getElementById("grafic-hores"), hores, {capacitat: true, enCurs: e.fase === "directe", seleccionada: null});
  document.getElementById("taula-hores").innerHTML = "<table><tr><th>Hora</th><th class='n'>Alertes</th></tr>" +
    hores.map(h => "<tr><td>" + etiquetaHora(h.h) + "</td><td class='n'>" + h.n + "</td></tr>").join("") + "</table>";
  graficModels(e.models);
  pintaLatencia(e);
  retro(e);
}
function graficEtapes(caixa, etapes) {
  caixa.textContent = "";
  const claus = Object.keys(ETAPES).filter(k => etapes[k]);
  if (!claus.length) { return; }
  const W = amplada(caixa, 520), fila = 24, E = 150, D = 120, H = claus.length * fila + 8;
  const svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img", "aria-label": "Càlcul per etapa"});
  const maxim = Math.max(1e-6, ...claus.map(k => etapes[k].p95));
  const x = v => E + (W - E - D) * v / maxim;
  claus.forEach((k, i) => {
    const y = i * fila + 6, v = etapes[k];
    const nom = el("text", {x: 0, y: y + 12, class: "etiq"});
    nom.textContent = ETAPES[k]; svg.append(nom);
    const w = Math.max(x(v.p50) - E, 1);
    svg.append(el("path", {fill: "var(--s1)", d: "M" + E + "," + y + " H" + (E + w - Math.min(4, w)) + " Q" + (E + w) + "," + y + " " +
      (E + w) + "," + (y + Math.min(4, w)) + " V" + (y + 14 - Math.min(4, w)) + " Q" + (E + w) + "," + (y + 14) + " " +
      (E + w - Math.min(4, w)) + "," + (y + 14) + " H" + E + " Z"}));
    svg.append(el("line", {x1: x(v.p95), x2: x(v.p95), y1: y - 2, y2: y + 16, stroke: "var(--text-primary)", "stroke-width": 2}));
    const t = el("text", {x: Math.max(x(v.p95), E + w) + 8, y: y + 12, class: "tick"});
    t.textContent = nombre(v.p50, 1) + " / " + nombre(v.p95, 1) + " ms"; svg.append(t);
    const zona = el("rect", {x: 0, y: y - 4, width: W, height: fila, fill: "transparent"});
    zona.addEventListener("mousemove", ev => tip(ev, ETAPES[k] + "\nmediana: " + nombre(v.p50, 2) + " ms\np95: " + nombre(v.p95, 2) + " ms"));
    zona.addEventListener("mouseleave", amaga);
    svg.append(zona);
  });
  caixa.append(svg);
  const ll = document.createElement("div");
  ll.className = "llegenda";
  ll.innerHTML = "<span><svg width='12' height='12'><rect width='12' height='12' rx='2' fill='var(--s1)'/></svg>Mediana</span>" +
    "<span><svg width='12' height='12'><line x1='6' y1='0' x2='6' y2='12' stroke='var(--text-primary)' stroke-width='2'/></svg>p95</span>" +
    "<span>Xifres: mediana / p95</span>";
  caixa.append(ll);
}
function graficLots(caixa, serie, p95) {
  caixa.textContent = "";
  if (!serie ? true : serie.length < 2) { caixa.innerHTML = "<p class='nota'>Encara no hi ha prou lots.</p>"; return; }
  const W = amplada(caixa, 520), H = 190, E = 48, B = 22, T = 10, Dr = 8;
  const svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img", "aria-label": "Càlcul de cada lot"});
  const maxim = Math.max(...serie.map(s => s[1]), p95) * 1.1;
  const x = i => E + (W - E - Dr) * i / (serie.length - 1), y = v => T + (H - T - B) * (1 - v / maxim);
  for (const v of [0, maxim / 2, maxim]) {
    svg.append(el("line", {x1: E, x2: W - Dr, y1: y(v), y2: y(v), class: v === 0 ? "eix" : "grid"}));
    const t = el("text", {x: E - 6, y: y(v) + 4, "text-anchor": "end", class: "tick"});
    t.textContent = nombre(v, 0); svg.append(t);
  }
  for (const i of [0, Math.floor((serie.length - 1) / 2), serie.length - 1]) {
    const t = el("text", {x: x(i), y: H - 6, "text-anchor": i === 0 ? "start" : (i === serie.length - 1 ? "end" : "middle"), class: "tick"});
    t.textContent = horaLot(serie[i][0]); svg.append(t);
  }
  svg.append(el("line", {x1: E, x2: W - Dr, y1: y(p95), y2: y(p95), stroke: "var(--text-secondary)", "stroke-dasharray": "4 4"}));
  const et = el("text", {x: W - Dr, y: y(p95) - 5, "text-anchor": "end", class: "tick"});
  et.textContent = "p95 " + nombre(p95, 0) + " ms"; svg.append(et);
  svg.append(el("path", {d: "M" + serie.map((s, i) => x(i) + "," + y(s[1])).join(" L"), fill: "none", stroke: "var(--s1)",
    "stroke-width": 2, "stroke-linejoin": "round"}));
  const guia = el("line", {y1: T, y2: H - B, stroke: "var(--text-secondary)", "stroke-width": 1, visibility: "hidden"});
  const punt = el("circle", {r: 4, fill: "var(--s1)", stroke: "var(--surface-1)", "stroke-width": 2, visibility: "hidden"});
  svg.append(guia, punt);
  const zona = el("rect", {x: E, y: T, width: W - E - Dr, height: H - T - B, fill: "transparent"});
  zona.addEventListener("mousemove", ev => {
    const r = svg.getBoundingClientRect(), px = (ev.clientX - r.left) * W / r.width;
    const i = Math.max(0, Math.min(serie.length - 1, Math.round((px - E) / (W - E - Dr) * (serie.length - 1))));
    guia.setAttribute("x1", x(i)); guia.setAttribute("x2", x(i)); guia.setAttribute("visibility", "visible");
    punt.setAttribute("cx", x(i)); punt.setAttribute("cy", y(serie[i][1])); punt.setAttribute("visibility", "visible");
    tip(ev, "lot de " + horaLot(serie[i][0]) + "\ncàlcul: " + nombre(serie[i][1], 1) + " ms");
  });
  zona.addEventListener("mouseleave", () => { amaga(); guia.setAttribute("visibility", "hidden"); punt.setAttribute("visibility", "hidden"); });
  svg.append(zona);
  caixa.append(svg);
  const nota = document.createElement("p");
  nota.className = "nota";
  nota.textContent = "Mil·lisegons de càlcul de cada un dels darrers " + serie.length + " lots (hora simulada a l'eix horitzontal).";
  caixa.append(nota);
}
function pintaLatencia(e) {
  const l = e.latencia ? e.latencia : {};
  const oficial = e.fase === "acabat" && e.avaluacio ? e.avaluacio.latencia : null;
  const etapes = l.etapes_ms ? l.etapes_ms : {};
  const lenta = Object.keys(etapes).sort((a, b) => etapes[b].p50 - etapes[a].p50)[0];
  const k = [
    ["Temps fins a la decisió, p95 (límit de D27: 120 s)", nombre(l.decisio_p95_s, 1) + " s"],
    ["Càlcul d'un lot: mediana i p95", nombre(l.lot_p50_ms, 0) + " i " + nombre(l.lot_p95_ms, 0) + " ms"],
    ["Etapa més lenta (mediana)", lenta ? ETAPES[lenta] + ", " + nombre(etapes[lenta].p50, 0) + " ms" : ""],
    ["Lots mesurats", nombre(l.lots, 0)]];
  if (oficial ? oficial.lot_total_ms !== undefined : false) {
    k.push(["Oficial de tota la prova: decisió p95 i lot p95", nombre(oficial.decisio_p95_s, 1) + " s i " + nombre(oficial.lot_total_ms.p95, 0) + " ms"]);
  }
  document.getElementById("kpis-latencia").innerHTML = k.map(([t, v]) => "<div class='kpi'><b>" + v + "</b><span>" + t + "</span></div>").join("");
  graficEtapes(document.getElementById("grafic-etapes"), etapes);
  graficLots(document.getElementById("grafic-lots"), l.serie, l.lot_p95_ms);
  document.getElementById("latencia").innerHTML = "<tr><th>Etapa</th><th class='n'>Mediana</th><th class='n'>p95</th></tr>" +
    Object.keys(ETAPES).filter(k2 => etapes[k2]).map(k2 => "<tr><td>" + ETAPES[k2] + "</td><td class='n'>" +
    nombre(etapes[k2].p50, 1) + "</td><td class='n'>" + nombre(etapes[k2].p95, 1) + "</td></tr>").join("") +
    (l.lot_p95_ms ? "<tr><td><b>Lot sencer</b></td><td class='n'>" + nombre(l.lot_p50_ms, 1) + "</td><td class='n'>" + nombre(l.lot_p95_ms, 1) + "</td></tr>" : "");
}

function retro(e) {
  const caixa = document.getElementById("retro");
  if (e.fase !== "acabat" ? true : !e.avaluacio) { caixa.hidden = true; return; }
  const a = e.avaluacio;
  let h = "<h2>Avaluació retrospectiva (amb etiquetes, només després de la simulació)</h2>" +
    "<table><tr><th>Sistema</th><th class='n'>Alertes al dia</th><th class='n'>Precisió</th>" +
    "<th class='n'>Recall</th><th class='n'>Capacitat</th><th class='n'>Cost relatiu (r = 10)</th>" +
    "<th class='n'>Cost relatiu (r = 100)</th></tr>";
  for (const [m, v] of Object.entries(a.models)) {
    h += "<tr><td>" + esc(m) + "</td><td class='n'>" + nombre(v.alertes_dia, 0) + "</td><td class='n'>" +
      nombre(v.precisio, 3) + "</td><td class='n'>" + nombre(v.recall, 3) + "</td><td class='n'>" +
      nombre(100 * v.us_capacitat, 0) + " %</td><td class='n'>" + nombre(v.costos.r10.cost_relatiu, 3) +
      "</td><td class='n'>" + nombre(v.costos.r100.cost_relatiu, 3) + "</td></tr>";
  }
  h += "</table>";
  if (a.injeccio && a.injeccio.per_model) {
    h += "<h2 style='margin-top:14px'>Patrons injectats</h2><p class='nota'>" +
      Object.entries(a.injeccio.per_model).map(([m, v]) => esc(m) + ": " + v.detectats + " de " +
      a.injeccio.patrons + " (" + Object.entries(v.per_format).map(([f, n]) => f + " " + n).join(", ") +
      ")").join("; ") + ". Fes clic en un patró per veure'n els comptes i el moviment de diners.</p>";
  }
  if (e.patrons) {
    h += "<table><tr><th>Patró</th><th>Tipologia</th><th>Format</th><th class='n'>Potes</th>" +
      "<th class='n'>Alertes e4_s6</th><th class='n'>Alertes E6</th><th class='n'>Alertes comb</th>" +
      "<th>Primera raó de comb_s6_e6</th></tr>" +
      e.patrons.map(p => "<tr class='clic' data-p='" + esc(p.patro) + "'><td><a href='#patro/" + esc(p.patro) + "'>" + esc(p.patro) +
      "</a></td><td>" + esc(p.tipologia) + "</td><td>" + esc(p.format) + "</td><td class='n'>" + p.potes + "</td><td class='n'>" +
      p.alertes_e4 + "</td><td class='n'>" + p.alertes_e6 + "</td><td class='n'>" + p.alertes_comb + "</td><td>" +
      esc(p.primera_rao) + "</td></tr>").join("") + "</table>";
  }
  if (a.veredictes) {
    h += "<p class='nota'>" + Object.entries(a.veredictes).map(([k, v]) => esc(k) + ": " + esc(v)).join("; ") + ".</p>";
  }
  if (caixa.dataset.html !== h) {
    caixa.dataset.html = h;
    caixa.innerHTML = h;
    caixa.querySelectorAll("tr.clic").forEach(f => f.addEventListener("click", ev => {
      if (ev.target.closest("a")) { return; }
      location.hash = "#patro/" + f.dataset.p;
    }));
  }
  caixa.hidden = false;
}
async function obrePatro(id) {
  const caixa = document.getElementById("vista-patro");
  const p = await api("patro", {id: id});
  if (!p ? true : p.patro === undefined) {
    caixa.innerHTML = "<div class='panell'><p class='nota'>Els patrons injectats només es poden veure quan la simulació ha acabat.</p></div>";
    return;
  }
  const det = MODELS.slice(0, 3).map(m => NOM[m] + (p.detectat[m] ? " sí" : " no")).join(", ");
  caixa.innerHTML = "<div class='panell'><div class='cap-detall'><h2>Patró injectat " + esc(p.patro) + ": " + esc(p.tipologia) + " " +
    esc(p.format) + "</h2><a href='#sistema'>Torna a Sistema i rendiment</a></div><p class='nota'>" + p.potes +
    " transaccions a partir de " + esc(p.inici) + ". Detectat (almenys una pota al llindar): " + det + ".</p>" +
    "<div id='graf-patro' class='graf'></div><h3>Potes del patró</h3>" + taulaTx(p.transaccions, "") + "</div>";
  dibuixaGraf(document.getElementById("graf-patro"), p.graf, {fixos: {}});
  caixa.querySelectorAll("tr.clic").forEach(f => f.addEventListener("click", ev => {
    if (ev.target.closest("a")) { return; }
    location.hash = "#alertes/" + f.dataset.id;
  }));
}

// Navegació i refresc

function ruta() {
  const parts = location.hash.replace(/^#/, "").split("/");
  const vista = ["alertes", "comptes", "sistema", "patro"].includes(parts[0]) ? parts[0] : "alertes";
  const arg = parts.length > 1 && parts[1] !== "" ? decodeURIComponent(parts.slice(1).join("/")) : null;
  return {vista: vista, arg: arg};
}
function nomRuta(h) {
  const parts = h.replace(/^#/, "").split("/");
  const arg = parts.length > 1 ? decodeURIComponent(parts.slice(1).join("/")) : "";
  if (parts[0] === "comptes") { return arg ? "Compte " + curt(arg) : "Comptes"; }
  if (parts[0] === "sistema") { return "Sistema"; }
  if (parts[0] === "patro") { return "Patró " + arg; }
  return arg ? "Transacció " + arg : "Alertes";
}
function historial() {
  const h = location.hash ? location.hash : "#alertes";
  const st = history.state;
  if (S.substitueix && S.pos >= 0) {
    S.substitueix = false; S.hist[S.pos] = h;
    try { history.replaceState({i: S.pos}, ""); } catch (err) { /* sense historial */ }
  }
  else if (st && typeof st.i === "number" && S.hist[st.i] === h) { S.pos = st.i; }
  else if (S.hist[S.pos] !== h) {
    S.hist = S.hist.slice(0, S.pos + 1); S.hist.push(h); S.pos = S.hist.length - 1;
    try { history.replaceState({i: S.pos}, ""); } catch (err) { /* sense historial */ }
  }
  document.getElementById("enrere").disabled = S.pos <= 0;
  document.getElementById("endavant").disabled = S.pos >= S.hist.length - 1;
  const ini = Math.max(0, S.pos - 7), fi = Math.min(S.hist.length, S.pos + 3);
  document.getElementById("cami").innerHTML = "<span class='nota' style='margin:0 2px 0 4px'>Camí:</span>" + (ini > 0 ? "<span>\u2026</span>" : "") +
    S.hist.slice(ini, fi).map((x, i) => "<a href='" + esc(x) + "' data-i='" + (ini + i) + "' class='" + (ini + i === S.pos ? "actual" : (ini + i > S.pos ? "endavant" : "")) +
    "' title='" + (ini + i === S.pos ? "Vista actual (en una transacció, torna a començar el gràfic)" : "Torna a aquesta vista") + "'>" + esc(nomRuta(x)) + "</a>").join("<span>\u203A</span>") +
    (fi < S.hist.length ? "<span>\u2026</span>" : "");
  document.querySelectorAll("#cami a").forEach(a => a.onclick = ev => {
    ev.preventDefault();
    const salt = Number(a.dataset.i) - S.pos;
    if (salt !== 0) { history.go(salt); }
    // La transacció actual: torna a començar el gràfic amb ella al centre.
    else if (ruta().vista === "alertes" && S.seleccio !== null) { obreTransaccio(S.seleccio); }
  });
}
function navega() {
  historial();
  const r = ruta();
  document.querySelectorAll(".pestanyes a").forEach(a =>
    a.classList.toggle("actiu", a.dataset.vista === (r.vista === "patro" ? "sistema" : r.vista)));
  for (const v of ["alertes", "comptes", "sistema", "patro"]) { document.getElementById("vista-" + v).hidden = v !== r.vista; }
  amaga();
  if (r.vista === "alertes") {
    S.canvis = true; pintaAlertes();
    if (r.arg !== null) {
      obreTransaccio(Number(r.arg));
      document.getElementById("detall").scrollIntoView({block: "nearest"});
    }
  } else if (r.vista === "comptes") {
    pintaLlistaComptes();
    if (r.arg !== null) { obreCompte(r.arg); } else { document.getElementById("fitxa-compte").hidden = true; }
  } else if (r.vista === "sistema") {
    pintaSistema();
  } else {
    obrePatro(r.arg);
  }
}
async function refresca() {
  try {
    const e = DADES ? DADES.estat : await api("estat", {});
    if (!e) { throw new Error("sense resposta"); }
    if (S.fase !== null && S.fase !== "acabat" && e.fase === "acabat") {
      S.tx.clear(); S.ultim = 0; S.cache.clear(); S.canvis = true;
    }
    S.fase = e.fase; S.estat = e;
    await carregaAlertes();
    await carregaRevisions();
    pintaComu(e);
    const v = ruta().vista;
    if (v === "alertes") { pintaAlertes(); }
    else if (v === "sistema") { pintaSistema(); }
  } catch (err) {
    document.getElementById("fase").textContent = "Sense connexió amb la plataforma";
  }
}
async function descomprimeix(b64) {
  const bytes = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
  const flux = new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"));
  return JSON.parse(await new Response(flux).text());
}
async function inicia() {
  iniciaFiltres();
  iniciaCerca();
  if (DADES ? DADES.comprimit !== undefined : false) {
    document.getElementById("fase").textContent = "Obrint la còpia estàtica\u2026";
    DADES = await descomprimeix(DADES.comprimit);
  }
  window.addEventListener("hashchange", navega);
  document.getElementById("enrere").onclick = () => history.back();
  document.getElementById("endavant").onclick = () => history.forward();
  await refresca();
  navega();
  if (!DADES) { setInterval(refresca, 1000); }
}
inicia();
</script>
</body>
</html>
"""
