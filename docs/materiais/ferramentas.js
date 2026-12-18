/* Ferramentas de prova: rascunho, rabisco na figura (com ampliar) e marca-texto por palavra.
   Uso: <script src="ferramentas.js"></script> e chamar Rascunho(caixa, chave) pra cada questão.
   A caneta é uma só pra página toda (cor, espessura, borracha valem em todo lugar).
   Atalhos (no último lugar em que você desenhou):
     Ctrl+Z desfaz · Ctrl+Y ou Ctrl+Shift+Z refaz · P caneta · B borracha · 1 2 3 cores
     [ e ] tamanho do traço (ou da borracha) · Shift+Delete apaga tudo · G liga/desliga o marca-texto · Esc fecha */
(function () {
  const css = `
  .lado{grid-template-rows:auto auto!important;min-height:0!important;align-self:start}
  .lado canvas{height:clamp(360px,62vh,620px)!important;min-height:0!important;display:block}
  @media (min-width:900px){ .lado{position:sticky;top:8px} }
  /* variações abertas: o rascunho da questão para de acompanhar a rolagem (senão cobre o das variações) */
  .questao:has(> .vars:not([hidden])) > .lado{position:static}
  .fx-bar{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
  .fx-bar button,.fx-mini button{padding:5px 11px;font-size:.8rem}
  .fx-cor{width:26px!important;height:26px;padding:0!important;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1.5px #d9dde3}
  .fx-cor[aria-pressed="true"]{box-shadow:0 0 0 2.5px #111418}
  .fx-bar label{display:flex;gap:6px;align-items:center;font:600 .75rem system-ui,sans-serif;color:#5d6570}
  .fx-bar input[type=range]{width:80px;accent-color:#111418}
  .fx-dica{font:500 .72rem system-ui,sans-serif;color:#5d6570;width:100%}
  .fx-dica kbd{font:600 .7rem ui-monospace,monospace;border:1px solid #d9dde3;border-bottom-width:2px;border-radius:4px;padding:0 4px;background:#f3f5f8}
  .fx-ativo{outline:2px solid #1b4fd6;outline-offset:2px;border-radius:12px}
  /* texto: sem seleção nativa (sem menu de copiar/pesquisar/traduzir do navegador) */
  .txt,.alt span,.intro{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
  .w{border-radius:3px;transition:background .08s}
  .w.g-amarelo{background:#fff1a6} .w.g-verde{background:#c9f2d3} .w.g-rosa{background:#ffd3e2} .w.g-azul{background:#cfe0ff}
  body.fx-grifando .txt,body.fx-grifando .alt span,body.fx-grifando .intro{cursor:text;touch-action:none}
  .fx-gbar{position:fixed;left:12px;bottom:calc(76px + env(safe-area-inset-bottom,0px));z-index:25;display:flex;gap:6px;align-items:center;background:#fff;border:1px solid #d9dde3;border-radius:999px;padding:6px 8px;box-shadow:0 4px 14px rgba(0,0,0,.12);font:600 .8rem system-ui,sans-serif}
  .fx-gbar button{border-radius:999px;border:1px solid #d9dde3;background:#fff;padding:5px 10px;font:600 .8rem system-ui,sans-serif;cursor:pointer;color:#111418}
  .fx-gbar .gc{width:26px;height:26px;padding:0;border:2px solid #fff;box-shadow:0 0 0 1.5px #d9dde3}
  .fx-gbar .gc[aria-pressed="true"]{box-shadow:0 0 0 2.5px #111418}
  .fx-gbar [data-gm][aria-pressed="true"]{background:#111418;color:#fff;border-color:#111418}
  .fx-gbar .gs{display:none;gap:6px;align-items:center} body.fx-grifando .fx-gbar .gs{display:flex}
  /* figura com rabisco e ampliar */
  .fx-fig{display:grid;gap:6px;justify-items:start;margin:4px 0}
  .fx-figin{position:relative;display:inline-block;max-width:100%;line-height:0}
  .fx-figin img{display:block;max-width:100%;height:auto;margin:0!important}
  .fx-figin canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;touch-action:auto}
  .fx-fig.fx-on .fx-figin canvas{pointer-events:auto;touch-action:none;cursor:crosshair}
  .fx-fig.fx-on .fx-figin{outline:2px dashed #1b4fd6;outline-offset:2px}
  .fx-mini{display:flex;gap:6px;flex-wrap:wrap}
  .fx-mini button{border-radius:999px;border:1px solid #d9dde3;background:#fff;cursor:pointer;font:600 .8rem system-ui,sans-serif;color:#111418}
  .fx-mini button[aria-pressed="true"]{background:#111418;color:#fff;border-color:#111418}
  .fx-fig.fx-grande{position:fixed;inset:0;z-index:40;background:rgba(255,255,255,.98);margin:0;padding:12px;overflow:auto;justify-items:center;align-content:start}
  .fx-fig.fx-grande .fx-figin{width:min(96vw,1100px)}
  .fx-fig.fx-grande .fx-figin img{width:100%;max-width:none}
  `;
  const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  const CORES = ["#111418", "#1b4fd6", "#c0392b"];
  const T = { cor: CORES[0], borracha: false, esp: 2.4, besp: 24 };  // caneta global
  const ESTADO = {};
  const barras = new Set();
  let ativo = null;

  // ---------- motor de desenho (canvas + traço suave) ----------
  // norm = true: pontos guardados em fração da largura/altura (a figura pode mudar de tamanho ao ampliar).
  function Motor(cv, chave, norm) {
    const g = cv.getContext("2d");
    const est = ESTADO[chave] = ESTADO[chave] || { tr: [], refazer: [] };
    let at = null, rect = null, pendente = 0, raf = 0;
    const W = () => cv.clientWidth, H = () => cv.clientHeight;
    const px = p => norm ? [p[0] * W(), p[1] * H()] : p;
    function ajustar() {
      const dpr = window.devicePixelRatio || 1, w = Math.round(W() * dpr), h = Math.round(H() * dpr);
      if (w && h && (cv.width !== w || cv.height !== h)) { cv.width = w; cv.height = h; }
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    function traco(t, desde) {
      const p = t.p.map(px), n = p.length;
      g.globalCompositeOperation = t.b ? "destination-out" : "source-over";
      g.strokeStyle = t.c; g.lineWidth = t.w; g.lineCap = "round"; g.lineJoin = "round";
      g.beginPath();
      if (n === 1) { g.moveTo(p[0][0], p[0][1]); g.lineTo(p[0][0] + .1, p[0][1]); g.stroke(); return; }
      const meio = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
      let i = Math.max(1, desde);
      const ini = i === 1 ? p[0] : meio(p[i - 2], p[i - 1]);
      g.moveTo(ini[0], ini[1]);
      if (i === 1) { const m = meio(p[0], p[1]); g.lineTo(m[0], m[1]); i = 2; }
      for (; i < n; i++) { const m = meio(p[i - 1], p[i]); g.quadraticCurveTo(p[i - 1][0], p[i - 1][1], m[0], m[1]); }
      if (t.fim) g.lineTo(p[n - 1][0], p[n - 1][1]);
      g.stroke();
    }
    function desenhar() {
      ajustar(); g.clearRect(0, 0, W(), H());
      for (const t of est.tr) traco(t, 0);
      g.globalCompositeOperation = "source-over";
    }
    const pos = e => { const x = e.clientX - rect.left, y = e.clientY - rect.top; return norm ? [x / rect.width, y / rect.height] : [x, y]; };
    const pontos = e => (e.getCoalescedEvents && e.getCoalescedEvents().length ? e.getCoalescedEvents() : [e]);
    const pintar = () => { raf = 0; if (at) { traco(at, pendente); pendente = at.p.length; g.globalCompositeOperation = "source-over"; } };
    const api = {
      el: cv,
      desfazer() { if (est.tr.length) { est.refazer.push(est.tr.pop()); desenhar(); } },
      refazer() { if (est.refazer.length) { est.tr.push(est.refazer.pop()); desenhar(); } },
      limpar() { if (est.tr.length) { est.refazer = est.tr.slice().reverse(); est.tr.length = 0; desenhar(); } },
      desenhar,
    };
    cv.addEventListener("pointerdown", e => {
      if (e.button > 0) return;
      e.preventDefault();
      ativar(api); rect = cv.getBoundingClientRect(); ajustar();
      at = { c: T.cor, b: T.borracha, w: T.borracha ? T.besp : T.esp, p: [pos(e)] };
      est.tr.push(at); est.refazer.length = 0; try { cv.setPointerCapture(e.pointerId); } catch (er) {}
      pendente = 0; pintar();
    });
    cv.addEventListener("pointermove", e => {
      if (!at) return;
      const lim = norm ? 0.8 / Math.max(rect.width, 1) : 0.8;
      for (const c of pontos(e)) {
        const q = pos(c), u = at.p[at.p.length - 1];
        if (Math.abs(q[0] - u[0]) + Math.abs(q[1] - u[1]) >= lim) at.p.push(q);
      }
      if (!raf) raf = requestAnimationFrame(pintar);
    });
    const soltar = () => {
      if (!at) return;
      if (raf) { cancelAnimationFrame(raf); pintar(); }
      at.fim = true; if (at.p.length > 1) { traco(at, at.p.length); g.globalCompositeOperation = "source-over"; }
      at = null;
    };
    cv.addEventListener("pointerup", soltar); cv.addEventListener("pointercancel", soltar);
    new ResizeObserver(desenhar).observe(cv);
    return api;
  }
  function ativar(api) {
    if (ativo && ativo.box) ativo.box.classList.remove("fx-ativo");
    ativo = api;
    if (api.box) api.box.classList.add("fx-ativo");
  }

  // ---------- caixa de rascunho ----------
  function sync() {
    barras.forEach(box => {
      if (!box.isConnected) { barras.delete(box); return; }
      box.querySelectorAll(".fx-cor").forEach(b => b.setAttribute("aria-pressed", !T.borracha && b.dataset.c === T.cor));
      const bb = box.querySelector('[data-p="borracha"]'); if (bb) bb.setAttribute("aria-pressed", T.borracha);
      const e1 = box.querySelector('[data-r="esp"]'); if (e1) e1.value = T.esp;
      const e2 = box.querySelector('[data-r="besp"]'); if (e2) e2.value = T.besp;
    });
    document.querySelectorAll('.fx-mini [data-f="borracha"]').forEach(b => b.setAttribute("aria-pressed", T.borracha));
  }
  const ferr = {
    caneta() { T.borracha = false; sync(); },
    borracha() { T.borracha = !T.borracha; sync(); },
    cor(i) { T.cor = CORES[i]; T.borracha = false; sync(); },
    tamanho(d) { if (T.borracha) T.besp = Math.min(80, Math.max(8, T.besp + d * 6)); else T.esp = Math.min(12, Math.max(1, T.esp + d)); sync(); },
  };
  window.Rascunho = function (box, chave) {
    if (!box) return;
    box.innerHTML = `<div class="fx-bar">
        <span style="font:600 .85rem system-ui,sans-serif;color:#5d6570">Rascunho</span>
        ${CORES.map((c, i) => `<button class="fx-cor" data-c="${c}" style="background:${c}" aria-label="Cor ${i + 1}" title="Tecla ${i + 1}"></button>`).join("")}
        <button data-p="borracha" title="Tecla B">Borracha</button>
        <label title="Teclas [ e ]">Traço <input type="range" data-r="esp" min="1" max="12" step=".5"></label>
        <label title="Teclas [ e ] com a borracha ligada">Borracha <input type="range" data-r="besp" min="8" max="80" step="2"></label>
        <button data-p="desfazer" title="Ctrl+Z">Desfazer</button>
        <button data-p="refazer" title="Ctrl+Y">Refazer</button>
        <button data-p="limpar" title="Shift+Delete">Apagar tudo</button>
        <span class="fx-dica"><kbd>Ctrl+Z</kbd> desfaz · <kbd>Ctrl+Y</kbd> refaz · <kbd>P</kbd> caneta · <kbd>B</kbd> borracha · <kbd>1</kbd><kbd>2</kbd><kbd>3</kbd> cores · <kbd>[</kbd><kbd>]</kbd> tamanho · <kbd>G</kbd> marca-texto</span>
      </div><canvas aria-label="Área de rascunho"></canvas>`;
    const api = Motor(box.querySelector("canvas"), "r:" + chave, false);
    api.box = box;
    barras.add(box);
    box.querySelectorAll(".fx-cor").forEach((b, i) => b.onclick = () => ferr.cor(i));
    box.querySelector('[data-p="borracha"]').onclick = () => ferr.borracha();
    ["desfazer", "refazer", "limpar"].forEach(p => box.querySelector(`[data-p="${p}"]`).onclick = () => { ativar(api); api[p](); });
    box.querySelectorAll("[data-r]").forEach(r => r.oninput = () => { T[r.dataset.r] = +r.value; T.borracha = r.dataset.r === "besp"; sync(); });
    box.addEventListener("pointerdown", () => ativar(api));
    sync();
    if (!ativo) ativar(api);
    return api;
  };

  // ---------- figura: rabiscar em cima e ampliar ----------
  let nFig = 0;
  function prepararFigura(img) {
    if (img.closest(".fx-fig") || img.closest(".fx-bar") || img.dataset.fxf) return;
    if (!img.complete) { img.addEventListener("load", () => prepararFigura(img), { once: true }); return; }
    img.dataset.fxf = 1;
    if (img.naturalWidth < 220) return;  // fórmula ou ícone pequeno no meio do texto: sem botões
    const q = img.closest("[id]");
    const chave = "f:" + (q ? q.id : "") + ":" + (img.getAttribute("src") || "").slice(-60) + ":" + (nFig++);
    const fig = document.createElement("div"); fig.className = "fx-fig";
    const inn = document.createElement("span"); inn.className = "fx-figin";
    img.replaceWith(fig); inn.appendChild(img);
    const cv = document.createElement("canvas"); inn.appendChild(cv);
    const bar = document.createElement("div"); bar.className = "fx-mini";
    bar.innerHTML = `<button data-f="rabiscar" aria-pressed="false">✏️ Rabiscar na figura</button><button data-f="ampliar" aria-pressed="false">⤢ Ampliar</button>
      <button data-f="borracha" aria-pressed="false" hidden>Borracha</button><button data-f="desfazer" hidden>Desfazer</button><button data-f="limpar" hidden>Apagar</button>`;
    fig.append(inn, bar);
    const api = Motor(cv, chave, true);
    api.box = inn;
    const extras = () => bar.querySelectorAll('[data-f="borracha"],[data-f="desfazer"],[data-f="limpar"]').forEach(b => b.hidden = !fig.classList.contains("fx-on"));
    const rab = on => { fig.classList.toggle("fx-on", on); bar.querySelector('[data-f="rabiscar"]').setAttribute("aria-pressed", on); extras(); if (on) ativar(api); };
    const amp = on => {
      fig.classList.toggle("fx-grande", on); bar.querySelector('[data-f="ampliar"]').setAttribute("aria-pressed", on);
      bar.querySelector('[data-f="ampliar"]').textContent = on ? "✕ Fechar" : "⤢ Ampliar";
      document.body.style.overflow = on ? "hidden" : "";
      if (on) rab(true); else window.__fxAberta = null;
      if (on) window.__fxAberta = () => amp(false);
      requestAnimationFrame(api.desenhar);
    };
    bar.onclick = e => {
      const f = e.target.dataset.f; if (!f) return;
      if (f === "rabiscar") rab(!fig.classList.contains("fx-on"));
      else if (f === "ampliar") amp(!fig.classList.contains("fx-grande"));
      else if (f === "borracha") ferr.borracha();
      else { ativar(api); api[f](); }
    };
    img.addEventListener("load", () => api.desenhar());
    sync();
  }

  // ---------- marca-texto por palavra (sem seleção do navegador) ----------
  const GRIFOS = { amarelo: "#fff1a6", verde: "#c9f2d3", rosa: "#ffd3e2", azul: "#cfe0ff" };
  let gCor = "amarelo", gApagar = false, gOn = false, pintando = false, ultima = null;
  const ALVO = ".txt, .alt span, .intro";
  function palavras(el) {
    if (el.dataset.fxw) return;
    el.dataset.fxw = 1;
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const nos = []; let n; while ((n = w.nextNode())) if (n.textContent.trim() && !n.parentElement.closest(".w")) nos.push(n);
    nos.forEach(n => {
      const frag = document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach(t => {
        if (!t) return;
        if (/^\s+$/.test(t)) frag.appendChild(document.createTextNode(t));
        else { const s = document.createElement("span"); s.className = "w"; s.textContent = t; frag.appendChild(s); }
      });
      n.replaceWith(frag);
    });
  }
  function pinta(w) {
    if (!w) return;
    Object.keys(GRIFOS).forEach(c => w.classList.remove("g-" + c));
    if (!gApagar) w.classList.add("g-" + gCor);
  }
  const gbar = document.createElement("div"); gbar.className = "fx-gbar";
  gbar.innerHTML = `<button data-gm aria-pressed="false" title="Tecla G">🖍️ Marca-texto</button>
    <span class="gs">${Object.entries(GRIFOS).map(([k, h]) => `<button class="gc" data-gc="${k}" style="background:${h}" aria-label="Grifar de ${k}"></button>`).join("")}
    <button data-gx aria-pressed="false">Apagar grifo</button></span>`;
  function gsync() {
    gbar.querySelector("[data-gm]").setAttribute("aria-pressed", gOn);
    gbar.querySelectorAll("[data-gc]").forEach(b => b.setAttribute("aria-pressed", !gApagar && b.dataset.gc === gCor));
    gbar.querySelector("[data-gx]").setAttribute("aria-pressed", gApagar);
    document.body.classList.toggle("fx-grifando", gOn);
  }
  gbar.onclick = e => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.hasAttribute("data-gm")) gOn = !gOn;
    else if (b.dataset.gc) { gCor = b.dataset.gc; gApagar = false; gOn = true; }
    else if (b.hasAttribute("data-gx")) { gApagar = !gApagar; gOn = true; }
    gsync();
  };
  document.addEventListener("pointerdown", e => {
    if (!gOn || !e.target.closest) return;
    const w = e.target.closest(".w"); if (!w || !w.closest(ALVO)) return;
    e.preventDefault(); pintando = true; ultima = w; pinta(w);
  });
  // arrastou rápido e pulou palavras: pinta todas entre a última e a atual (mesmo bloco de texto)
  function faixa(w) {
    const bloco = w.closest(ALVO);
    if (!ultima || ultima.closest(ALVO) !== bloco) { pinta(w); ultima = w; return; }
    const ws = [...bloco.querySelectorAll(".w")], a = ws.indexOf(ultima), b = ws.indexOf(w);
    ws.slice(Math.min(a, b), Math.max(a, b) + 1).forEach(pinta);
    ultima = w;
  }
  document.addEventListener("pointermove", e => {
    if (!pintando) return;
    const el = document.elementFromPoint(e.clientX, e.clientY);
    const w = el && el.closest && el.closest(".w");
    if (w && w.closest(ALVO) && w !== ultima) faixa(w);
  });
  document.addEventListener("pointerup", () => { pintando = false; ultima = null; });
  document.addEventListener("pointercancel", () => pintando = false);
  // clique numa alternativa não deve marcar a bolinha quando está grifando
  document.addEventListener("click", e => { if (gOn && e.target.closest && e.target.closest(".w")) { e.stopPropagation(); e.preventDefault(); } }, true);
  document.addEventListener("selectstart", e => { if (e.target.closest && (e.target.closest(ALVO) || (e.target.parentElement && e.target.parentElement.closest(ALVO)))) e.preventDefault(); });

  // ---------- eliminar alternativa (risca, não marca resposta) ----------
  const css2 = `
  .alt{align-items:center}
  .fx-elim{flex:none;margin-left:auto;width:30px;height:30px;padding:0;border-radius:50%;border:1.5px solid #d9dde3;background:#fff;color:#5d6570;font:700 .85rem system-ui,sans-serif;cursor:pointer;line-height:1}
  .fx-elim:hover{border-color:#111418;color:#111418}
  .alt.fx-riscada > span{text-decoration:line-through;text-decoration-thickness:2px;opacity:.38}
  .alt.fx-riscada .bola{opacity:.38}
  .alt.fx-riscada .fx-elim{background:#111418;color:#fff;border-color:#111418}`;
  const st2 = document.createElement("style"); st2.textContent = css2; document.head.appendChild(st2);
  function prepararAlt(alt) {
    if (alt.querySelector(".fx-elim")) return;
    const b = document.createElement("button");
    b.className = "fx-elim"; b.type = "button"; b.textContent = "✕";
    b.title = "Eliminar esta alternativa (só risca, não marca)";
    b.setAttribute("aria-label", "Eliminar alternativa");
    b.addEventListener("click", e => {
      e.stopPropagation(); e.preventDefault();
      const on = alt.classList.toggle("fx-riscada");
      b.setAttribute("aria-pressed", on);
      b.title = on ? "Trazer de volta" : "Eliminar esta alternativa (só risca, não marca)";
    });
    alt.appendChild(b);
  }

  // ---------- observar o que a página desenha ----------
  function varrer(raiz) {
    (raiz.querySelectorAll ? raiz : document).querySelectorAll(".alt").forEach(prepararAlt);
    if (raiz.classList && raiz.classList.contains("alt")) prepararAlt(raiz);
    (raiz.querySelectorAll ? raiz : document).querySelectorAll(ALVO).forEach(palavras);
    (raiz.querySelectorAll ? raiz : document).querySelectorAll(".qcol > img, .txt img").forEach(prepararFigura);
  }
  function iniciar() {
    document.body.appendChild(gbar); gsync();
    varrer(document);
    new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(n => { if (n.nodeType === 1) varrer(n); }))).observe(document.body, { childList: true, subtree: true });
  }
  if (document.body) iniciar(); else document.addEventListener("DOMContentLoaded", iniciar);

  // ---------- atalhos ----------
  document.addEventListener("keydown", e => {
    if (e.key === "Escape") { if (window.__fxAberta) window.__fxAberta(); else if (gOn) { gOn = false; gsync(); } return; }
    if (e.target.closest && e.target.closest("input,select,textarea,[contenteditable]")) return;
    const k = e.key.toLowerCase(), mod = e.ctrlKey || e.metaKey;
    if (mod && k === "z" && !e.shiftKey) { if (ativo) ativo.desfazer(); e.preventDefault(); }
    else if (mod && (k === "y" || (k === "z" && e.shiftKey))) { if (ativo) ativo.refazer(); e.preventDefault(); }
    else if (mod || e.altKey) return;
    else if (k === "delete" && e.shiftKey) { if (ativo) ativo.limpar(); e.preventDefault(); }
    else if (k === "b" || k === "e") ferr.borracha();
    else if (k === "p") ferr.caneta();
    else if (k === "1" || k === "2" || k === "3") ferr.cor(+k - 1);
    else if (k === "[") ferr.tamanho(-1);
    else if (k === "]") ferr.tamanho(1);
    else if (k === "g") { gOn = !gOn; gsync(); }
  });
})();
