#!/usr/bin/env python3
"""Builds the interactive notes from the JSON content.

Usage:
    python3 build.py <notes_folder> [output.html]
    python3 build.py --ui-keys <file.json>     writes every interface string (English) to translate

<notes_folder> contains:
    curso.json          course data (and, optionally, the global study guide)
    temas/*.json        one file per topic (sorted by "orden", then by file name)
    ui.json             optional: interface translation {"English text": "translation"}

Interface language: "idioma" in curso.json ("en" by default). Spanish ("es") ships with the skill
(assets/ui/es.json). For any other language, run --ui-keys, translate the values and save the result
as <notes_folder>/ui.json.

Writes output.html (by default <folder>/apuntes.html) and <folder>/datos_combinados.json,
and prints a report of errors (blocking) and warnings (quality).
"""
import json
import re
import sys
from pathlib import Path

PLANTILLA = Path(__file__).resolve().parent.parent / "assets" / "plantilla.html"
UI_DIR = Path(__file__).resolve().parent.parent / "assets" / "ui"

MARCABLES = {"definicion", "teorema", "proposicion", "lema", "corolario", "ley", "principio", "modelo", "algoritmo"}
TIPOS = MARCABLES | {"ejemplo", "observacion", "nota", "error_comun", "figura", "widget", "lab", "texto"}
GUIA = ("test", "vf", "flashcards", "formulario")

# Quality minimums per topic (warnings, not errors). Override them with "minimos" in curso.json.
MINIMOS = {
    "bloques_marcables": 4,
    "ejercicios_resueltos": 2,
    "problemas": 5,
    "preguntas": 4,
    "test": 10,
    "vf": 6,
    "flashcards": 12,
    "formulario": 1,
}

errores, avisos = [], []


def err(msg):
    errores.append(msg)


def warn(msg):
    avisos.append(msg)


def cargar(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"ERROR: {p} is not valid JSON: {e}")


MATH_RE = re.compile(r"\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$(?!\s)(?:\\\$|[^$\n])+?\$")


def revisar_dolares(texto, donde):
    if not isinstance(texto, str):
        return
    resto = MATH_RE.sub("", texto)
    resto = re.sub(r"```[\s\S]*?```|`[^`]*`", "", resto)
    if re.search(r"(?<!\\)\$", resto):
        err(f"{donde}: unclosed or unmatched '$'")


