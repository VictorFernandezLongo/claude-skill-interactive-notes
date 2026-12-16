# Content schema

The content of the notes lives in an `apuntes/` folder with this layout:

```
apuntes/
  curso.json        course data, exam and study plan
  temas/t1.json     one file per topic (everything in the topic: theory, exercises and guide)
  temas/t2.json
  ...
  ui.json           optional: interface translation for languages other than en/es
```

`scripts/build.py apuntes/` merges it, validates it and generates `apuntes/apuntes.html`.

**Field names are Spanish identifiers** (`titulo`, `enunciado`, `hipotesis`, `demostracion`…). They are fixed by the schema: use them exactly as written here, whatever the language of the notes. Only the *values* are in the language of the notes.

Correct examples (read them before writing the first topic):
- `references/ejemplo-completo/`: one complete statistical-inference topic, with the level of detail expected in theory, problems and study guide. The example course is maths, but the level of detail is the same for any other.
- `references/ejemplo-labs/` and `references/ejemplo-ciencias/`: labs for maths and for physics, fluids, quantum mechanics, economics and topology.

## Text: Markdown + LaTeX

Every text field accepts:
- `$...$` (inline) and `$$...$$` (display) with KaTeX LaTeX. Also `\(...\)` and `\[...\]`.
- `**bold**`, `*italics*`, `` `code` ``, lists with `- ` or `1. `, tables with `|`, `> quote`, ```` ```python ```` blocks.
- `[[block-id]]` or `[[id|text]]`: internal link to a theory block.
- In JSON, every LaTeX `\` is written `\\` (`"$\\frac{1}{n}$"`). If you generate the JSON from Python, use `r"..."` strings and `json.dumps`.
- A literal `$` is written `\\$`. Do not use `$` for money; write "USD", "€", etc.
- Macros must exist in KaTeX: `\operatorname{Var}`, `\mathbb{R}`, `\xrightarrow{P}`, `\mathbf 1`… No `\newcommand` and no packages.

## curso.json

| Field | Type | Notes |
|---|---|---|
| `asignatura` | text | required: course name |
| `codigo` | text | short; identifies the saved progress (do not change it later) |
| `curso` | text | e.g. "IB Mathematics AA HL · 2026-27", "2nd year Aerospace Engineering" |
| `descripcion` | text | one sentence |
| `idioma` | language code | `en` (default), `es`, `fr`, `de`… Sets the interface language; see SKILL.md |
| `nivel` | text | in the terms of the user's education system: "Year 11 (GCSE)", "A-level", "IB DP2", "AP Calculus BC", "university", "master"… Sets language, rigour and labs |
| `enfoque` | `teoria`, `aplicada`, `teoria+codigo`, `conceptual` (or combinations) | see SKILL.md |
| `examen` | object | `fecha` (YYYY-MM-DD), `duracion_min`, `formato` (markdown), `material` (allowed materials) |
| `plan` | list | sessions: `titulo`, `duracion`, `cuando`, `temas` [ids], `tareas` [text] |
| `minimos` | object | optional: changes the quality minimums per topic (`bloques_marcables`, `ejercicios_resueltos`, `problemas`, `preguntas`, `test`, `vf`, `flashcards`, `formulario`, `laboratorios`) |

## temas/tN.json

| Field | Notes |
|---|---|
| `id` | `t1`, `t2`… (letters, digits, `-`, `_` only) |
| `orden` | number, for sorting |
| `titulo`, `resumen` | title; 1–2 sentence summary |
| `objetivos` | list: what you must be able to do by the end of the topic |
| `bloques` | the theory, in reading order (see below) |
| `ejercicios_resueltos` | worked examples: `titulo`, `fuente`, `enunciado`, `pasos` [text], `resultado`, `clave` |
| `problemas` | `titulo`?, `tipo`? (default "Problem"), `dificultad` 1–3, `fuente`, `enunciado`, `pistas` [text, from least to most], `solucion`, `respuesta` |
| `preguntas` | open questions: `pregunta`, `respuesta` (model answer), `claves` [what must not be missing] |
| `test` | `pregunta`, `opciones` [3–5], `correcta` (0-based index), `explicacion`, `dificultad` 1–3, `ref` (block id) |
| `vf` | true or false: `afirmacion`, `valor` (true/false), `justificacion` |
| `flashcards` | `tipo` (definition, theorem, formula, proof key, concept, recipe…), `frente` (front), `dorso` (back) |
| `formulario` | `nombre`, `formula` (usually `$$...$$`), `cuando` (when to use it), `ref` |

The `id`s of exercises, problems, questions, tests, etc. are generated automatically if you leave them out. **Do not reorder or delete** items in an already published topic without explicit `id`s: the user's saved progress goes by id. The safest is to always give theory blocks an `id`.

In `test`, always put the correct option in position 0 (`"correcta": 0`): the page shuffles the options when showing them.

### Theory blocks

Common fields: `id`, `tipo`, `titulo`, `idea` (the intuition in plain words; shown before the formal statement), `fuente` (file and page/slide), `peso_examen` (how many times it has come up in exams, if known), `usa` [ids of the blocks it relies on; draws the topic map], `numero` (e.g. "2.3", if the materials number them).

| `tipo` | Specific fields |
|---|---|
| `definicion` (definition) | `enunciado`; optional `contenido`, `ejemplo`, `no_ejemplo` (non-example), `intuicion`, `error` (watch out) |
| `teorema`, `proposicion`, `lema`, `corolario` | `enunciado`, `hipotesis` [{`texto`, `por_que`, `contraejemplo`}], `demostracion` {`idea`, `pasos` [text], `se_pide_entera` bool (asked in full in exams), `texto`?, `nombre`? (e.g. "Derivation")}, plus the optional fields of a definition |
| `ley`, `principio`, `modelo` (law, principle, model) | For applied sciences (Newton's laws, Bernoulli's principle, IS-LM model, ideal gas…). Same fields as `teorema`: `hipotesis` holds the **assumptions** (shown as "Assumptions"), with `por_que` and, in `contraejemplo`, what happens when they fail. If it is derived, `demostracion` with `"nombre": "Derivation"`. |
| `algoritmo` | `contenido`, `pseudocodigo`, `lenguaje`, `codigo`, `invariante`, `correccion`, `complejidad`, `traza` {`entrada`, `pasos` [{`linea`, `estado` {var: value}, `nota`}]} |
| `ejemplo`, `observacion`, `nota`, `error_comun` | example, remark, note, common mistake: `contenido` |
| `texto` | `contenido` (linking prose between blocks, no box) |
| `figura` | `svg` (inline SVG, use `currentColor` or neutral colours) and `contenido` (caption) |
| `widget` | `objetivo`, `contenido`, `html`, `js` (function body receiving `root`, `katex`, `md`, `kit`), `retos` (text), `explicacion`. See `references/laboratorios.md`. |
| `lab` | Declarative lab with controls: `objetivo`, `prediccion`, `params`, `defs`, `vista` or `paneles`, `curvas`…, `presets`, `lecturas`, `retos`, `explicacion`. Full schema in `references/laboratorios.md`. |

In `traza.pasos[].estado`, values can be numbers, text, lists (drawn as an array) or lists of lists (drawn as a table/matrix; `null` shows as `·`). `linea` is the line of `codigo` (from 1) that gets highlighted.
