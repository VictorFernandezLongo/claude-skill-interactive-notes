---
name: "apuntes-interactivos"
description: "Turns the materials of any course, from secondary school to university (maths, physics, engineering, chemistry, economics, statistics, computer science…), into interactive notes: complete theory, real-time visual labs, exercises, tests, flashcards and mock exams, in any language."
license: "CC BY-NC 4.0. See LICENSE. Commercial use: victor.fernandez.longo@gmail.com"
---

# Interactive notes

Turns the materials of a course (lecture notes, slides, textbooks, problem sets, past exams, syllabus) into **one interactive HTML page**. The page works both as the definitive notes and as a complete study guide.

It works for any course, level and country: secondary school (GCSE, middle and high school, ESO, Abitur…), pre-university programmes (IB, A-levels, AP, Bachillerato, baccalauréat…), vocational training, university and master's. It covers:
- pure maths (calculus, algebra, topology…) and applied maths (business maths, statistics…);
- physics and engineering (mechanics, fluids, electromagnetism, quantum, structures, aerospace…);
- chemistry, biology, economics, finance and computer science.

A course with nothing to manipulate (history, law, philosophy…) also works: it gets theory, a concept map and the study guide, without forced labs.

## The guiding idea

**Understand what is behind things instead of memorising procedures.** Someone who memorises "if \(f'=0\) and \(f''<0\) it is a maximum", "\(T=2\pi\sqrt{m/k}\)" or "a tax is paid by whoever hands it to the government" without seeing why, does not understand it and cannot enjoy it.

So every topic gives a big picture of how each idea fits with the others. Whenever possible, it also has a **lab**: something you play with in real time to **see** what changes and why. That holds for a secondary-school function as much as for the Cramér-Rao bound, the flow around a wing, a quantum well, tax incidence or the balls of a metric.

The page is already programmed (`assets/plantilla.html`), including a lab engine. Your job is the **content**:
- Write it as JSON following the schema in `references/esquema.md`.
- Build it with `scripts/build.py` and check it.
- Do not rewrite the template for each course. If the template lacks something a course really needs, add it to the template in a general way (plus `build.py` and the docs) so every course benefits.

The JSON field names are Spanish identifiers (`titulo`, `enunciado`, `hipotesis`…). They are part of the schema: keep them exactly as documented, whatever the language of the notes.

What the page has:
- topic index with progress;
- theory in blocks: definitions, theorems, laws, principles and models with their hypotheses or assumptions, step-by-step proofs and derivations, examples, common mistakes, algorithms with traces;
- **labs** with controls, linked graphs, animation over time, a prediction, challenges that tick themselves and an explanation;
- concept map per topic; worked examples; problems with hints and solutions; open questions;
- multiple-choice tests; true or false; flashcards with spaced repetition; formula sheet; study plan;
- timed mock exam; "My mistakes"; self-test mode; search; dark mode; printable version; exportable progress.

## Language

- Write the notes in the **user's language** (or the language of the course if the user asks). If the materials are in another language, give the original term in brackets the first time. Keep the notation of the materials.
- Set `"idioma"` in `curso.json` to the language code of the notes (`"en"`, `"es"`, `"fr"`, `"de"`, `"pt"`, `"it"`, `"ca"`…). The page interface (buttons, menus) then follows it:
  - English (`en`) is built in, and Spanish (`es`) ships with the skill.
  - For any other language, run `python3 <skill>/scripts/build.py --ui-keys apuntes/ui.json`, translate the **values** (keep keys, HTML and `${…}` exactly) and save the file as `apuntes/ui.json`. `build.py` warns if it is missing.

## What course it is and how to approach it

Before starting, settle three things (from the materials or by asking):

- **`nivel`** in `curso.json`, in the terms of the user's education system: e.g. `"Year 10 (GCSE)"`, `"IB Mathematics AA HL"`, `"A-level Physics"`, `"AP Calculus BC"`, `"2.º Bachillerato"`, `"1st year engineering"`, `"master"`. It sets the language, notation, depth of proofs and complexity of the labs.
  - Secondary school: very short sentences, no unnecessary notation, one control per idea and very concrete challenges.
  - University: full rigour and labs with several parameters and linked panels.
  - Follow the official syllabus and exam style of that system when the materials or the user point to it (e.g. IB command terms, A-level mark schemes, AP free-response questions).
  - If the notes are for the user's own students, ask which level if they have not said.
