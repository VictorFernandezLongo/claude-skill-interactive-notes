# Visual labs

A lab is there to **show what is behind** an idea: the student touches something and immediately sees what changes and why. There are two block types:

- `lab`: the template's declarative engine. You describe it in JSON and it draws, recomputes and checks the challenges. Use it whenever what you show fits on a plane: functions, curves, areas, points, vectors, fields, contour lines, and also **animated physical diagrams** (wheels, bodies, springs, pendulums, waves) built from circles, polygons and springs that move with a time parameter. It covers most cases in maths, physics, engineering, chemistry, economics and statistics.
- `widget`: custom HTML + JS, with a helper kit. Use it for 3D, simulations with many bodies or particles, live numerical integration, tables, graphs, trees, algorithm animations and sampling (histograms that fill up).

Complete, tested examples:
- `references/ejemplo-labs/`: transformations, trigonometric functions, linked f, f′ and f″, f′ = 0 without an extremum, secant → tangent, Riemann sums, logistic field, phase portrait, contour lines, normal distribution and 3D.
- `references/ejemplo-ciencias/`: a wheel rolling without slipping (animated), mass and spring with the system and its graph linked, flow around a spinning cylinder (Magnus effect), superposition in a quantum well, tax incidence and balls of different metrics (topology).

## Design principles

1. **One idea per lab.** If the goal needs an "and also", it is two labs.
2. **Predict before touching.** `prediccion` with a concrete question that many people get wrong (e.g. "which way does f(x+2) move?").
3. **Fixed reference.** The original version is drawn in grey (`"ref": true`) so the change shows by contrast.
4. **Link what depends on each other.** If two things explain each other (f and f′; the data and their mean; a matrix and its eigenvalues), they go in linked panels with the same cursor, and the dragged variable moves in all of them at once (`arrastrar`).
5. **Ranges that teach.** Axes and control limits chosen so the whole phenomenon is visible and nothing overflows. Check it in the screenshots.
6. **Presets for the classics.** The cases seen in class and the typical confusions (sin 2x, 2 sin 2x, −cos x; saddle, centre, focus; n = 1, 5, 30…).
7. **Visible numbers.** `lecturas` with what changes (slope, period, area, probability, type of point…). They can be text with `si(cond, 'a', 'b')`.
8. **Challenges that prove understanding.** Conditions that only hold if the idea has been understood (e.g. "put the point on the maximum" requires f′ ≈ 0 and f″ < 0), not "move a to 3".
9. **The explanation answers the why** and connects with the theory of the topic (and with the theorem or formula people usually memorise).
10. **Choosing between cases = tabs, not a slider.** When the control picks between different things (which function, formula, algorithm or distribution), use a parameter with `"tipo": "opciones"`: it shows as named tabs and is understood at once. Controls that only make sense for one case are hidden with `visible` (e.g. the root index only with the root).
11. **Units and realism.** In applied sciences, every control and reading has its `unidad`, and ranges are physically reasonable (no negative masses, no cars at 3000 km/h). If the model stops holding in part of the range, say so in the explanation or limit the control.
12. **If there is time, animate it.** Whatever evolves (a motion, an oscillation, a wave, a population) gets a time parameter with `"animar": "ciclo"`, ideally with the system drawn on top and its graph against time below, linked with `cursor`.
13. **Level.** Secondary school: one or two controls, labels in words ("move vertically"), very concrete challenges. University: several parameters, linked panels and challenges that combine ideas.

## Schema of the `lab` block

