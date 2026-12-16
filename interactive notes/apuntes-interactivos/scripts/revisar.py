#!/usr/bin/env python3
"""Opens the notes in Chromium (Playwright), goes through every view, moves every lab control,
takes screenshots and detects JavaScript errors, formulas KaTeX could not render and unrendered '$'.

Usage:
    python3 revisar.py apuntes.html <screenshots_folder> [--libs <node_modules>]

--libs: if the environment cannot reach the CDNs, serve KaTeX, highlight.js and three.js from a
local node_modules. Prepare it with:
    npm install --prefix /tmp/kx katex@0.16.11 @highlightjs/cdn-assets@11.9.0 three@0.128.0
and pass --libs /tmp/kx/node_modules
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
if len(args) < 2:
    sys.exit(__doc__)
html = Path(args[0]).resolve()
out = Path(args[1]); out.mkdir(parents=True, exist_ok=True)
libs = Path(args[args.index("--libs") + 1]) if "--libs" in args else None

problemas = []


def router(route):
    url = route.request.url
    if libs:
        f = None
        if "cdn.jsdelivr.net/npm/katex@" in url:
            f = libs / "katex" / "dist" / url.split("/dist/", 1)[1]
        elif "cdnjs.cloudflare.com/ajax/libs/highlight.js/" in url:
            rest = url.split("/11.9.0/", 1)[1]
            f = libs / "@highlightjs" / "cdn-assets" / rest
        elif "cdnjs.cloudflare.com/ajax/libs/three.js/" in url:
            f = libs / "three" / "build" / "three.min.js"
        if f is not None and f.exists():
            ct = "text/css" if f.suffix == ".css" else "application/javascript" if f.suffix == ".js" else "font/woff2" if f.suffix == ".woff2" else "application/octet-stream"
            return route.fulfill(path=str(f), content_type=ct)
    return route.continue_()


CHECK_JS = """() => {
  const m = document.querySelector('#main');
  const err = [...m.querySelectorAll('.katex-error')].map(e => e.getAttribute('title') || e.textContent).slice(0, 5);
  const walker = document.createTreeWalker(m, NodeFilter.SHOW_TEXT);
  const crudo = [];
  while (walker.nextNode()) {
    const n = walker.currentNode, p = n.parentElement;
    if (p.closest('pre,code,.code,textarea,.katex,script,style')) continue;
    if (/\\$[^$\\s][^$]*\\$/.test(n.textContent) || /\\\\(frac|sum|int|mathbb|alpha|theta|left)/.test(n.textContent)) crudo.push(n.textContent.trim().slice(0, 80));
  }
  return {katexErr: err, crudo: crudo.slice(0, 5), katex: !!window.katex, n: m.querySelectorAll('.katex').length};
}"""


def visita(page, ruta, nombre, acciones=None, completa=True):
    page.evaluate(f"window.__go('{ruta}')")
    page.wait_for_timeout(250)
    if acciones:
        try:
            page.set_default_timeout(3000)
            acciones(page)
        except Exception as e:
            print(f"(warning) {ruta}: could not interact ({str(e).splitlines()[0][:80]}); is the view empty?")
        finally:
            page.set_default_timeout(30000)
        page.wait_for_timeout(250)
    r = page.evaluate(CHECK_JS)
    if r["katexErr"]:
        problemas.append(f"{ruta}: KaTeX could not render: {r['katexErr']}")
    if r["crudo"]:
        problemas.append(f"{ruta}: text with unrendered LaTeX: {r['crudo']}")
    page.screenshot(path=str(out / f"{nombre}.png"), full_page=completa)
    return r


with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1360, "height": 900}, device_scale_factor=1)
    page = ctx.new_page()
    page.on("pageerror", lambda e: problemas.append(f"JS: {e}"))
    page.on("console", lambda m: problemas.append(f"console: {m.text}") if m.type == "error" and "net::" not in m.text else None)
    page.route("**/*", router)
    page.goto(html.as_uri())
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(600)
    r = visita(page, "#/inicio", "01_inicio")
    if not r["katex"]:
        problemas.append("KaTeX did not load (CDN blocked? use --libs)")
    temas = page.evaluate("JSON.parse(document.getElementById('datos').textContent).temas.map(t=>t.id)")
    for i, t in enumerate(temas, 1):
        def abrir(pg):
            pg.evaluate("""() => {
              [...document.querySelectorAll('#main .sech')].slice(0, 8).forEach(b => b.click());
              [...document.querySelectorAll('#main [data-act=todos]')].slice(0, 3).forEach(b => b.click());
              [...document.querySelectorAll('#main [data-act=hip]')].slice(0, 3).forEach(b => b.click());
              const t = document.querySelector('#main [data-act=tr][data-d="1"]'); if (t) t.click();
            }""")
        visita(page, f"#/tema/{t}", f"1{i:02d}_tema_{t}_teoria", abrir)
        for tab in ("resueltos", "problemas", "preguntas"):
            visita(page, f"#/tema/{t}/{tab}", f"1{i:02d}_tema_{t}_{tab}", abrir if tab != "preguntas" else None)
    # labs: move every control and take screenshots
    def mover(pg):
        pg.evaluate("""() => {
          document.querySelectorAll('#main input[type=range]').forEach(r => { r.value = r.max; r.dispatchEvent(new Event('input')); });
          document.querySelectorAll('#main input[type=range]').forEach(r => { r.value = (+r.min + +r.max) / 2; r.dispatchEvent(new Event('input')); });
          document.querySelectorAll('#main .presets button').forEach(b => b.click());
          document.querySelectorAll('#main .lab canvas').forEach(c => { const r = c.getBoundingClientRect(); const o = {clientX: r.left + r.width * 0.3, clientY: r.top + r.height * 0.4, pointerId: 1, bubbles: true}; c.dispatchEvent(new PointerEvent('pointerdown', o)); c.dispatchEvent(new PointerEvent('pointerup', o)); });
        }""")
    visita(page, "#/laboratorios", "15_laboratorios")
    for i, t in enumerate(temas, 1):
        visita(page, f"#/tema/{t}/labs", f"1{i:02d}_tema_{t}_labs", mover)
    # algorithm traces
    if page.query_selector("[data-act=tr]") is None:
        pass
    visita(page, "#/formulario", "20_formulario")
    visita(page, "#/plan", "21_plan")

    def test_flow(pg):
        pg.click("[data-act=tstart]")
        pg.wait_for_timeout(150)
        pg.click(".opt >> nth=0")
    visita(page, "#/test", "22_test", test_flow, completa=False)

    def fc_flow(pg):
        pg.click("[data-act=fstart][data-v=todas]")
        pg.wait_for_timeout(150)
        pg.click(".fc")
        pg.wait_for_timeout(500)
    visita(page, "#/flashcards", "23_flashcards", fc_flow, completa=False)

    def vf_flow(pg):
        pg.click("[data-act=vstart]")
        pg.wait_for_timeout(150)
        pg.click("[data-act=vresp] >> nth=0")
    visita(page, "#/vf", "24_vf", vf_flow, completa=False)

    def sim_flow(pg):
        pg.click("[data-act=smstart]")
    visita(page, "#/simulacro", "25_simulacro", sim_flow, completa=False)
    visita(page, "#/fallos", "26_fallos")
    visita(page, "#/buscar/de", "27_buscar", completa=False)
    page.click("#t-os")
    visita(page, f"#/tema/{temas[0]}", "28_oscuro", completa=False)
    page.click("#t-os")
    page.click("#t-ae")
    visita(page, f"#/tema/{temas[0]}", "29_autoexamen", completa=False)
    page.click("#t-ae")
    visita(page, "#/imprimir", "30_imprimir", completa=False)
    # mobile
    m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    mp = m.new_page()
    mp.route("**/*", router)
    mp.on("pageerror", lambda e: problemas.append(f"JS (mobile): {e}"))
    mp.goto(html.as_uri() + f"#/tema/{temas[0]}")
    mp.wait_for_timeout(900)
    mp.screenshot(path=str(out / "31_movil.png"))
    b.close()

vistos = []
for x in problemas:
    if x not in vistos:
        vistos.append(x)
print("\n".join(vistos) if vistos else "No problems found.")
print(f"Screenshots in {out}")
sys.exit(1 if vistos else 0)