def recorrer_textos(obj, donde):
    if isinstance(obj, str):
        revisar_dolares(obj, donde)
    elif isinstance(obj, list):
        for i, x in enumerate(obj):
            recorrer_textos(x, f"{donde}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("svg", "html", "js", "codigo", "pseudocodigo", "traza", "defs", "params", "paneles", "curvas", "parametricas", "campo", "nivel", "puntos", "areas", "riemann", "segmentos", "tangentes", "marcas", "textos", "circulos", "poligonos", "muelles", "lecturas_expr", "cond", "valores", "vista"):
                continue
            recorrer_textos(v, f"{donde}.{k}")


def traducir(html, ui, idioma):
    """Applies the interface translation (English fragment -> target language), longest first."""
    for k in sorted(ui, key=len, reverse=True):
        if ui[k] and ui[k] != k:
            html = html.replace(k, ui[k])
    return html.replace('<html lang="en">', f'<html lang="{idioma}">', 1)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--ui-keys":
        if len(sys.argv) < 3:
            sys.exit("Usage: build.py --ui-keys <file.json>")
        claves = json.loads((UI_DIR / "es.json").read_text(encoding="utf-8"))
        Path(sys.argv[2]).write_text(json.dumps({k: k for k in claves}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"OK: {len(claves)} strings in {sys.argv[2]}. Translate the VALUES only (keep keys, HTML and ${{...}} exactly) and save it as <notes_folder>/ui.json.")
        return
    base = Path(sys.argv[1])
    salida = Path(sys.argv[2]) if len(sys.argv) > 2 else base / "apuntes.html"
    if not (base / "curso.json").exists():
        sys.exit(f"ERROR: missing {base/'curso.json'}")
    curso = cargar(base / "curso.json")
    minimos = {**MINIMOS, **curso.pop("minimos", {})}
    idioma = str(curso.get("idioma") or "en").lower()
    ui = {}
    base_lang = idioma.split("-")[0]
    if base_lang != "en":
        if (UI_DIR / f"{base_lang}.json").exists():
            ui.update(cargar(UI_DIR / f"{base_lang}.json"))
        if (base / "ui.json").exists():
            ui.update(cargar(base / "ui.json"))
        if not ui:
            warn(f"interface language '{idioma}' has no translation: run 'build.py --ui-keys ui.json', translate the values and save it as {base / 'ui.json'} (the interface stays in English until then)")

    temas = list(curso.get("temas", []))
    archivos = sorted((base / "temas").glob("*.json")) if (base / "temas").exists() else []
    for a in archivos:
        t = cargar(a)
        t.setdefault("_archivo", a.name)
        temas.append(t)
    temas.sort(key=lambda t: (t.get("orden", 10**6), t.get("_archivo", "")))
    if not temas:
        err("there are no topics (add temas/*.json)")
    if not (base / "visualizaciones.md").exists():
        warn("missing visualizaciones.md: first make the inventory of everything that can be visualised")

    for k in GUIA:
        curso.setdefault(k, [])
    curso.setdefault("plan", [])
    curso.setdefault("examen", {})
    if not curso.get("asignatura"):
        err("curso.json: missing 'asignatura'")

    ids = {}

    def reg(i, donde):
        if i in ids:
            err(f"duplicate id '{i}' in {donde} (already used in {ids[i]})")
        ids[i] = donde

    for n, t in enumerate(temas, 1):
        t.setdefault("id", f"t{n}")
        tid = t["id"]
        if not re.fullmatch(r"[\w\-]+", tid):
            err(f"topic {n}: id '{tid}' may only contain letters, digits, '-' and '_'")
        donde_t = t.get("_archivo", f"topic {n}")
        reg(tid, donde_t)
        if not t.get("titulo"):
            err(f"{donde_t}: missing 'titulo'")
        for k in ("bloques", "ejercicios_resueltos", "problemas", "preguntas", "objetivos"):
            t.setdefault(k, [])
        for i, b in enumerate(t["bloques"], 1):
            b.setdefault("id", f"{tid}-b{i}")
            reg(b["id"], f"{donde_t} block {i}")
            tp = b.get("tipo", "texto")
            if tp not in TIPOS:
                err(f"{donde_t} block {b['id']}: invalid tipo '{tp}' ({', '.join(sorted(TIPOS))})")
            if tp in MARCABLES and not (b.get("enunciado") or b.get("contenido")):
                err(f"{donde_t} block {b['id']}: a {tp} needs 'enunciado'")
            if tp in MARCABLES and not b.get("titulo"):
                warn(f"{donde_t} block {b['id']}: no 'titulo' (looks bad in the map and in search)")
            if tp in MARCABLES and not b.get("fuente"):
                warn(f"{donde_t} block {b['id']}: no 'fuente' (file and page)")
            if tp in ("teorema", "proposicion", "lema") and not b.get("hipotesis"):
                warn(f"{donde_t} block {b['id']}: {tp} without separate 'hipotesis'")
            if tp in ("ley", "modelo") and not b.get("hipotesis"):
                warn(f"{donde_t} block {b['id']}: {tp} without 'hipotesis' (assumptions and when it stops holding)")
            if tp == "algoritmo" and not b.get("complejidad"):
                warn(f"{donde_t} block {b['id']}: algorithm without 'complejidad'")
            tr = b.get("traza")
            if tr:
                if not isinstance(tr.get("pasos"), list) or not tr["pasos"]:
                    err(f"{donde_t} block {b['id']}: 'traza.pasos' must be a non-empty list")
                elif b.get("codigo"):
                    nl = len(b["codigo"].rstrip("\n").split("\n"))
                    for j, p in enumerate(tr["pasos"], 1):
                        if p.get("linea") and not (1 <= p["linea"] <= nl):
                            err(f"{donde_t} block {b['id']}: trace step {j} points to line {p['linea']} but the code has {nl}")
            if tp == "widget" and b.get("js"):
                if not b.get("objetivo"):
                    warn(f"{donde_t} widget {b['id']}: no 'objetivo' (what you understand by playing with it)")
            if tp == "lab":
                lid = f"{donde_t} lab {b['id']}"
                if not b.get("titulo"): err(f"{lid}: missing 'titulo'")
                if not b.get("objetivo"): err(f"{lid}: missing 'objetivo' (which idea you understand by playing with it)")
                pars = b.get("params", [])
                nombres = set()
                for q in pars:
                    if q.get("tipo") == "opciones":
                        ops = q.get("opciones") or []
                        if not q.get("n") or not ops or not all("valor" in o and "etiqueta" in o for o in ops):
                            err(f"{lid}: a parameter of tipo 'opciones' needs 'n' and 'opciones' with 'etiqueta' and 'valor'")
                            continue
                        if "val" in q and q["val"] not in [o["valor"] for o in ops]:
                            err(f"{lid}: 'val' of '{q['n']}' is not one of its options")
                        nombres.add(q["n"])
                        continue
                    if not all(k in q for k in ("n", "min", "max")):
                        err(f"{lid}: every parameter needs 'n', 'min' and 'max'")
                        continue
                    if not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", q["n"]):
                        err(f"{lid}: invalid parameter name '{q['n']}'")
                    if q["n"] in ("x", "y", "t", "d", "d2", "e", "pi", "E", "PI"):
                        err(f"{lid}: parameter '{q['n']}' clashes with a reserved name")
                    if "val" in q and not (q["min"] <= q["val"] <= q["max"]):
                        err(f"{lid}: 'val' of '{q['n']}' outside [min, max]")
                    nombres.add(q["n"])
                for k in (b.get("defs") or {}):
                    if k in nombres: err(f"{lid}: '{k}' is both a parameter and a function")
                for pr in b.get("presets", []):
                    for k in (pr.get("valores") or {}):
                        if k not in nombres: err(f"{lid}: preset '{pr.get('nombre')}' uses '{k}', which is not a parameter")
                pans = b.get("paneles") or [b]
                if not any(any(pn.get(k) for k in ("curvas", "parametricas", "campo", "nivel", "puntos", "areas", "riemann", "segmentos", "tangentes", "circulos", "poligonos", "muelles")) for pn in pans):
                    err(f"{lid}: draws nothing (add curvas, campo, nivel, puntos…)")
                for pn in pans:
                    if pn.get("arrastrar") and pn["arrastrar"] not in nombres:
                        err(f"{lid}: 'arrastrar' points to '{pn['arrastrar']}', which is not a parameter")
                if not b.get("retos"): warn(f"{lid}: no 'retos' (they confirm it has been understood)")
                if not b.get("prediccion"): warn(f"{lid}: no 'prediccion' (ask for a guess before playing)")
                if not b.get("explicacion"): warn(f"{lid}: no 'explicacion' (what is going on and why)")
                for r in b.get("retos", []):
                    if not r.get("texto") or not r.get("cond"): err(f"{lid}: every challenge needs 'texto' and 'cond'")
                txt = json.dumps(b, ensure_ascii=False)
                if re.search(r'(?<![\w)\]])-\s*[A-Za-z0-9_.(]+\s*\^', txt):
                    warn(f"{lid}: possible '-x^2': in JS '-x**2' is an error; write -(x^2)")
        for i, e in enumerate(t["ejercicios_resueltos"], 1):
            e.setdefault("id", f"{tid}-e{i}")
            reg(e["id"], f"{donde_t} worked example {i}")
            if not e.get("enunciado") or not e.get("pasos"):
                err(f"{donde_t} worked example {e['id']}: needs 'enunciado' and 'pasos'")
        for i, p in enumerate(t["problemas"], 1):
            p.setdefault("id", f"{tid}-p{i}")
            reg(p["id"], f"{donde_t} problem {i}")
            if not p.get("enunciado"):
                err(f"{donde_t} problem {p['id']}: missing 'enunciado'")
            if not (p.get("solucion") or p.get("respuesta")):
                err(f"{donde_t} problem {p['id']}: missing 'solucion'")
            if p.get("dificultad") not in (1, 2, 3):
                warn(f"{donde_t} problem {p['id']}: 'dificultad' must be 1, 2 or 3")
        for i, q in enumerate(t["preguntas"], 1):
            q.setdefault("id", f"{tid}-a{i}")
            reg(q["id"], f"{donde_t} question {i}")
            if not q.get("pregunta") or not q.get("respuesta"):
                err(f"{donde_t} question {q['id']}: needs 'pregunta' and 'respuesta'")
        # study guide defined inside the topic
        for k in GUIA:
            for x in t.pop(k, []) or []:
                x.setdefault("tema", tid)
                curso[k].append(x)

    tema_ids = {t["id"] for t in temas}
    bloque_ids = {b["id"] for t in temas for b in t["bloques"]}

    pref = {"test": "q", "vf": "v", "flashcards": "f", "formulario": "fo"}
    for k in GUIA:
        cont = {}
        for x in curso[k]:
            tm = x.get("tema")
            if tm not in tema_ids:
                err(f"{k}: item with non-existent topic '{tm}'")
                continue
            cont[tm] = cont.get(tm, 0) + 1
            x.setdefault("id", f"{tm}-{pref[k]}{cont[tm]}")
            reg(x["id"], f"{k} ({tm})")
            if x.get("ref") and x["ref"] not in bloque_ids:
                err(f"{k} {x['id']}: 'ref' points to '{x['ref']}', which does not exist")
    for q in curso["test"]:
        ops = q.get("opciones") or []
        if len(ops) < 3:
            err(f"test {q.get('id')}: needs at least 3 options")
        if not isinstance(q.get("correcta"), int) or not (0 <= q["correcta"] < len(ops)):
            err(f"test {q.get('id')}: 'correcta' must be the (0-based) index of an option")
        if not q.get("explicacion"):
            warn(f"test {q.get('id')}: no 'explicacion'")
        if len(set(map(str, ops))) != len(ops):
            err(f"test {q.get('id')}: repeated options")
    for q in curso["vf"]:
        if not isinstance(q.get("valor"), bool):
            err(f"vf {q.get('id')}: 'valor' must be true or false")
        if not q.get("justificacion"):
            warn(f"vf {q.get('id')}: no 'justificacion'")
    for f in curso["flashcards"]:
        if not f.get("frente") or not f.get("dorso"):
            err(f"flashcard {f.get('id')}: needs 'frente' and 'dorso'")
    for f in curso["formulario"]:
        if not f.get("nombre") or not f.get("formula"):
            err(f"formulario {f.get('id')}: needs 'nombre' and 'formula'")
    for p in curso["plan"]:
        for tm in p.get("temas", []):
            if tm not in tema_ids:
                err(f"plan '{p.get('titulo')}': non-existent topic '{tm}'")

    for t in temas:
        for b in t["bloques"]:
            for u in b.get("usa", []):
                if u not in bloque_ids:
                    err(f"block {b['id']}: 'usa' points to '{u}', which does not exist")

    # internal [[links]]
    todo_txt = json.dumps({"temas": temas, **{k: curso[k] for k in GUIA}}, ensure_ascii=False)
    for m in re.finditer(r"\[\[([\w\-.:]+)(?:\|[^\]]+)?\]\]", todo_txt):
        if m.group(1) not in bloque_ids:
            err(f"link [[{m.group(1)}]] to a block that does not exist")

    # quality minimums
    for t in temas:
        tid = t["id"]
        c = {
            "bloques_marcables": sum(1 for b in t["bloques"] if b.get("tipo") in MARCABLES),
            "ejercicios_resueltos": len(t["ejercicios_resueltos"]),
            "problemas": len(t["problemas"]),
            "preguntas": len(t["preguntas"]),
            **{k: sum(1 for x in curso[k] if x.get("tema") == tid) for k in GUIA},
        }
        nl = sum(1 for b in t["bloques"] if b.get("tipo") in ("lab", "widget"))
        if nl < minimos.get("laboratorios", 1):
            warn(f"topic '{t.get('titulo', tid)}' has {nl} labs: check visualizaciones.md (almost every topic has something that is easier to grasp by playing with it; if the course has nothing to play with, set \"laboratorios\": 0 in minimos)")
        falta = [f"{k} {c[k]}/{minimos[k]}" for k in minimos if k != "laboratorios" and c.get(k, 0) < minimos[k]]
        if falta:
            warn(f"topic '{t.get('titulo', tid)}' below the minimum: " + ", ".join(falta))

    recorrer_textos({"temas": temas, **{k: curso[k] for k in GUIA}, "examen": curso["examen"]}, "data")

    for t in temas:
        t.pop("_archivo", None)
    curso["temas"] = temas

    # report
    print(f"Course: {curso.get('asignatura')} · {len(temas)} topics · interface language: {idioma}")
    for t in temas:
        tid = t["id"]
        print(f"  {tid:>6}  {t.get('titulo','')[:48]:<48}  blocks {len(t['bloques']):>3} · worked {len(t['ejercicios_resueltos']):>2} · problems {len(t['problemas']):>2} · questions {len(t['preguntas']):>2} · test {sum(1 for x in curso['test'] if x['tema']==tid):>2} · vf {sum(1 for x in curso['vf'] if x['tema']==tid):>2} · fc {sum(1 for x in curso['flashcards'] if x['tema']==tid):>3} · labs {sum(1 for b in t['bloques'] if b.get('tipo') in ('lab','widget')):>2}")
    for a in avisos:
        print("WARNING:", a)
    for e in errores:
        print("ERROR:", e)
    if errores:
        print(f"\n{len(errores)} errors: fix them before delivering. The HTML was not generated.")
        sys.exit(1)

    (base / "datos_combinados.json").write_text(json.dumps(curso, ensure_ascii=False, indent=1), encoding="utf-8")
    datos = json.dumps(curso, ensure_ascii=False).replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    html = traducir(PLANTILLA.read_text(encoding="utf-8"), ui, idioma)
    titulo = re.sub(r"[<>&]", "", str(curso.get("asignatura")))
    buscar = re.sub(r'[<>&"]', "", f"Interactive notes for {curso.get('asignatura')}: theory by topic with step-by-step proofs, worked examples, problems with hints and solutions, tests, true or false, spaced-repetition flashcards, formula sheet and mock exam. Like an interactive textbook with a study guide.")
    html = html.replace("__TITULO__", titulo).replace("__BUSCAR__", buscar).replace("__DATOS__", datos)
    salida.write_text(html, encoding="utf-8")
    print(f"\nOK: {salida} ({salida.stat().st_size // 1024} KB), {len(avisos)} warnings")


if __name__ == "__main__":
    main()