```json
{
  "tipo": "lab", "id": "lab-deriv", "titulo": "…", "objetivo": "…",
  "prediccion": {"pregunta": "…", "respuesta": "…"},
  "params": [{"n": "x0", "min": -2.5, "max": 2.5, "step": 0.01, "val": -2, "etiqueta": "\\(x_0\\)", "unidad": "m", "animar": true, "velocidad": 40, "dec": 2}],
  "defs": {"f": "x^3-3*x", "fp": "d(f,x)", "fpp": "d2(f,x)"},
  "vista": {"xmin": -3, "xmax": 3, "ymin": -4, "ymax": 4, "alto": 320, "xpi": false, "etiquetaX": "t", "etiquetaY": "y"},
  "curvas": [{"f": "f(x)", "ref": true, "etiqueta": "…"}, {"f": "a*f(b*(x-c))+dd", "color": "acc", "etiqueta": "…", "discontinua": false, "ancho": 2.4, "desde": "…", "hasta": "…"}],
  "paneles": [ { "titulo": "…", "xmin": …, "curvas": […], "arrastrar": "x0", "cursor": "x0", … } ],
  "presets": [{"nombre": "\\(f(x+2)\\)", "valores": {"c": -2}}],
  "lecturas": [{"etiqueta": "\\(f'(x_0)\\)", "expr": "fp(x0)", "dec": 3, "unidad": "m/s"}],
  "retos": [{"texto": "Put the point on the maximum.", "cond": "abs(fp(x0))<0.06 && fpp(x0)<0"}],
  "explicacion": "markdown with LaTeX"
}
```

Field names: `params` (sliders: `n` name, `etiqueta` label, `val` initial value, `dec` decimals), `defs` (helper functions), `vista` (axes: `alto` height in px, `xpi` ticks in multiples of π, `etiquetaX`/`etiquetaY` axis labels), `curvas` (curves: `ref` grey reference, `discontinua` dashed, `ancho` width, `desde`/`hasta` from/to), `paneles` (panels), `presets` (`nombre` name, `valores` values), `lecturas` (readings), `retos` (challenges: `texto` text, `cond` condition), `explicacion` (explanation).

- **Animation**: `"animar": true` adds a ▶ button that moves the parameter back and forth; `"animar": "ciclo"` makes it advance and wrap around to the start, which is right for **time**. `velocidad` is the milliseconds between steps and `step` the increment.
- **Units**: `unidad` in a parameter or a reading is shown after the value (`"unidad": "N/m"`).
- **Tabs**: `{"n": "base", "tipo": "opciones", "etiqueta": "Function", "val": 0, "opciones": [{"etiqueta": "\\(x^n\\)", "valor": 0}, {"etiqueta": "\\(\\log_B x\\)", "valor": 4}]}`. The parameter takes the numeric `valor` of the chosen tab; use it in `si(base==0, …, …)`.
- **Conditional controls**: any parameter accepts `"visible": "base==0 || base==3"`; it is hidden when the condition is false (its value is kept).
- **Asymptotes and conditional elements**: an element whose coordinate evaluates to `NaN` is not drawn. Example: `"x1": "si(base==2, c, NaN)"` draws the vertical asymptote only for the rational function.
- **Equal axes**: `"igual": true` in a panel (or in `vista`) makes one unit the same length in x and y (round circles, true angles); the range is widened, never cropped.
- **Diagrams without axes**: `"ejes": false` and `"rejilla": false` in a panel leave only the drawing (useful for the physical system: the wall, the spring and the block).
- Without `paneles`, the block itself is the only panel and uses `vista`. With `paneles`, each one has its own axes (whatever it omits is inherited from `vista`) and its `titulo`.
- **Expressions**: JavaScript syntax with `^` as power. Available: `sin cos tan asin acos atan atan2 sinh cosh tanh exp ln log log2 sqrt cbrt abs pow min max floor ceil round sign mod pi e fact comb phi Phi clamp si(cond,a,b)` (`si` = if), the parameters, the functions in `defs`, `d(f,x)` and `d2(f,x)` (numerical derivatives) and the variables `x`, `y`, `t`. Write `-(x^2)`, never `-x^2` (in JS `-x**2` is an error). Do not use `x`, `y`, `t`, `d`, `d2`, `e` or `pi` as parameter names. For calculations with loops (Riemann sums), an immediately invoked arrow function works: `(() => { let s = 0; for (…) s += …; return s; })()`.
- Axis limits, `desde`, `hasta`, points, segments and texts accept expressions that depend on the parameters.
- **Colours**: `acc` (blue), `err` (red), `ej` (green), `obs` (amber), `teo` (purple), `alg` (teal), `ink`, `gris` (grey).

Panel elements (all optional and combinable):