- **`enfoque`** in `curso.json`:
  - `teoria`: definitions, theorems, hypotheses, proofs and relationships (maths, theoretical statistics). Default for maths.
  - `aplicada`: laws, principles and models with their assumptions and range of validity; derivations; solving methods; numerical problems with units (physics, engineering, chemistry, economics, business).
  - `teoria+codigo`: additionally, complete `algoritmo` blocks (pseudocode, code, invariant, complexity, trace) and problems about writing, tracing and debugging code.
  - `conceptual`: courses without calculation (history, law, philosophy, descriptive biology…). Definitions, causes and consequences, comparisons, timelines and outlines, without proofs. Labs only if there is something real to play with (a filterable timeline, an expandable outline, a concept map). Lower the minimums that make no sense (`formulario`, `laboratorios`) in `minimos`.
  - They can be combined (e.g. `aplicada+codigo` for numerical methods). If the user asks for something else, do that.
- **`idioma`**: see "Language" above.

## Quality standard

1. **Full coverage.** Every definition, theorem, law, principle, model, proposition, lemma, corollary and algorithm in the materials gets its block. Before closing a topic, cross-check the list of results in the materials against your blocks (`cobertura.md`).
2. **Faithfulness.** Statements with all their hypotheses (or assumptions) and the notation of the materials. Nothing that is not in the materials; if you add something for clarity, make it clear it is yours. Flag errata in the materials and give the corrected version.
3. **Style.** First a concrete example with small numbers (or a real situation), then the idea (`idea` field), and only then the formal statement. No odd metaphors. Short sentences.
4. **Results really worked through.**
   - Theorems: each hypothesis separately, with why it is needed and a counterexample when it is dropped.
   - Laws and models: each assumption separately, with what happens when it fails (e.g. "incompressible flow: stops holding above Mach 0.3").
   - Proofs and derivations in short steps, with the central idea in one sentence.
5. **See before memorising.** Everything the visual inventory marks as high priority gets its lab (see "Visual labs").
6. **Real exercises first.** ALL the exercises in the problem sets and past exams, with their `fuente`. If they have no solution, solve them yourself. Then add your own up to the minimums.
7. **Everything verified.** Calculations in solutions, examples and test answers checked with code (sympy, numpy, scipy). With physical quantities, also check units and dimensions (e.g. with `pint`), orders of magnitude and limiting cases. In programming courses, run the code and generate traces by running it. In labs, check that every challenge can be achieved.
8. **Good study-guide questions.** Distractors taken from real mistakes; explanations that say why the trap fails; atomic flashcards.
9. **Do not invent what is examined.** `peso_examen`, `se_pide_entera` and the exam format come from past exams and the syllabus. If there are none, say so and do not mark them.

Minimums per topic (`build.py` warns): 2 worked examples, 5 problems, 4 open questions, 10 test questions, 6 true/false, 12 flashcards, 1 formula and **at least 1 lab**, unless the visual inventory justifies that there is nothing to see. They are minimums, and you can adjust them with `minimos` in `curso.json` when the course calls for it.

## Short proofs and derivations

Every formula that people usually memorise gets a proof (or a derivation in the sciences: `"nombre": "Derivation"`) of **half a page at most**: 3–5 short steps and a one-sentence idea. If possible, put a lab next to it showing the same thing. If the full proof is longer, give only the idea and the key step. See `references/laboratorios.md`.

## Visual labs

### Step A · Visual inventory (`apuntes/visualizaciones.md`), before writing the topics

Go through **every concept in every topic**. For each one, ask whether something would be easier to understand by seeing and playing with it. These questions help in any course:

- Is there a **parameter** that changes the result? (a constant, a coefficient, an interest rate, a slope, a temperature)
- Does something **evolve over time**? (a motion, an oscillation, a reaction, a population, an investment, a wave)
- Is there a **shape or a space**? (a curve, a surface, a field, a 3D body, a ball of a metric, a mechanism)
- Do two quantities **depend on each other**? (f and f′, position and velocity, supply and demand, pressure and speed)
- Is there an **equilibrium, an optimum or a critical point**? (maxima, market equilibrium, break-even, stability, bifurcation)
- Is there **randomness**? (sampling, distributions, measurement errors)
- Is there a **step-by-step process**? (an algorithm, a reaction in stages, a thermodynamic cycle, a chain of causes)
- Is there a **typical confusion** that seeing the extreme case would break?

Write one row per visualisable idea:

| Topic | Concept | What you play with (controls) | What you see change | Which misunderstanding or rote learning it breaks | Type | Priority |
|---|---|---|---|---|---|---|

- **Type**:
  - `lab`: declarative engine on a plane, with curves, areas, points, vectors, fields, contour lines, circles, polygons and springs, animated or not.
  - `widget`: custom with the kit, for 3D, simulations of particles or bodies, tables, graphs, algorithm animations or sampling.
- **Priority**: high (usually memorised without understanding, or comes up a lot in exams), medium or low.
- Be exhaustive: the inventory must list **everything** that could be represented, even if not all of it gets built. Use the catalogue in `references/laboratorios.md` as a starting point, never as a limit: if a concept is not in the catalogue, design the lab anyway.
- If the user is around, show them the summarised list and ask what they prioritise or whether anything is missing before building. If not, build all the high and medium ones.

