# apuntes-interactivos

A skill for Claude that turns the materials of a course (lecture notes, slides, problem sets, past exams) into one interactive HTML page. The page brings together:
- complete theory;
- visual labs you play with in real time;
- exercises with hints, tests and flashcards with spaced repetition;
- a study plan and mock exams.

It works for any course, level and country, from secondary school to a master's:
- maths (calculus, algebra, topology, statistics, business maths);
- physics and engineering (mechanics, fluids, electromagnetism, quantum, structures, aerospace);
- chemistry, biology, economics, finance and computer science.

The notes are written in the user's language, and the page interface comes in English and Spanish and can be translated into any other language. For courses with nothing to manipulate (history, law…), it produces the notes and the study guide without forcing labs.

## How it started

It started as a tool for teaching **IB** (International Baccalaureate) students. The goal was to help them understand what is behind each formula instead of memorising it. It then grew into a general skill for any subject.

## How to use it

1. Add the skill to Claude: upload this repository as a .zip in **Customize > Skills** (on GitHub: **Code → Download ZIP**).
2. In a chat, attach the course materials and ask, for example: "Make me interactive notes for Fluid Mechanics from these PDFs".

## Contents

- `SKILL.md`: the instructions Claude follows.
- `assets/plantilla.html`: the page, already programmed, with the lab engine. `assets/ui/` holds the interface translations.
- `scripts/`:
  - `build.py` builds and validates the page;
  - `check_math.mjs` checks the formulas;
  - `revisar.py` walks through the page in a browser and takes screenshots.
- `references/`: the content schema, the lab guide with a catalogue of ideas by subject, and three complete examples.

To see an example without Claude:

```bash
python3 references/ejemplo-ciencias/generar.py demo
python3 scripts/build.py demo
# open demo/apuntes.html in your browser
```

## License

© 2026 Víctor Fernández Longo. Released under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (see `LICENSE`).

- **Non-commercial use: free.** You can use, share and adapt it to study, to teach at a school or university, or for any non-profit purpose, as long as you credit the author.
- **Commercial use: separate licence.** To use it in academies, companies, paid courses or paid tutoring, or in products that are sold, write to **victor.fernandez.longo@gmail.com**.