| Key | What it draws | Fields |
|---|---|---|
| `curvas` | y = f(x) | `f`, `color`, `ref`, `etiqueta`, `discontinua`, `ancho`, `desde`, `hasta` |
| `parametricas` | (x(t), y(t)) | `x`, `y`, `t: [a, b]`, `color` |
| `areas` | region between `f` and `g` (or the axis) from `desde` to `hasta` | `f`, `g`, `desde`, `hasta`, `color`, `opacidad` |
| `riemann` | rectangles of a Riemann sum | `f`, `desde`, `hasta`, `n`, `modo: izq/der/med` (left/right/middle) |
| `tangentes` | tangent line to a def at `x0`, with its slope | `f` (def name), `x0`, `color`, `largo`, `etiqueta: false` |
| `marcas` | maxima, minima, inflections and zeros detected automatically | `f`, `extremos`, `inflexion`, `ceros` |
| `campo` | direction field (`pendiente` = y′(x, y)) or vector field (`dx`, `dy`), with RK4 solutions from `trayectorias` and from each click | `pendiente` or `dx`+`dy`, `trayectorias`, `densidad`, `color`, `clic: false` |
| `nivel` | contour lines of f(x, y) | `f`, `niveles` (list) or `n`, `color` |
| `circulos` | circles (wheels, discs, charges, an obstacle in a flow, sets), radius in axis units | `x`, `y`, `r`, `color`, `relleno` (fill), `opacidad`, `ancho`, `etiqueta` |
| `poligonos` | filled or open polygons (blocks, inclined planes, beams, regions of an economics or phase diagram) | `puntos` [[x, y], …] (expressions), `color`, `opacidad`, `relleno: false`, `cerrado: false`, `ancho` |
| `muelles` | zigzag spring between two points (stretches and compresses by itself) | `x1 y1 x2 y2`, `espiras` (coils), `ancho_px`, `color`, `grosor` |
| `segmentos` | segments and vectors (forces, velocities, bars, ropes) | `x1 y1 x2 y2`, `flecha` (arrow), `etiqueta`, `discontinua` |
| `puntos` | points; in `etiqueta`, `{expr}` is replaced by its value | `x`, `y`, `etiqueta`, `color`, `radio` |
| `textos` | text on the plane (no LaTeX; use Unicode: x₀, π, ²) | `x`, `y`, `t`, `color`, `tam`, `negrita` |
| `cursor` | vertical line at x = expr (to link panels) | expression |
| `arrastrar` | dragging on the panel moves that parameter (x axis; `arrastrarEje: "y"` for the vertical one) | parameter name |

`build.py` validates the block (parameters, presets, references, that it draws something) and `revisar.py` moves every control and reports any expression that fails.

## Short proofs (especially in secondary school)

A formula that people usually memorise (sin²+cos²=1, double angle, product rule, quadratic formula, area of a circle…) comes with its **short proof**: at most **half a page**, 3–5 steps of one or two lines, with a one-sentence `idea` on top. If it does not fit in half a page, give only the idea and the key step; students do not read long proofs. Whenever possible, a lab next to it **shows** what the proof proves (the unit circle for sin²+cos²=1; the formula and the typical mistake overlaid for the double angle). Full example: topic t3 of `ejemplo-labs/`.

## Custom widgets and their kit

```json
{"tipo": "widget", "id": "w-…", "titulo": "…", "objetivo": "…", "html": "<div class='ctl'></div><div class='esc'></div>",
 "js": "function body with root, katex, md, kit", "retos": ["…"], "explicacion": "…"}
```

`kit` provides:
- `kit.deslizador(container, {n, min, max, step, val, etiqueta}, onChange)`: the same slider as the labs.
- `kit.lienzo(canvas, height)`: prepares a sharp canvas and returns `{ctx, w, h}`.
- `kit.color('acc' | 'err' | …)`: the colour in the current theme (light or dark).
- `kit.cargar('three')`: a promise that loads three.js r128 from cdnjs and returns `THREE`.
- `kit.MATH` (the same functions as the labs) and `kit.fmt(number, decimals)`.

