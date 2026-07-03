#!/usr/bin/env python3
from __future__ import annotations

import csv
import datetime as dt
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MAP_EMBED_URL = "https://www.google.com/maps/d/u/0/embed?mid=1fYo8R4P75VxKA3TqsiuLsWIqIDEO27U&ehbc=2E312F"


def read_csv(name: str) -> list[dict[str, str]]:
    path = ROOT / name
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def read_lotes() -> list[dict[str, str]]:
    path = ROOT / "lotes.json"
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        rows = data.get("lotes", [])
        return rows if isinstance(rows, list) else []
    return []


def main() -> None:
    generated_at = dt.datetime.now().isoformat(timespec="seconds")
    payload = {
        "eventos": read_csv("radar_leiloes_eventos_futuros.csv"),
        "patios": read_csv("radar_leiloes_patios.csv"),
        "lotes": read_lotes(),
        "gerado_em": generated_at,
        "mapa": MAP_EMBED_URL,
    }
    data = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    html = r'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Radar de Leilões G MAQUINA</title>
<style>
:root{
  color-scheme:light;
  --bg:#f5f6f8;
  --surface:#ffffff;
  --ink:#111111;
  --muted:#6f7480;
  --line:#e4e6eb;
  --black:#0d0f10;
  --black2:#17191b;
  --yellow:#f7b801;
  --yellow2:#ffcd25;
  --green:#079455;
  --blue:#1f3a56;
  --danger:#b42318;
  --radius:8px;
  --shadow:0 14px 34px rgba(15,23,42,.10);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;
  font-family:Inter,Arial,Helvetica,sans-serif;
  background:
    radial-gradient(circle at 95% 10%,rgba(247,184,1,.13),transparent 28%),
    linear-gradient(135deg,#fff 0%,#f4f5f7 46%,#fff 100%);
  color:var(--ink);
}
button,.btn,input,select{
  min-height:42px;
  border:1px solid var(--line);
  border-radius:var(--radius);
  background:#fff;
  color:var(--ink);
  font:inherit;
}
button,.btn{
  cursor:pointer;
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:8px;
  padding:10px 14px;
  text-decoration:none;
  font-weight:800;
}
button:hover,.btn:hover{filter:brightness(.98)}
input,select{width:100%;padding:0 13px;outline:none}
input:focus,select:focus{border-color:var(--yellow);box-shadow:0 0 0 4px rgba(247,184,1,.18)}
input::placeholder{color:#8b9099}
h1,h2,h3,p{margin:0}
h1{font-size:30px;line-height:1.05;letter-spacing:-.02em}
h2{font-size:18px;letter-spacing:-.01em}
h3{font-size:15px;line-height:1.2}
.app-shell{
  width:min(1440px,100%);
  min-height:100vh;
  margin:0 auto;
  display:grid;
  grid-template-columns:242px minmax(0,1fr);
  background:#fff;
  box-shadow:0 0 0 1px rgba(17,17,17,.05);
}
.sidebar{
  position:sticky;
  top:0;
  height:100vh;
  display:flex;
  flex-direction:column;
  gap:22px;
  padding:26px 20px;
  background:linear-gradient(180deg,#101213 0%,#17191b 58%,#0c0d0e 100%);
  color:#fff;
}
.brand-row{display:flex;align-items:center;gap:10px;padding:4px 4px 18px}
.logo-mark{
  width:34px;height:34px;border-radius:10px;
  background:linear-gradient(145deg,var(--yellow2),var(--yellow));
  color:#111;
  display:grid;place-items:center;
  font-weight:1000;
  box-shadow:0 8px 18px rgba(247,184,1,.28);
}
.brand-name{font-weight:1000;letter-spacing:.02em;font-size:15px}
.nav-list{display:grid;gap:9px}
.nav-item{
  justify-content:flex-start;
  width:100%;
  border:0;
  color:#d8dce2;
  background:transparent;
  padding:12px 13px;
  border-radius:8px;
}
.nav-item.active{background:var(--yellow);color:#111}
.nav-item .ico{width:22px;text-align:center}
.sidebar-card{
  margin-top:auto;
  overflow:hidden;
  min-height:180px;
  border-radius:8px;
  border:1px solid rgba(255,255,255,.10);
  background:
    linear-gradient(160deg,rgba(0,0,0,.35),rgba(247,184,1,.72)),
    url("https://images.unsplash.com/photo-1581094288338-2314dddb7ece?auto=format&fit=crop&w=800&q=80") center/cover;
  padding:16px;
  display:flex;
  flex-direction:column;
  justify-content:flex-end;
}
.sidebar-card b{font-size:14px}
.sidebar-card span{font-size:12px;color:#f5f5f5;margin-top:8px;line-height:1.35}
.content{min-width:0;padding:28px 30px 34px;background:#fff}
.topbar{
  display:flex;
  align-items:flex-start;
  justify-content:space-between;
  gap:18px;
  margin-bottom:18px;
}
.title-block p{margin-top:7px;color:var(--muted);font-size:14px}
.update-badge{
  display:flex;
  align-items:center;
  gap:10px;
  color:var(--muted);
  font-size:13px;
  white-space:nowrap;
}
.bell{
  width:42px;height:42px;
  border:1px solid var(--line);
  border-radius:999px;
  display:grid;
  place-items:center;
  color:#111;
}
.search-card{
  display:grid;
  gap:13px;
  padding:0;
  margin-bottom:18px;
}
.search-line{
  display:grid;
  grid-template-columns:minmax(220px,1fr) 112px;
  gap:10px;
}
.search-wrap{position:relative}
.search-wrap input{
  min-height:58px;
  padding-left:52px;
  font-size:17px;
  border-color:#cfd3da;
}
.search-icon{
  position:absolute;
  left:18px;
  top:50%;
  transform:translateY(-50%);
  font-size:23px;
  color:#222;
}
.primary{
  border-color:var(--yellow);
  background:var(--yellow);
  color:#111;
}
.primary:hover{background:var(--yellow2)}
.filter-row{
  display:flex;
  gap:10px;
  flex-wrap:wrap;
}
.filter-select{
  width:auto;
  min-width:132px;
  border-radius:999px;
  min-height:40px;
  font-size:13px;
  font-weight:800;
  color:#353941;
  padding:0 34px 0 14px;
}
.filter-select.wide{min-width:168px}
.stats-grid{
  display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));
  gap:12px;
  margin-bottom:18px;
}
.stat{
  border:1px solid var(--line);
  border-radius:8px;
  padding:14px;
  background:#fff;
}
.stat span{
  display:block;
  color:var(--muted);
  font-size:12px;
  font-weight:800;
  text-transform:uppercase;
  letter-spacing:.04em;
}
.stat strong{
  display:block;
  margin-top:7px;
  font-size:25px;
  line-height:1;
}
.dashboard{
  display:grid;
  grid-template-columns:minmax(320px,.86fr) minmax(0,1.6fr);
  gap:14px;
  align-items:start;
}
.panel{
  border:1px solid var(--line);
  border-radius:8px;
  background:#fff;
  overflow:hidden;
}
.section-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:12px;
  padding:14px;
}
.tiny-btn{
  min-height:34px;
  padding:7px 12px;
  border-radius:999px;
  font-size:12px;
  font-weight:900;
  background:#fff;
}
.map-panel{height:388px}
.map-frame{height:324px;background:#f6f1e8;position:relative}
.map-frame iframe{width:100%;height:100%;border:0;display:block}
.map-overlay{
  pointer-events:none;
  position:absolute;
  inset:auto 14px 14px 14px;
  display:flex;
  gap:8px;
  flex-wrap:wrap;
}
.map-pill{
  border-radius:999px;
  padding:7px 10px;
  background:rgba(17,17,17,.84);
  color:#fff;
  font-size:12px;
  font-weight:900;
}
.featured-grid{
  display:grid;
  grid-template-columns:repeat(3,minmax(0,1fr));
  gap:10px;
  padding:0 14px 14px;
}
.cards-grid{
  display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));
  gap:12px;
  padding:0 14px 14px;
}
.auction-card{
  overflow:hidden;
  border:1px solid #d9dde4;
  border-radius:8px;
  background:#fff;
  box-shadow:none;
  min-width:0;
}
.auction-card.featured{box-shadow:0 10px 24px rgba(15,23,42,.08)}
.photo{
  position:relative;
  height:142px;
  background:#e9edf2;
  overflow:hidden;
}
.featured .photo{height:158px}
.photo img{
  width:100%;
  height:100%;
  object-fit:cover;
  display:block;
  filter:saturate(1.02) contrast(1.02);
  transition:transform .25s ease;
}
.auction-card:hover .photo img{transform:scale(1.035)}
.status-chip{
  position:absolute;
  top:9px;
  left:9px;
  border-radius:5px;
  padding:5px 8px;
  color:#fff;
  font-size:11px;
  font-weight:1000;
  letter-spacing:.02em;
}
.status-chip.live{background:var(--green)}
.status-chip.soon{background:var(--blue)}
.lot-chip{
  position:absolute;
  right:9px;
  top:9px;
  border-radius:5px;
  padding:5px 8px;
  background:rgba(17,17,17,.86);
  color:#fff;
  font-size:11px;
  font-weight:900;
}
.card-body{padding:10px 11px 11px}
.card-title{
  min-height:38px;
  font-size:15px;
  font-weight:1000;
  line-height:1.22;
  display:-webkit-box;
  -webkit-line-clamp:2;
  -webkit-box-orient:vertical;
  overflow:hidden;
}
.card-meta{
  margin-top:7px;
  color:#59606a;
  font-size:12px;
  line-height:1.42;
  display:grid;
  gap:2px;
}
.count-label{
  margin-top:10px;
  font-size:11px;
  color:#7a7f88;
  font-weight:800;
}
.countdown{
  display:flex;
  gap:8px;
  align-items:end;
  margin-top:2px;
  color:#bd7600;
}
.countdown strong{
  font-size:20px;
  line-height:1;
  font-variant-numeric:tabular-nums;
}
.countdown span{
  display:block;
  font-size:9px;
  color:#7b6a44;
  text-align:center;
  margin-top:1px;
}
.card-actions{
  display:flex;
  gap:8px;
  margin-top:11px;
}
.card-actions .btn,.card-actions button{
  min-height:34px;
  flex:1;
  border-radius:6px;
  padding:7px 9px;
  font-size:12px;
}
.soft-btn{background:#fff;color:#111}
.others{margin-top:14px}
.empty{
  padding:30px 14px;
  text-align:center;
  color:var(--muted);
}
.hidden{display:none!important}
.reminders-list{
  display:grid;
  gap:10px;
  padding:0 14px 14px;
}
.reminder-row{
  display:grid;
  grid-template-columns:minmax(0,1fr) auto;
  gap:12px;
  border:1px solid var(--line);
  border-radius:8px;
  padding:14px;
}
.reminder-title{font-weight:1000}
.reminder-meta{margin-top:5px;color:var(--muted);font-size:13px;line-height:1.4}
.reminder-count{margin-top:8px;color:#bd7600;font-weight:1000}
.reminder-form{
  display:grid;
  grid-template-columns:1fr 140px 1fr;
  gap:8px;
  margin-top:12px;
}
.reminder-form label{
  display:grid;
  gap:5px;
  color:#59606a;
  font-size:11px;
  font-weight:900;
  text-transform:uppercase;
}
.danger{border-color:#f1c7c1;color:var(--danger);background:#fff}
.mobile-top,.bottom-nav{display:none}
@media(max-width:1180px){
  .dashboard{grid-template-columns:1fr}
  .map-panel{height:auto}
  .map-frame{height:310px}
  .cards-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
}
@media(max-width:860px){
  body{background:#fff}
  .app-shell{display:block;box-shadow:none}
  .sidebar{display:none}
  .content{padding:0 14px 86px}
  .mobile-top{
    display:flex;
    align-items:center;
    justify-content:space-between;
    margin:0 -14px 16px;
    padding:18px 14px 13px;
    background:#101213;
    color:#fff;
  }
  .mobile-top .brand-row{padding:0}
  .topbar{display:block;margin-bottom:14px}
  .title-block h1{font-size:24px}
  .update-badge{margin-top:8px;white-space:normal}
  .search-line{grid-template-columns:1fr 48px}
  .search-wrap input{min-height:46px;font-size:14px;padding-left:42px}
  .search-icon{left:14px;font-size:18px}
  .primary.search-btn{font-size:0;padding:0}
  .primary.search-btn::before{content:"🔎";font-size:18px}
  .filter-row{overflow:auto;flex-wrap:nowrap;padding-bottom:4px}
  .filter-select{min-width:116px;font-size:12px}
  .stats-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .dashboard{gap:12px}
  .map-frame{height:176px}
  .featured-grid{grid-template-columns:1fr;padding:0 10px 10px}
  .auction-card.featured{
    display:grid;
    grid-template-columns:42% 1fr;
  }
  .auction-card.featured .photo{height:100%}
  .cards-grid{grid-template-columns:1fr;padding:0 10px 10px}
  .auction-card.compact{
    display:grid;
    grid-template-columns:42% 1fr;
  }
  .auction-card.compact .photo{height:100%}
  .card-title{min-height:auto;font-size:14px}
  .countdown strong{font-size:17px}
  .card-actions{display:none}
  .reminder-row{grid-template-columns:1fr}
  .reminder-form{grid-template-columns:1fr}
  .bottom-nav{
    position:fixed;
    z-index:20;
    left:0;
    right:0;
    bottom:0;
    display:grid;
    grid-template-columns:repeat(5,1fr);
    background:#fff;
    border-top:1px solid var(--line);
    padding:7px 5px max(7px,env(safe-area-inset-bottom));
  }
  .bottom-nav button{
    min-height:46px;
    padding:4px;
    border:0;
    background:#fff;
    border-radius:7px;
    color:#111;
    display:grid;
    gap:2px;
    font-size:10px;
    font-weight:800;
  }
  .bottom-nav button.active{color:#bd7600;background:#fff7df}
  .bottom-nav .ico{font-size:17px}
}
@media(max-width:520px){
  .content{padding-left:10px;padding-right:10px}
  .mobile-top{margin-left:-10px;margin-right:-10px}
  .section-head{padding:12px 10px}
  .stats-grid{gap:8px}
  .stat{padding:11px}
  .stat strong{font-size:22px}
  .map-overlay{display:none}
}
</style>
</head>
<body>
<div class="app-shell">
  <aside class="sidebar" aria-label="Menu principal">
    <div class="brand-row">
      <div class="logo-mark">G</div>
      <div class="brand-name">G MAQUINA</div>
    </div>
    <nav class="nav-list">
      <button class="nav-item active" data-mode="all"><span class="ico">⌕</span> Radar de Leilões</button>
      <button class="nav-item" data-mode="live"><span class="ico">◉</span> Leilões ao vivo</button>
      <button class="nav-item" data-mode="soon"><span class="ico">◷</span> Em breve</button>
      <button class="nav-item" data-mode="favorites"><span class="ico">☆</span> Favoritos</button>
      <button class="nav-item" data-mode="monitor"><span class="ico">⇄</span> Meus lances</button>
      <button class="nav-item" data-mode="reports"><span class="ico">▣</span> Relatórios</button>
    </nav>
    <div class="sidebar-card">
      <b>G MAQUINA</b>
      <span>Força para construir. Inteligência para vencer.</span>
    </div>
  </aside>

  <main class="content">
    <div class="mobile-top">
      <div class="brand-row">
        <div class="logo-mark">G</div>
        <div class="brand-name">G MAQUINA</div>
      </div>
      <div class="bell">⌁</div>
    </div>

    <section id="radarScreen">
      <div class="topbar">
        <div class="title-block">
          <h1>Radar de Leilões G MAQUINA</h1>
          <p>Busque máquinas, veículos, caminhões e oportunidades em leilões do Brasil.</p>
        </div>
        <div class="update-badge">
          <span id="topAtualizado">Atualizado hoje às --</span>
          <span class="bell">⌁</span>
        </div>
      </div>

      <div class="search-card">
        <div class="search-line">
          <div class="search-wrap">
            <span class="search-icon">⌕</span>
            <input id="q" type="search" placeholder="Trator de esteira, Corolla, caminhão, retro, Palio...">
          </div>
          <button class="primary search-btn" id="btnBuscar" type="button">Buscar</button>
        </div>
        <div class="filter-row">
          <select class="filter-select" id="categoria" aria-label="Categoria">
            <option value="">Máquinas</option>
            <option value="maquinas">Máquinas</option>
            <option value="veiculos">Veículos</option>
            <option value="caminhoes">Caminhões</option>
            <option value="sucatas">Sucatas</option>
            <option value="produtos">Produtos</option>
            <option value="todos">Tudo</option>
          </select>
          <select class="filter-select wide" id="leiloeiro" aria-label="Leiloeiro">
            <option value="">Leiloeiro</option>
          </select>
          <select class="filter-select wide" id="cidade" aria-label="Cidade">
            <option value="">Cidade</option>
          </select>
          <select class="filter-select" id="dataFiltro" aria-label="Data">
            <option value="">Data</option>
            <option value="hoje">Hoje</option>
            <option value="7">7 dias</option>
            <option value="30">30 dias</option>
          </select>
          <select class="filter-select" id="uf" aria-label="UF">
            <option value="">UF</option>
          </select>
          <button class="tiny-btn" id="btnLimpar" type="button">Mais filtros</button>
        </div>
      </div>

      <div class="stats-grid">
        <div class="stat"><span>Leilões futuros</span><strong id="stEventos">0</strong></div>
        <div class="stat"><span>Lotes indexados</span><strong id="stLotes">0</strong></div>
        <div class="stat"><span>Ao vivo</span><strong id="stAoVivo">0</strong></div>
        <div class="stat"><span>Favoritos</span><strong id="stSalvos">0</strong></div>
      </div>

      <div class="dashboard" id="resultadosPanel">
        <section class="panel map-panel">
          <div class="section-head">
            <h2>Mapa de leilões</h2>
            <button class="tiny-btn" id="btnAbrirMapa" type="button">Abrir mapa</button>
          </div>
          <div class="map-frame">
            <iframe id="mapaIframe" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mapa Google My Maps dos leilões"></iframe>
            <div class="map-overlay">
              <span class="map-pill" id="mapLotes">0 lotes</span>
              <span class="map-pill" id="mapEventos">0 leilões</span>
            </div>
          </div>
        </section>

        <section class="panel">
          <div class="section-head">
            <h2 id="featuredTitle">Leilões em destaque</h2>
            <button class="tiny-btn" id="btnVerTodos" type="button">Ver todos</button>
          </div>
          <div class="featured-grid" id="featuredGrid"></div>
        </section>
      </div>

      <section class="panel others">
        <div class="section-head">
          <h2 id="othersTitle">Outros leilões</h2>
          <span id="statusBusca" class="update-badge">Pronto.</span>
        </div>
        <div class="cards-grid" id="cardsGrid"></div>
      </section>
    </section>

    <section id="favoritesScreen" class="hidden">
      <div class="topbar">
        <div class="title-block">
          <h1>Favoritos e lembretes</h1>
          <p>Leilões salvos com contador de tempo e observação de lance.</p>
        </div>
      </div>
      <div class="panel">
        <div class="section-head">
          <h2>Meus interesses</h2>
          <span id="statusLembretes" class="update-badge">Nenhum salvo ainda.</span>
        </div>
        <div class="reminders-list" id="listaLembretes"></div>
      </div>
    </section>

    <section id="monitorScreen" class="hidden">
      <div class="topbar">
        <div class="title-block">
          <h1>Meus lances</h1>
          <p>Área preparada para monitoramento de lances quando o robô por leiloeiro estiver ativo.</p>
        </div>
      </div>
      <div class="panel">
        <div class="section-head">
          <h2>Monitoramento</h2>
          <button class="tiny-btn" id="btnCarregarMonitor" type="button">Carregar monitoramento</button>
        </div>
        <div class="reminders-list" id="listaMonitor"></div>
      </div>
    </section>

    <section id="reportsScreen" class="hidden">
      <div class="topbar">
        <div class="title-block">
          <h1>Relatórios</h1>
          <p>Resumo da base para análise rápida do Radar de Leilões G MAQUINA.</p>
        </div>
      </div>
      <div class="stats-grid">
        <div class="stat"><span>Eventos no mapa</span><strong id="rpEventos">0</strong></div>
        <div class="stat"><span>Lotes capturados</span><strong id="rpLotes">0</strong></div>
        <div class="stat"><span>Pátios</span><strong id="rpPatios">0</strong></div>
        <div class="stat"><span>Atualização</span><strong id="rpAtualizacao">--</strong></div>
      </div>
    </section>
  </main>
</div>

<nav class="bottom-nav" aria-label="Navegação mobile">
  <button class="active" data-mode="all"><span class="ico">⌕</span><span>Radar</span></button>
  <button data-mode="live"><span class="ico">◉</span><span>Ao vivo</span></button>
  <button data-mode="soon"><span class="ico">◷</span><span>Em breve</span></button>
  <button data-mode="favorites"><span class="ico">☆</span><span>Favoritos</span></button>
  <button data-mode="monitor"><span class="ico">☰</span><span>Menu</span></button>
</nav>

<script id="radar-data" type="application/json">__RADAR_DATA__</script>
<script>
const BASE=JSON.parse(document.getElementById('radar-data').textContent);
const STORE='radar_leiloes_interesses_v3';
const SEARCH_STORE='radar_leiloes_busca_v1';
const $=id=>document.getElementById(id);
const norm=v=>String(v||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLocaleLowerCase('pt-BR');
const moneyText=v=>String(v||'').trim();
const SEARCH_GROUPS={
  maquinas:['maquina','maquinas','trator','tratores','esteira','escavadeira','carregadeira','pa','pá','retro','retroescavadeira','motoniveladora','patrol','rolo','compactador','d8','d7','komatsu','caterpillar','new holland','dynapac'],
  veiculos:['veiculo','veiculos','carro','carros','automovel','automoveis','palio','corolla','hilux','strada','uno','gol','fiat','toyota','ford','chevrolet','renault','suv','camionete','caminhonete'],
  caminhoes:['caminhao','caminhões','caminhoes','truck','basculante','carreta','cavalo','ônibus','onibus','van','vans','mercedes','volvo','scania','iveco'],
  sucatas:['sucata','sucatas','ferro','metal','residuo','residuos'],
  produtos:['produto','produtos','equipamento','equipamentos','cadeira','cadeiras','mesa','mesas','mobiliario','moveis','movel'],
};
const PHOTO_LIBRARY={
  maquinas:[
    'https://images.unsplash.com/photo-1581094288338-2314dddb7ece?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1581094794329-c8112a89af12?auto=format&fit=crop&w=900&q=82'
  ],
  caminhoes:[
    'https://images.unsplash.com/photo-1601584115197-04ecc0da31d7?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1519003722824-194d4455a60c?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1532635042-a6f6ad4745f9?auto=format&fit=crop&w=900&q=82'
  ],
  veiculos:[
    'https://images.unsplash.com/photo-1542362567-b07e54358753?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1493238792000-8113da705763?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1502877338535-766e1452684a?auto=format&fit=crop&w=900&q=82'
  ],
  sucatas:[
    'https://images.unsplash.com/photo-1516937941344-00b4e0337589?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1530124566582-a618bc2615dc?auto=format&fit=crop&w=900&q=82'
  ],
  produtos:[
    'https://images.unsplash.com/photo-1581092160607-ee22621dd758?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1553413077-190dd305871c?auto=format&fit=crop&w=900&q=82'
  ],
  default:[
    'https://images.unsplash.com/photo-1581092162384-8987c1d64718?auto=format&fit=crop&w=900&q=82',
    'https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=900&q=82'
  ]
};
let currentMode='all';
let currentRows=[];

function esc(v){return String(v||'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function firstLink(v){return String(v||'').split(' | ')[0].trim()}
function rowName(row){return row.titulo||row.nome||row.evento||''}
function rowLink(row){return firstLink(row.link_lote||row.link||row.link_evento||'')}
function rowLocal(row){return row.local||row.endereco_ou_localizacao||''}
function rowDate(row){return row.data_original||row.data||'sem data'}
function rowHour(row){return row.hora||row.hora_marcador||''}
function rowDescription(row){return row.descricao||row.evento||''}
function rowLeiloeiro(row){return row.leiloeiro||domainFromLink(rowLink(row))||'Leiloeiro'}
function rowType(row){return row.titulo?'Lote':'Evento'}
function domainFromLink(v){try{return new URL(firstLink(v)).hostname.replace(/^www\./,'')}catch(e){return ''}}
function parseHour(value){const m=String(value||'').match(/(\d{1,2})[:h](\d{2})?/i);if(!m)return '08:00';const h=String(Math.min(23,Number(m[1]))).padStart(2,'0');const min=String(Math.min(59,Number(m[2]||0))).padStart(2,'0');return h+':'+min}
function displayHour(value){const hour=parseHour(value);return hour==='08:00'&&!String(value||'').trim()?'':hour}
function auctionStart(row){if(!row.data)return '';return row.data+'T'+parseHour(rowHour(row))}
function cityFromRow(row){
  const local=String(rowLocal(row)||row.evento||row.nome||'').replace(/\s+/g,' ').trim();
  let city=local.split(',')[0]||local.split(' - ')[0]||'';
  city=city.replace(/\[[^\]]+\]/g,'').replace(/\b(Brasil|Brazil)\b/gi,'').trim();
  return city.slice(0,46);
}
function key(row){return btoa(unescape(encodeURIComponent(rowName(row)+'|'+rowLink(row)+'|'+(row.data||'')))).slice(0,48)}
function formatDateTime(value){
  if(!value)return '--';
  const date=new Date(value);
  if(Number.isNaN(date.getTime()))return value;
  return date.toLocaleString('pt-BR',{dateStyle:'short',timeStyle:'short',hourCycle:'h23'});
}
function formatTodayTime(value){
  const date=new Date(value);
  if(Number.isNaN(date.getTime()))return 'Atualizado hoje às --';
  return 'Atualizado hoje às '+date.toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit',hourCycle:'h23'});
}
function todayIso(){const d=new Date();return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`}
function daysFromNow(row){
  if(!row.data)return 9999;
  const base=new Date(todayIso()+'T00:00:00');
  const date=new Date(row.data+'T00:00:00');
  if(Number.isNaN(date.getTime()))return 9999;
  return Math.round((date-base)/86400000);
}
function isUpcoming(row){return !row.data||row.data>=todayIso()}
function countdownParts(value){
  if(!value)return {ended:false,d:'--',h:'--',m:'--',s:'--',label:'Início não informado'};
  const target=new Date(value);
  if(Number.isNaN(target.getTime()))return {ended:false,d:'--',h:'--',m:'--',s:'--',label:'Início não informado'};
  let diff=target.getTime()-Date.now();
  if(diff<=0)return {ended:true,d:'00',h:'00',m:'00',s:'00',label:'Leilão já começou'};
  const d=Math.floor(diff/86400000);diff-=d*86400000;
  const h=Math.floor(diff/3600000);diff-=h*3600000;
  const m=Math.floor(diff/60000);diff-=m*60000;
  const s=Math.floor(diff/1000);
  return {ended:false,d:String(d).padStart(2,'0'),h:String(h).padStart(2,'0'),m:String(m).padStart(2,'0'),s:String(s).padStart(2,'0'),label:`Faltam ${d} dia(s), ${h}h e ${m}min`};
}
function statusFor(row){
  const start=auctionStart(row);
  if(!start)return 'soon';
  const target=new Date(start);
  if(Number.isNaN(target.getTime()))return 'soon';
  const diff=target.getTime()-Date.now();
  if(diff<=86400000 && diff>=-21600000)return 'live';
  return 'soon';
}
function categoryFromRow(row){
  const hay=norm([rowName(row),rowDescription(row),row.evento,row.local,row.link,row.link_lote,row.leiloeiro].join(' '));
  for(const [cat,words] of Object.entries(SEARCH_GROUPS)){
    if(words.some(w=>hay.includes(norm(w))))return cat;
  }
  return 'default';
}
function photoFor(row,idx){
  const cat=categoryFromRow(row);
  const list=PHOTO_LIBRARY[cat]||PHOTO_LIBRARY.default;
  return list[Math.abs(hashCode(rowName(row)+idx))%list.length];
}
function hashCode(str){let h=0;for(let i=0;i<str.length;i++){h=((h<<5)-h)+str.charCodeAt(i);h|=0}return h}
function text(row){return ['titulo','nome','evento','uf','data','data_original','hora','hora_marcador','local','endereco_ou_localizacao','descricao','lance_atual','lote','link','link_lote','link_evento','leiloeiro'].map(k=>norm(row[k])).join(' ')}
function alternatives(term){
  const base=new Set([term]);
  if(term.endsWith('s'))base.add(term.slice(0,-1));else base.add(term+'s');
  for(const group of Object.values(SEARCH_GROUPS)){
    if(group.map(norm).includes(term))group.forEach(x=>base.add(norm(x)));
  }
  return [...base].filter(Boolean);
}
function allRows(){return (BASE.lotes||[]).concat(BASE.eventos||[])}
function loadSaved(){try{return JSON.parse(localStorage.getItem(STORE)||'[]')}catch(e){return[]}}
function saveSaved(rows){localStorage.setItem(STORE,JSON.stringify(rows));updateSavedCount();renderReminders()}
function isSaved(row){const k=key(row);return loadSaved().some(x=>x.key===k)}
function addSaved(row){
  const saved=loadSaved();
  const k=key(row);
  if(saved.some(x=>x.key===k))return;
  const inicio=auctionStart(row);
  saved.push({key:k,nome:rowName(row),uf:row.uf,data:row.data,data_original:row.data_original,hora:rowHour(row),local:rowLocal(row),link:rowLink(row),descricao:rowDescription(row),inicio:inicio,lanceMax:row.lance_atual||'',obs:''});
  saveSaved(saved);
}
function removeSaved(k){saveSaved(loadSaved().filter(x=>x.key!==k));search()}
function updateReminder(k,field,value){
  const saved=loadSaved();
  const item=saved.find(x=>x.key===k);
  if(item){item[field]=value;saveSaved(saved)}
}
function setup(){
  BASE.lotes=BASE.lotes||[];
  BASE.eventos=BASE.eventos||[];
  BASE.patios=BASE.patios||[];
  $('mapaIframe').src=BASE.mapa||'';
  $('topAtualizado').textContent=formatTodayTime(BASE.gerado_em);
  $('q').value=localStorage.getItem(SEARCH_STORE)||'';
  const rows=allRows();
  const ufs=[...new Set(rows.concat(BASE.patios).map(r=>r.uf).filter(Boolean))].sort();
  $('uf').innerHTML='<option value="">UF</option>'+ufs.map(u=>`<option value="${esc(u)}">${esc(u)}</option>`).join('');
  const leiloeiros=[...new Set(rows.map(rowLeiloeiro).filter(Boolean))].sort().slice(0,120);
  $('leiloeiro').innerHTML='<option value="">Leiloeiro</option>'+leiloeiros.map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('');
  const cidades=[...new Set(rows.map(cityFromRow).filter(x=>x&&x.length>2))].sort().slice(0,180);
  $('cidade').innerHTML='<option value="">Cidade</option>'+cidades.map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('');
  $('stEventos').textContent=BASE.eventos.length;
  $('stLotes').textContent=BASE.lotes.length;
  $('rpEventos').textContent=BASE.eventos.length;
  $('rpLotes').textContent=BASE.lotes.length;
  $('rpPatios').textContent=BASE.patios.length;
  $('rpAtualizacao').textContent=formatDateTime(BASE.gerado_em).split(' ')[0]||'--';
  $('mapLotes').textContent=BASE.lotes.length.toLocaleString('pt-BR')+' lotes';
  $('mapEventos').textContent=BASE.eventos.length.toLocaleString('pt-BR')+' leilões';
  document.querySelectorAll('[data-mode]').forEach(btn=>btn.addEventListener('click',()=>setMode(btn.dataset.mode)));
  ['categoria','leiloeiro','cidade','dataFiltro','uf'].forEach(id=>$(id).addEventListener('change',search));
  $('btnBuscar').addEventListener('click',searchAndScroll);
  $('btnVerTodos').addEventListener('click',()=>document.querySelector('.others').scrollIntoView({behavior:'smooth'}));
  $('btnAbrirMapa').addEventListener('click',()=>window.open('https://www.google.com/maps/d/viewer?mid=1fYo8R4P75VxKA3TqsiuLsWIqIDEO27U','_blank','noopener'));
  $('btnLimpar').addEventListener('click',clearFilters);
  $('q').addEventListener('input',()=>localStorage.setItem(SEARCH_STORE,$('q').value));
  $('q').addEventListener('keydown',e=>{if(e.key==='Enter')searchAndScroll()});
  $('btnCarregarMonitor').addEventListener('click',loadMonitor);
  updateSavedCount();
  search();
  renderReminders();
  setInterval(()=>{renderCountdowns();renderReminders()},1000);
}
function setMode(mode){
  currentMode=mode;
  document.querySelectorAll('[data-mode]').forEach(btn=>btn.classList.toggle('active',btn.dataset.mode===mode));
  $('radarScreen').classList.toggle('hidden',!['all','live','soon'].includes(mode));
  $('favoritesScreen').classList.toggle('hidden',mode!=='favorites');
  $('monitorScreen').classList.toggle('hidden',mode!=='monitor');
  $('reportsScreen').classList.toggle('hidden',mode!=='reports');
  if(['all','live','soon'].includes(mode))search();
  if(mode==='favorites')renderReminders();
}
function clearFilters(){
  $('categoria').value='todos';
  $('leiloeiro').value='';
  $('cidade').value='';
  $('dataFiltro').value='';
  $('uf').value='';
  searchAndScroll();
}
function filterByCategory(row,cat){
  if(!cat||cat==='todos')return true;
  return categoryFromRow(row)===cat;
}
function filterByDate(row,value){
  if(!value)return true;
  const days=daysFromNow(row);
  if(value==='hoje')return days===0;
  return days>=0&&days<=Number(value);
}
function search(){
  localStorage.setItem(SEARCH_STORE,$('q').value.trim());
  const terms=norm($('q').value).split(/\s+/).filter(Boolean);
  const uf=norm($('uf').value);
  const cat=$('categoria').value;
  const leiloeiro=norm($('leiloeiro').value);
  const cidade=norm($('cidade').value);
  const dataFiltro=$('dataFiltro').value;
  let rows=allRows().filter(r=>{
    if(!isUpcoming(r))return false;
    if(uf&&norm(r.uf)!==uf)return false;
    if(leiloeiro&&norm(rowLeiloeiro(r))!==leiloeiro)return false;
    if(cidade&&!norm(cityFromRow(r)).includes(cidade)&&!norm(rowLocal(r)).includes(cidade))return false;
    if(!filterByCategory(r,cat))return false;
    if(!filterByDate(r,dataFiltro))return false;
    const hay=text(r);
    if(!terms.every(t=>alternatives(t).some(a=>hay.includes(a))))return false;
    if(currentMode==='live'&&statusFor(r)!=='live')return false;
    if(currentMode==='soon'&&statusFor(r)!=='soon')return false;
    return true;
  });
  rows=rows.sort((a,b)=>Number(statusFor(b)==='live')-Number(statusFor(a)==='live')||String(auctionStart(a)||'9999').localeCompare(String(auctionStart(b)||'9999'))||Number(!!b.titulo)-Number(!!a.titulo)||String(a.uf||'').localeCompare(String(b.uf||''))).slice(0,220);
  currentRows=rows;
  renderResults(rows);
  $('stAoVivo').textContent=allRows().filter(r=>isUpcoming(r)&&statusFor(r)==='live').length;
}
function searchAndScroll(){search();setTimeout(()=>$('resultadosPanel').scrollIntoView({behavior:'smooth',block:'start'}),60)}
function card(row,idx,featured=false){
  const link=rowLink(row);
  const saved=isSaved(row);
  const start=auctionStart(row);
  const cd=countdownParts(start);
  const status=statusFor(row);
  const title=rowName(row);
  const local=rowLocal(row)||cityFromRow(row)||'Local a confirmar';
  const hour=displayHour(rowHour(row));
  const lote=row.lote?`Lote ${esc(row.lote)}`:rowType(row);
  return `<article class="auction-card ${featured?'featured':'compact'}">
    <div class="photo">
      <img src="${esc(photoFor(row,idx))}" alt="${esc(title)}" loading="lazy" onerror="this.style.display='none';this.parentElement.style.background='linear-gradient(135deg,#202326,#f7b801)'">
      <span class="status-chip ${status==='live'?'live':'soon'}">${status==='live'?'AO VIVO':'EM BREVE'}</span>
      <span class="lot-chip">${lote}</span>
    </div>
    <div class="card-body">
      <div class="card-title">${esc(title)}</div>
      <div class="card-meta">
        <span>${esc(rowLeiloeiro(row))}</span>
        <span>${esc(local)}</span>
        <span>${esc(rowDate(row))}${hour?' às '+esc(hour):''}</span>
        ${moneyText(row.lance_atual)?`<span><b>${esc(row.lance_atual)}</b></span>`:''}
      </div>
      <div class="count-label">${cd.ended?'Status':'Termina em:'}</div>
      <div class="countdown" data-countdown="${esc(start)}">
        <div><strong>${cd.d}</strong><span>dia</span></div>
        <div><strong>${cd.h}</strong><span>h</span></div>
        <div><strong>${cd.m}</strong><span>min</span></div>
        <div><strong>${cd.s}</strong><span>seg</span></div>
      </div>
      <div class="card-actions">
        ${link?`<a class="btn primary" href="${esc(link)}" target="_blank" rel="noopener">Abrir</a>`:'<span></span>'}
        <button class="${saved?'soft-btn':'soft-btn'}" type="button" data-save="${esc(key(row))}">${saved?'Salvo':'Favoritar'}</button>
      </div>
    </div>
  </article>`;
}
function renderResults(rows){
  const featured=rows.slice(0,3);
  const others=rows.slice(3,19);
  $('statusBusca').textContent=rows.length+' resultado(s).';
  $('featuredTitle').textContent=currentMode==='live'?'Leilões ao vivo':'Leilões em destaque';
  $('othersTitle').textContent=currentMode==='soon'?'Leilões em breve':'Outros leilões';
  $('featuredGrid').innerHTML=featured.length?featured.map((r,i)=>card(r,i,true)).join(''):'<div class="empty">Nenhum leilão encontrado com estes filtros.</div>';
  $('cardsGrid').innerHTML=others.length?others.map((r,i)=>card(r,i+3,false)).join(''):'<div class="empty">Ajuste a busca ou limpe os filtros para ver mais resultados.</div>';
  document.querySelectorAll('[data-save]').forEach(btn=>btn.addEventListener('click',()=>{
    const row=currentRows.find(r=>key(r)===btn.dataset.save);
    if(row){addSaved(row);search()}
  }));
  renderCountdowns();
}
function renderCountdowns(){
  document.querySelectorAll('[data-countdown]').forEach(el=>{
    const cd=countdownParts(el.dataset.countdown);
    const strong=el.querySelectorAll('strong');
    if(strong.length===4){strong[0].textContent=cd.d;strong[1].textContent=cd.h;strong[2].textContent=cd.m;strong[3].textContent=cd.s;}
  });
}
function updateSavedCount(){$('stSalvos').textContent=loadSaved().length}
function renderReminders(){
  const saved=loadSaved().sort((a,b)=>String(a.inicio||'9999').localeCompare(String(b.inicio||'9999')));
  $('statusLembretes').textContent=saved.length?saved.length+' salvo(s).':'Nenhum salvo ainda.';
  if(!saved.length){
    $('listaLembretes').innerHTML='<div class="empty">Salve um leilão no Radar para ele aparecer aqui.</div>';
    return;
  }
  $('listaLembretes').innerHTML=saved.map(x=>{
    const cd=countdownParts(x.inicio);
    return `<div class="reminder-row">
      <div>
        <div class="reminder-title">${esc(x.nome)}</div>
        <div class="reminder-meta">${esc(x.local||'Local a confirmar')} · ${esc(x.data_original||x.data||'sem data')}</div>
        <div class="reminder-count">${esc(cd.label)}</div>
        <div class="reminder-form">
          <label>Início<input type="datetime-local" value="${esc(x.inicio||'')}" data-edit="inicio" data-key="${esc(x.key)}"></label>
          <label>Lance máximo<input type="text" placeholder="R$" value="${esc(x.lanceMax||'')}" data-edit="lanceMax" data-key="${esc(x.key)}"></label>
          <label>Observação<input type="text" value="${esc(x.obs||'')}" data-edit="obs" data-key="${esc(x.key)}"></label>
        </div>
      </div>
      <div class="card-actions">
        ${x.link?`<a class="btn primary" href="${esc(x.link)}" target="_blank" rel="noopener">Abrir</a>`:''}
        <button class="danger" type="button" data-remove="${esc(x.key)}">Remover</button>
      </div>
    </div>`;
  }).join('');
  document.querySelectorAll('[data-edit]').forEach(el=>el.addEventListener('change',()=>updateReminder(el.dataset.key,el.dataset.edit,el.value)));
  document.querySelectorAll('[data-remove]').forEach(btn=>btn.addEventListener('click',()=>removeSaved(btn.dataset.remove)));
}
async function loadMonitor(){
  try{
    const res=await fetch('monitoramento.json?ts='+Date.now());
    if(!res.ok)throw new Error('Arquivo monitoramento.json ainda não existe.');
    const data=await res.json();
    renderMonitor(data);
  }catch(e){
    $('listaMonitor').innerHTML='<div class="empty">'+esc(e.message)+'<br>Quando criarmos o robô horário, os lances aparecerão aqui.</div>';
  }
}
function renderMonitor(data){
  const rows=data.itens||[];
  if(!rows.length){$('listaMonitor').innerHTML='<div class="empty">Nenhum lote monitorado.</div>';return}
  $('listaMonitor').innerHTML=rows.map(x=>`<div class="reminder-row"><div><div class="reminder-title">${esc(x.nome)}</div><div class="reminder-meta">Lance atual: <b>${esc(x.lance_atual||'-')}</b> · Atualizado: ${esc(x.atualizado_em||'-')}</div></div><div class="card-actions">${x.link?`<a class="btn primary" href="${esc(x.link)}" target="_blank" rel="noopener">Abrir</a>`:''}</div></div>`).join('');
}
setup();
</script>
</body>
</html>
'''.replace("__RADAR_DATA__", data)

    for name in ("index.html", "radar-leiloes.html"):
        (ROOT / name).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