### Step B · Build

Read `references/laboratorios.md` (design, schema of the `lab` block, widget kit and catalogue) and the examples:
- `references/ejemplo-labs/`: functions, derivatives, ODEs, statistics, 3D.
- `references/ejemplo-ciencias/`: rolling, spring, fluids, quantum, economics and topology.

Every lab follows the pattern **predict → play → explain → challenge**:

1. `objetivo`: which idea becomes clear by playing with it, in one sentence.
2. `prediccion`: a question that forces a guess before touching anything, with its answer.
3. Controls and graphs:
   - One idea per lab, with the original version in grey as a reference.
   - Linked panels when two things depend on each other (the system and its graph; f and f′; data and statistic).
   - To choose between cases (which function, which material, which regime), tabs, never a slider.
   - `presets` for the classic cases and typical confusions; `lecturas` with the changing numbers, **with their units**.
   - Realistic values and ranges in applied sciences.
4. `explicacion`: why what you see happens, connected with the theory of the topic.
5. `retos`: two or three verifiable goals that can only be achieved by someone who has understood (not by moving a control at random).

Place each lab in the theory right after the concept it illustrates. It also appears with the others in the topic's "Labs" tab and in the global view.

## Workflow

### 0. Prepare
- Locate the materials (connected folder, attachments or project). If they are on a virtual campus and there is a browser, offer to download them.
- If there are no materials (only the course name or a syllabus), say so, ask for the syllabus or course guide and, if the user wants to go on like that, build from the standard syllabus of that level and system, marking your own content in `fuente`.
- Create `apuntes/` with `curso.json` and `temas/`.
- Read `references/esquema.md`, `references/laboratorios.md` and the examples in `references/`.

### 1. Materials inventory (`apuntes/inventario.md`)
Read **all** the materials. For slides with formulas or figures, look at the pages as images. Note what each file covers, the official syllabus, the assessment, the exam format and what comes up in past exams. If something important is missing, say so in one line and carry on.

### 2. Visual inventory (`apuntes/visualizaciones.md`)
This is step A above.

### 3. Skeleton
`curso.json` (asignatura, codigo, nivel, enfoque, idioma, examen) and one `temas/tN.json` per topic with `id`, `orden`, `titulo` and `resumen`. Build the page to see the structure.

### 4. Topic by topic, complete
1. `cobertura.md`: every result in the topic with its source.
2. `bloques` in reading order, with `usa` for the map and the inventory's labs in place.
3. `ejercicios_resueltos` and `problemas` (real ones first), verified with code.
4. `preguntas`, `test`, `vf`, `flashcards` and `formulario`.
5. Tick off the coverage and the visual table (which labs are done). Do not move on with gaps.
6. Build, check and deliver an intermediate version as soon as the first topic is ready.

To generate lots of JSON with LaTeX without escaping errors, write a Python script with `r"..."` strings and `json.dumps` (like `references/ejemplo-ciencias/generar.py`).

### 5. Global guide
`plan` in `curso.json`: sessions until the exam, with spaced reviews, the high-priority labs at the start of each topic and a mock exam at the end. Check the exam section and the links between topics.

### 6. Build and check (every time something changes)
```bash
python3 <skill>/scripts/build.py apuntes/
npm install --prefix /tmp/kx katex@0.16.11 @highlightjs/cdn-assets@11.9.0 three@0.128.0   # once
NODE_PATH=/tmp/kx/node_modules node <skill>/scripts/check_math.mjs apuntes/datos_combinados.json
python3 <skill>/scripts/revisar.py apuntes/apuntes.html apuntes/capturas --libs /tmp/kx/node_modules
```
- `build.py`: fix every ERROR. The minimum and lab WARNINGS must be covered before finishing, or justified.
- `check_math.mjs`: every formula compiles in KaTeX.
- `revisar.py`: goes through every view, **moves every lab control**, detects JavaScript and expression errors and saves screenshots. **Look at the screenshots**, especially the labs: the change must be visible, the axis and control ranges must show what matters, and nothing may overflow. If Playwright is missing: `pip install playwright && playwright install chromium`.

### 7. Deliver
- With an artifacts tool, publish `apuntes.html` as an artifact and update the same artifact in later versions. Otherwise, deliver the HTML.
- Keep `codigo` fixed across versions: it is the key of the saved progress.
- Final message: topics, number of results, labs, exercises and questions; what is missing or could not be verified; errata found.

## Extending or fixing later
- "Add topic N", "more labs for topic 3": edit only that `temas/tN.json` (and `visualizaciones.md`), rebuild, check and publish again.
- If something is wrong, check it against the materials and also fix whatever depends on it.
- Do not change existing `id`s: progress would be lost.

## Integrity
If the assessment forbids AI in an exam or assignment, the notes are for learning to do it without help. For graded work, do not produce the submission: explain the theory and methods.