**Simulations over time.** For many bodies, collisions, particles, fluids or live numerical integration, use a `requestAnimationFrame` loop that integrates with a fixed step (semi-implicit Euler or RK4) and stops by itself when the widget leaves the page: `function loop(){ if (!root.isConnected) return; step(); draw(); requestAnimationFrame(loop); }`. Add pause and reset buttons, and readings with units (energy, momentum) that show what is conserved.

Rules: all the DOM inside `root` (`root.querySelector`); no libraries except those from `kit.cargar`; no `alert`, `confirm`, downloads or `window.open` (the artifact viewer blocks them); measure with `clientWidth` so it works on mobile. Widget `retos` are text (they are not checked automatically); if you can, check them inside the JS itself.

## Catalogue of ideas by type of course

This is a starting point for the inventory, never a limit: always look for more, concept by concept. If a course is not listed, apply the questions in step A of `SKILL.md`.

**Functions and calculus (secondary school, IB/A-level/AP, Calculus, business maths)**
- \(a\,f(b(x-c))+d\): what each number does, with presets f(x) + 2, f(x + 2), 2f(x), f(2x), f(x)/2, −f(x), f(−x).
- Lines and parabolas: slope and intercept; vertex, discriminant and number of intersections.
- \(A\sin(Bx+C)+D\): amplitude, period, phase shift and midline.
- Exponentials and logarithms: base > 1 or < 1, one as the reflection of the other; compound and continuous interest.
- f, f′ and f″ linked with a cursor: slope = height of f′; f′ = 0 at maxima and minima; concavity and inflection; f′ = 0 without an extremum.
- Limits, asymptotes, continuity and jumps; secant → tangent; tangent line as the best linear approximation; Taylor polynomial of degree n.
- Riemann sums → integral; fundamental theorem; area between curves.
- Optimisation: the quantity to maximise drawn against the variable; Lagrange multipliers as tangency between a contour line and the constraint.

**Pure maths (algebra, topology, real and complex analysis, geometry)**
- Topology: balls in the metrics \(d_1, d_2, d_\infty\) and equivalence; open and closed sets (does a ball fit around every point?); interior, closure and boundary of a draggable set; sequences that converge in one metric and not in another; compactness with covers that have no finite subcover; connectedness; homotopies between paths with a parameter \(s\).
- Real analysis: ε-δ with an adjustable band; pointwise vs uniform convergence of \(f_n\); series and partial sums.
- Complex analysis: maps of the plane by \(z^2\), \(e^z\), \(1/z\) applied to a grid; roots of unity; regions of convergence.
- Linear algebra: a 2×2 matrix transforming a grid; determinant as area; eigenvectors that do not rotate; projections and least squares.
- Geometry: conics as loci; curvature with the osculating circle; surfaces and their contour lines (3D with a widget).

**Probability, statistics and econometrics**
- Distributions with their parameters and probabilities as areas; standardising; binomial → normal.
- CLT: means of samples from non-normal populations (sampling widget).
- Bias and variance of estimators; consistency; likelihood and its curvature (Fisher information).
- Coverage of confidence intervals over repeated sampling; α, β and power; p-value as an area.
- Regression with draggable points, residuals, R² and outliers; correlation vs dependence; PCA.

**Differential equations and dynamical systems**
- Direction fields with solutions on click; equilibria and stability; bifurcations as a parameter moves.
- Phase portrait of \(\mathbf x'=A\mathbf x\): trace, determinant and type (saddle, node, focus, centre).
- Euler vs Runge-Kutta with step h; existence without uniqueness; first integrals as contour lines.

**Fourier series, signals and control**
- Partial sums with N harmonics; Gibbs phenomenon; spectrum; sampling and aliasing.
- Poles in the complex plane and step response; Bode plot; a PID controller moving \(K_p, K_i, K_d\).

**Mechanics (secondary-school physics, Physics I, analytical mechanics)**
- Kinematics: position, velocity and acceleration linked; projectile motion with angle and speed (maximum range at 45° only without drag).
- Dynamics: inclined plane with forces drawn as vectors and static vs kinetic friction; pulleys.
- Oscillations: mass and spring (system + graph), pendulum (small oscillations vs the real one), damping and resonance.
- Rigid bodies: rolling without slipping (velocity of each point), moment of inertia (which cylinder reaches the bottom first), torque and levers, gyroscope (3D).
- Gravitation: Kepler orbits from the initial velocity (circular, elliptical, escape); Hohmann transfer; Lagrange points.
- Elastic and inelastic collisions with conservation of momentum (simulation widget).

**Fluids and aerodynamics**
- Streamlines of potential flows (uniform, source, vortex, doublet) and their superposition; cylinder with circulation (Magnus) and Kutta-Joukowski.
- Bernoulli in a Venturi tube: cross-section, speed and pressure linked; Torricelli.
- Poiseuille velocity profile and Reynolds number; boundary layer.
- Lift and drag against angle of attack; stall.

**Waves, optics and acoustics**
- Superposition and interference; standing waves and modes; beats; Doppler effect.
- Refraction (Snell) and total internal reflection; lenses with ray tracing; single-slit diffraction.

**Electromagnetism and circuits**
- Field and potential of point charges (vector field + equipotential contour lines); dipole.
- Lorentz force and trajectories in a magnetic field; induction with a changing flux.
- RC, RL and RLC circuits: charging, discharging, time constant and resonance; phasors.

**Thermodynamics and statistical physics**
- Cycles in the PV diagram (area = work); Carnot and efficiency; isotherms and adiabats.
- Maxwell-Boltzmann distribution with temperature; a gas of particles bouncing off the walls (widget).

**Modern and quantum physics**
- Infinite well and harmonic oscillator: states, energies and superpositions evolving in time.
- Tunnelling against barrier height and width; wave packets and dispersion; uncertainty principle with the packet width.
- Spin and the Bloch sphere (3D); special relativity with Minkowski diagrams and time dilation.

**Engineering (structures, materials, aerospace, electronics)**
- Beams: shear force and bending moment diagrams as a load moves; deflection.
- Mohr's circle; stress-strain curve; Euler buckling.
- Tsiolkovsky rocket equation; orbital mechanics; longitudinal stability of an aircraft.

**Chemistry and biochemistry**
- Kinetics: concentrations against time for orders 0, 1 and 2; Arrhenius with temperature.
- Equilibrium and Le Chatelier when concentrations or temperature change; acid-base titrations and pH curves.
- Orbitals and molecular geometry (3D); Michaelis-Menten.

**Biology and ecology**
- Logistic growth; Lotka-Volterra predator-prey; SIR model and R₀.
- Population genetics: Hardy-Weinberg and genetic drift in small populations (sampling).

**Economics, business and finance**
- Supply and demand: equilibrium, surpluses as areas, taxes and subsidies (who pays them), price ceilings and floors.
- Elasticity along the demand curve; maximum total revenue.
- Costs: average, marginal and break-even; profit maximisation (MR = MC); monopoly vs perfect competition.
- Consumer theory: indifference curves and budget constraint (tangency); Cobb-Douglas, isoquants and returns to scale.
- Macro: IS-LM, aggregate supply and demand, Solow model and steady state.
- Finance: simple, compound and continuous interest; NPV and IRR against the discount rate; loan amortisation; efficient frontier and diversification; options and their payoff.

**Algorithms and programming**
- Step-by-step trace (`algoritmo` block) and recursion tree.
- Growth of n log n, n², 2ⁿ with a control for n.
- Dynamic-programming table filling up; a greedy algorithm that fails; backtracking with pruning; graphs (BFS, DFS, Dijkstra) in a widget.

**Databases**
- Editable tables: change the primary key and see duplicates or violations.
- Normalisation: anomalies before and after decomposing; JOINs; relational algebra step by step; indexes and transactions.

**Computer graphics**
- 3D transformations and why their order matters; homogeneous coordinates; orthographic vs perspective projection.
- Camera, lighting (ambient, diffuse, specular), z-buffer, Euler angles vs quaternions.

**Conceptual courses (history, law, philosophy…)**
- Only if it adds something: a timeline filterable by theme, an expandable outline of causes and consequences, a concept map. If there is nothing to play with, do not force labs: put the effort into clear theory, comparisons and the study guide.
