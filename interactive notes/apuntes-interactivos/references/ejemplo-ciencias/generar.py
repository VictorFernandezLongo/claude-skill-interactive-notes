"""Generates the multidisciplinary lab example (mechanics, fluids, quantum, economics and topology).

Usage: python3 generar.py <output_folder>   (creates <output_folder>/curso.json and temas/)
"""
import json
import sys
from pathlib import Path

base = Path(sys.argv[1] if len(sys.argv) > 1 else "apuntes")
(base / "temas").mkdir(parents=True, exist_ok=True)

curso = {
    "asignatura": "Labs across the sciences", "codigo": "demo-ciencias", "curso": "Skill example", "idioma": "en",
    "nivel": "bachillerato y universidad", "enfoque": "teoria",
    "descripcion": "Example of the lab engine beyond the usual maths: mechanics, fluids, quantum mechanics, economics and topology.",
    "minimos": {"bloques_marcables": 0, "ejercicios_resueltos": 0, "problemas": 0, "preguntas": 0, "test": 0, "vf": 0, "flashcards": 0, "formulario": 0},
}

# ---------- Physics: rolling ----------
L_rueda = {
    "tipo": "lab", "id": "lab-rodadura", "titulo": "A wheel rolling without slipping",
    "objetivo": "See that, on a wheel rolling without slipping, the point touching the ground is **at rest** and the top point moves at **twice** the speed of the car.",
    "prediccion": {"pregunta": "A car drives at 100 km/h. How fast does the piece of tyre touching the road move relative to the ground? And the one at the very top?",
                   "respuesta": "The bottom one is at rest (0 km/h) and the top one moves at 200 km/h. At every instant the wheel rotates about the contact point."},
    "params": [
        {"n": "th", "min": 0, "max": 9.42, "step": 0.03, "val": 0.8, "etiqueta": r"angle turned \(\theta\)", "unidad": "rad", "animar": "ciclo", "velocidad": 30, "dec": 2},
        {"n": "R", "min": 0.5, "max": 1.2, "step": 0.05, "val": 1, "etiqueta": "wheel radius", "unidad": "m"},
    ],
    "vista": {"xmin": -1, "xmax": 13, "ymin": -0.6, "ymax": 3, "alto": 300, "igual": True, "etiquetaX": "x (m)", "etiquetaY": "y (m)"},
    "curvas": [{"f": "0", "color": "gris", "etiqueta": "ground"}],
    "parametricas": [{"x": "R*(t-sin(t))", "y": "R*(1-cos(t))", "t": [0, "th"], "color": "err", "discontinua": True}],
    "circulos": [{"x": "R*th", "y": "R", "r": "R", "color": "ink", "relleno": True, "opacidad": 0.08, "ancho": 3}],
    "segmentos": [
        {"x1": "R*th", "y1": "R", "x2": "R*th-R*sin(th)", "y2": "R-R*cos(th)", "color": "gris"},
        {"x1": "R*th", "y1": "R", "x2": "R*th-R*sin(th+2.094)", "y2": "R-R*cos(th+2.094)", "color": "gris"},
        {"x1": "R*th", "y1": "R", "x2": "R*th-R*sin(th+4.189)", "y2": "R-R*cos(th+4.189)", "color": "gris"},
        {"x1": "R*th", "y1": "R", "x2": "R*th+0.8*R", "y2": "R", "flecha": True, "color": "acc", "etiqueta": "v centre"},
        {"x1": "R*th-R*sin(th)", "y1": "R-R*cos(th)", "x2": "R*th-R*sin(th)+0.8*R*(1-cos(th))", "y2": "R-R*cos(th)+0.8*R*sin(th)", "flecha": True, "color": "err"},
    ],
    "puntos": [{"x": "R*th-R*sin(th)", "y": "R-R*cos(th)", "color": "err"}, {"x": "R*th", "y": "R", "color": "acc", "radio": 4}],
    "lecturas": [
        {"etiqueta": "speed of the red point / speed of the centre", "expr": "2*abs(sin(th/2))", "dec": 2},
        {"etiqueta": "height of the red point", "expr": "R-R*cos(th)", "dec": 2, "unidad": "m"},
    ],
    "presets": [{"nombre": "Point at the bottom", "valores": {"th": 6.283}}, {"nombre": "Point at the top", "valores": {"th": 3.1416}}],
    "retos": [
        {"texto": "Leave the red point exactly where it is at rest (do one full turn first).", "cond": "th>3 && 2*abs(sin(th/2))<0.04"},
        {"texto": "Put the red point where it moves at twice the speed of the car.", "cond": "2*abs(sin(th/2))>1.99"},
    ],
    "explicacion": r"Rolling without slipping means \(v_{\text{centre}}=\omega R\). Each point adds the velocity of the centre and the rotational velocity, \(\vec v=\vec v_{\text{centre}}+\vec\omega\times\vec r\). At the bottom they cancel (\(\omega R-\omega R=0\)) and at the top they add up (\(2\omega R\)). That is why the red arrow is always perpendicular to the line from the contact point to the red point: at every instant the wheel **rotates about the point touching the ground**. The dashed curve is a cycloid.",
}

L_muelle = {
    "tipo": "lab", "id": "lab-muelle", "titulo": "Mass and spring: what sets the period",
    "objetivo": "See that the period of an oscillator depends only on \\(k\\) and \\(m\\), **not** on how far you pull it before letting go.",
    "prediccion": {"pregunta": "If you stretch the spring twice as far before releasing it, does one oscillation take longer, shorter or the same?",
                   "respuesta": "The same. It travels twice the distance, but also twice as fast: \\(T=2\\pi\\sqrt{m/k}\\) does not depend on \\(A\\)."},
    "params": [
        {"n": "tt", "min": 0, "max": 10, "step": 0.02, "val": 0, "etiqueta": "time", "unidad": "s", "animar": "ciclo", "velocidad": 20},
        {"n": "k", "min": 1, "max": 20, "step": 0.1, "val": 4, "etiqueta": "spring constant \\(k\\)", "unidad": "N/m"},
        {"n": "m", "min": 0.2, "max": 3, "step": 0.05, "val": 1, "etiqueta": "mass \\(m\\)", "unidad": "kg"},
        {"n": "A", "min": 0.1, "max": 0.6, "step": 0.01, "val": 0.4, "etiqueta": "amplitude \\(A\\)", "unidad": "m"},
    ],
    "paneles": [
        {"titulo": "The system", "xmin": -1.4, "xmax": 1, "ymin": -0.35, "ymax": 0.35, "alto": 130, "ejes": False, "rejilla": False,
         "segmentos": [{"x1": -1.2, "y1": -0.3, "x2": -1.2, "y2": 0.3, "color": "ink", "ancho": 4},
                       {"x1": 0, "y1": -0.3, "x2": 0, "y2": 0.3, "color": "gris", "discontinua": True}],
         "muelles": [{"x1": -1.2, "y1": 0, "x2": "A*cos(sqrt(k/m)*tt)-0.15", "y2": 0, "espiras": 10}],
         "poligonos": [{"puntos": [["A*cos(sqrt(k/m)*tt)-0.15", -0.15], ["A*cos(sqrt(k/m)*tt)+0.15", -0.15], ["A*cos(sqrt(k/m)*tt)+0.15", 0.15], ["A*cos(sqrt(k/m)*tt)-0.15", 0.15]], "color": "acc", "opacidad": 0.5}]},
        {"titulo": "Position against time", "xmin": 0, "xmax": 10, "ymin": -0.7, "ymax": 0.7, "alto": 220, "etiquetaX": "t (s)", "etiquetaY": "x (m)",
         "curvas": [{"f": "A*cos(sqrt(k/m)*x)", "color": "acc", "etiqueta": "x(t)"}],
         "cursor": "tt", "arrastrar": "tt",
         "puntos": [{"x": "tt", "y": "A*cos(sqrt(k/m)*tt)", "color": "acc"}]},
    ],
    "lecturas": [
        {"etiqueta": "period \\(T=2\\pi\\sqrt{m/k}\\)", "expr": "2*pi*sqrt(m/k)", "dec": 3, "unidad": "s"},
        {"etiqueta": "maximum speed \\(A\\omega\\)", "expr": "A*sqrt(k/m)", "dec": 3, "unidad": "m/s"},
        {"etiqueta": "energy \\(\\tfrac12 kA^2\\)", "expr": "0.5*k*A^2", "dec": 3, "unidad": "J"},
    ],
    "presets": [{"nombre": "Stiff spring", "valores": {"k": 20, "m": 1}}, {"nombre": "Heavy mass", "valores": {"k": 4, "m": 3}}],
    "retos": [
        {"texto": "Get a period of 2 s.", "cond": "abs(2*pi*sqrt(m/k)-2)<0.03"},
        {"texto": "With an amplitude of 0.5 m, make the maximum speed 1 m/s.", "cond": "abs(A-0.5)<0.006 && abs(A*sqrt(k/m)-1)<0.03"},
    ],
    "explicacion": r"The force is \(F=-kx\), so \(m\ddot x=-kx\) and the solution is \(x(t)=A\cos(\omega t)\) with \(\omega=\sqrt{k/m}\). The amplitude only scales the curve and does not change when it repeats. A stiffer spring (larger \(k\)) pushes harder and speeds up the cycle. A larger mass is harder to move and slows it down.",
}

L_cilindro = {
    "tipo": "lab", "id": "lab-magnus", "titulo": "Air around a spinning cylinder (Magnus effect)",
    "objetivo": "See that, if the cylinder spins, the air flows faster on one side than on the other, and that this difference is the lift.",
    "prediccion": {"pregunta": "The air comes from the left and the cylinder spins clockwise. Where does the air flow faster, over the top or underneath? Which way is the push?",
                   "respuesta": "Over the top, where the spin goes with the air. More speed means less pressure (Bernoulli), so the force points upwards."},
    "params": [{"n": "G", "min": 0, "max": 16, "step": 0.1, "val": 0, "etiqueta": r"circulation \(\Gamma\) (spin)"}],
    "vista": {"xmin": -3, "xmax": 3, "ymin": -2, "ymax": 2, "alto": 340, "igual": True},
    "nivel": {"f": "y*(1-1/(x^2+y^2))+G/(2*pi)*ln(sqrt(x^2+y^2))",
              "niveles": [-2.4, -2, -1.6, -1.2, -0.8, -0.5, -0.25, 0, 0.25, 0.5, 0.8, 1.2, 1.6, 2, 2.4], "color": "acc", "res": 160},
    "circulos": [{"x": 0, "y": 0, "r": 1, "color": "gris", "relleno": True, "opacidad": 0.6, "ancho": 2}],
    "puntos": [{"x": "si(G<=4*pi, sqrt(1-(G/(4*pi))^2), NaN)", "y": "-G/(4*pi)", "color": "err", "etiqueta": "stagnation"},
               {"x": "si(G<=4*pi, -sqrt(1-(G/(4*pi))^2), NaN)", "y": "-G/(4*pi)", "color": "err"}],
    "lecturas": [
        {"etiqueta": "speed on top / \\(U\\)", "expr": "2+G/(2*pi)", "dec": 2},
        {"etiqueta": "speed underneath / \\(U\\)", "expr": "abs(G/(2*pi)-2)", "dec": 2},
        {"etiqueta": "lift coefficient \\(C_L=\\Gamma/(Ua)\\)", "expr": "G", "dec": 2},
    ],
    "presets": [{"nombre": "No spin", "valores": {"G": 0}}, {"nombre": "Stagnation points merged", "valores": {"G": 12.57}}],
    "retos": [
        {"texto": "Make the two stagnation points merge into one.", "cond": "abs(G-4*pi)<0.15"},
        {"texto": "Make the air flow three times faster over the top than underneath.", "cond": "abs((2+G/(2*pi))/abs(G/(2*pi)-2)-3)<0.08"},
    ],
    "explicacion": r"The lines are streamlines of the potential flow \(\psi=U r\sin\theta\,(1-a^2/r^2)+\frac{\Gamma}{2\pi}\ln r\) (here \(U=a=1\)). Without spin the flow is symmetric and there is no net force. Spin adds speed on top and removes it underneath. By Bernoulli, \(p+\tfrac12\rho v^2\) is constant, so the pressure on top is lower. The Kutta-Joukowski theorem gives the force per metre: \(L'=\rho U\Gamma\). It is the same idea that explains the lift of a wing.",
}

L_pozo = {
    "tipo": "lab", "id": "lab-pozo", "titulo": "A particle in a box: superposition of two states",
    "objetivo": "See that a state of well-defined energy does not move, and that motion appears when two energies are **mixed**.",
    "prediccion": {"pregunta": "If the particle is only in the ground state, does its probability density change over time?",
                   "respuesta": "No: a stationary state only picks up a phase \\(e^{-iEt/\\hbar}\\), which disappears when you take \\(|\\psi|^2\\). It moves when two levels are mixed, at the rate set by their energy difference."},
    "params": [
        {"n": "tt", "min": 0, "max": 0.4244, "step": 0.002, "val": 0, "etiqueta": "time", "animar": "ciclo", "velocidad": 25, "dec": 3},
        {"n": "al", "min": 0, "max": 1.5708, "step": 0.01, "val": 0.785, "etiqueta": r"mixing \(\alpha\) (\(c_1=\cos\alpha\), \(c_2=\sin\alpha\))"},
        {"n": "n2", "tipo": "opciones", "etiqueta": "Second state", "val": 2, "opciones": [{"etiqueta": "n = 2", "valor": 2}, {"etiqueta": "n = 3", "valor": 3}]},
    ],
    "defs": {"rho": "2*(cos(al)*sin(pi*x))^2 + 2*(sin(al)*sin(n2*pi*x))^2 + 4*cos(al)*sin(al)*sin(pi*x)*sin(n2*pi*x)*cos((n2^2-1)*pi^2/2*tt)"},
    "vista": {"xmin": -0.1, "xmax": 1.1, "ymin": 0, "ymax": 4.2, "alto": 300, "etiquetaX": "x / L", "etiquetaY": "|Ψ|²"},
    "curvas": [
        {"f": "2*(cos(al)*sin(pi*x))^2 + 2*(sin(al)*sin(n2*pi*x))^2", "ref": True, "etiqueta": "without the interference term", "desde": 0, "hasta": 1},
        {"f": "rho(x)", "color": "teo", "etiqueta": "probability density at time t", "desde": 0, "hasta": 1},
    ],
    "areas": [{"f": "rho(x)", "desde": 0, "hasta": 1, "color": "teo", "opacidad": 0.15}],
    "segmentos": [{"x1": 0, "y1": 0, "x2": 0, "y2": 4.2, "color": "ink", "ancho": 4}, {"x1": 1, "y1": 0, "x2": 1, "y2": 4.2, "color": "ink", "ancho": 4}],
    "lecturas": [{"etiqueta": "mean position \\(\\langle x\\rangle / L\\)", "expr": "(() => { let s = 0; const n = 400; for (let i = 0; i < n; i++) { const xx = (i + 0.5) / n; s += xx * rho(xx) / n; } return s; })()", "dec": 3}],
    "presets": [{"nombre": "Ground state only", "valores": {"al": 0}}, {"nombre": "Half and half", "valores": {"al": 0.785}}],
    "retos": [
        {"texto": "Get the mean position as far left as possible (below 0.33 L).", "cond": "(() => { let s = 0; const n = 400; for (let i = 0; i < n; i++) { const xx = (i + 0.5) / n; s += xx * rho(xx) / n; } return s; })()<0.33"},
        {"texto": "Find a state in which the density does not move as time goes by.", "cond": "cos(al)*sin(al)<0.01"},
    ],
    "explicacion": r"With \(\Psi=c_1\psi_1e^{-iE_1t/\hbar}+c_2\psi_n e^{-iE_nt/\hbar}\), taking \(|\Psi|^2\) produces the cross term \(2c_1c_2\psi_1\psi_n\cos\big((E_n-E_1)t/\hbar\big)\). It is the only part that depends on time, which is why the density oscillates at the frequency of the energy **difference** (here \(\hbar=m=L=1\), \(E_n=n^2\pi^2/2\)). If \(c_1c_2=0\) there is no cross term and nothing moves.",
}

# ---------- Economics ----------
QT = "(8-tx)/(b+dd)"
PC = f"(10-b*{QT})"
PP = f"({PC}-tx)"
Q0 = "8/(b+dd)"
P0 = f"(10-b*{Q0})"
L_impuesto = {
    "tipo": "lab", "id": "lab-impuesto", "titulo": "Who really pays a tax",
    "objetivo": "See that who bears a tax is decided by the **slopes** of supply and demand, not by who hands it to the tax authority.",
    "prediccion": {"pregunta": "The government charges a per-unit tax to the **producers**. Do they pay all of it?",
                   "respuesta": "Not necessarily. Whoever reacts less to the price pays more: if demand is very inelastic, almost the whole tax ends up in the price consumers pay."},
    "params": [
        {"n": "tx", "min": 0, "max": 6, "step": 0.1, "val": 2, "etiqueta": "tax per unit", "unidad": "€"},
        {"n": "b", "min": 0.2, "max": 3, "step": 0.1, "val": 1, "etiqueta": "slope of demand (how much P falls when Q rises)"},
        {"n": "dd", "min": 0.2, "max": 3, "step": 0.1, "val": 1, "etiqueta": "slope of supply"},
    ],
    "vista": {"xmin": 0, "xmax": 10, "ymin": 0, "ymax": 11, "alto": 340, "etiquetaX": "Q", "etiquetaY": "P (€)"},
    "curvas": [
        {"f": "10-b*x", "color": "acc", "etiqueta": "demand"},
        {"f": "2+dd*x", "color": "ej", "etiqueta": "supply"},
        {"f": "2+dd*x+tx", "color": "ej", "discontinua": True, "etiqueta": "supply with tax"},
    ],
    "areas": [
        {"f": "10-b*x", "g": PC, "desde": 0, "hasta": QT, "color": "acc", "opacidad": 0.18},
        {"f": PP, "g": "2+dd*x", "desde": 0, "hasta": QT, "color": "ej", "opacidad": 0.18},
    ],
    "poligonos": [
        {"puntos": [[0, PP], [QT, PP], [QT, PC], [0, PC]], "color": "obs", "opacidad": 0.35},
        {"puntos": [[QT, PP], [QT, PC], [Q0, P0]], "color": "err", "opacidad": 0.4},
    ],
    "lecturas": [
        {"etiqueta": "tax revenue (orange)", "expr": f"tx*{QT}", "dec": 2, "unidad": "€"},
        {"etiqueta": "deadweight loss (red)", "expr": f"0.5*tx*({Q0}-{QT})", "dec": 2, "unidad": "€"},
        {"etiqueta": "share of the tax paid by consumers", "expr": f"si(tx>0, 100*({PC}-{P0})/tx, NaN)", "dec": 0, "unidad": "%"},
    ],
    "presets": [{"nombre": "Inelastic demand (tobacco)", "valores": {"b": 3, "dd": 0.5}}, {"nombre": "Elastic demand", "valores": {"b": 0.2, "dd": 2}}],
    "retos": [
        {"texto": "Make consumers pay more than 85 % of the tax.", "cond": f"tx>0.5 && ({PC}-{P0})/tx>0.85"},
        {"texto": "With both slopes equal to 1, find the tax that raises the most revenue.", "cond": "abs(b-1)<0.01 && abs(dd-1)<0.01 && abs(tx-4)<0.06"},
    ],
    "explicacion": r"The tax separates the price the consumer pays, \(P_c\), from the price the producer receives, \(P_p=P_c-t\). With demand \(P=10-bQ\) and supply \(P=2+dQ\), consumers bear the fraction \(\frac{b}{b+d}\) of the tax: it depends only on the slopes. A steep (inelastic) demand puts almost all of it on the consumer. The quantity sold falls, and the red triangle is what is lost: sales that no longer happen and that nobody collects. Revenue \(t\,Q(t)\) rises and then falls, because a very high tax leaves almost no sales (the idea behind the Laffer curve).",
}

# ---------- Topology ----------
L_bolas = {
    "tipo": "lab", "id": "lab-bolas", "titulo": "Balls in different metrics and open sets",
    "objetivo": "See that the \"ball\" depends on the metric, but that in every metric \\(d_p\\) the same sets are open: a small ball always fits around each point.",
    "prediccion": {"pregunta": "With the taxicab distance, \\(d_1=|x_1-x_2|+|y_1-y_2|\\), what shape is the ball of radius 1?",
                   "respuesta": "A diamond (a square rotated by 45°). With \\(p=2\\) it is the usual circle and, as \\(p\\to\\infty\\), a square."},
    "params": [
        {"n": "p", "min": 1, "max": 12, "step": 0.01, "val": 2, "etiqueta": r"\(p\) of the metric \(d_p\)"},
        {"n": "qx", "min": -1.2, "max": 1.2, "step": 0.01, "val": 0.5, "etiqueta": r"point \(q\): \(x\)"},
        {"n": "qy", "min": -1.2, "max": 1.2, "step": 0.01, "val": 0.3, "etiqueta": r"point \(q\): \(y\)"},
        {"n": "ep", "min": 0.02, "max": 0.8, "step": 0.01, "val": 0.2, "etiqueta": r"radius \(\varepsilon\) of the ball around \(q\)"},
    ],
    "vista": {"xmin": -1.6, "xmax": 1.6, "ymin": -1.6, "ymax": 1.6, "alto": 340, "igual": True},
    "nivel": [{"f": "(abs(x)^p+abs(y)^p)^(1/p)", "niveles": [1], "color": "acc", "ancho": 2.5, "res": 220},
              {"f": "(abs((x-qx)/ep)^p+abs((y-qy)/ep)^p)^(1/p)", "niveles": [1], "color": "err", "ancho": 2, "res": 220}],
    "puntos": [{"x": "qx", "y": "qy", "color": "err", "etiqueta": "q"}, {"x": 0, "y": 0, "color": "acc", "radio": 3.5}],
    "lecturas": [
        {"etiqueta": r"\(d_p(0, q)\)", "expr": "(abs(qx)^p+abs(qy)^p)^(1/p)", "dec": 3},
        {"etiqueta": "is the red ball guaranteed to fit inside the blue one?", "expr": "si((abs(qx)^p+abs(qy)^p)^(1/p)+ep<=1, 'yes (triangle inequality)', 'not guaranteed')"},
    ],
    "presets": [{"nombre": "Taxicab (p = 1)", "valores": {"p": 1}}, {"nombre": "Euclidean (p = 2)", "valores": {"p": 2}}, {"nombre": "Almost max (p = 12)", "valores": {"p": 12}}],
    "retos": [
        {"texto": "With p = 1, fit a ball of radius greater than 0.1 around q inside the unit ball, with q at a distance greater than 0.7 from the origin.", "cond": "p<1.01 && ep>0.1 && (abs(qx)^p+abs(qy)^p)^(1/p)>0.7 && (abs(qx)^p+abs(qy)^p)^(1/p)+ep<=1"},
        {"texto": "Put q at (0.6, 0.6) and find the p for which q lies exactly on the boundary of the unit ball.", "cond": "abs(qx-0.6)<0.006 && abs(qy-0.6)<0.006 && abs((abs(qx)^p+abs(qy)^p)^(1/p)-1)<0.01"},
    ],
    "explicacion": r"A set \(U\) is open if for every \(q\in U\) there is an \(\varepsilon>0\) with \(B(q,\varepsilon)\subseteq U\). By the triangle inequality, \(\varepsilon\le 1-d(0,q)\) is enough. Moreover \(d_\infty\le d_p\le d_1\le 2\,d_\infty\) in the plane, so a ball of one metric always fits inside a ball of another: the metrics are **equivalent** and define the same topology, even though the balls have different shapes.",
}

temas = [
    {"id": "t1", "orden": 1, "titulo": "Physics and engineering", "resumen": "Rolling, oscillations, fluids and quantum mechanics.",
     "bloques": [L_rueda, L_muelle, L_cilindro, L_pozo]},
    {"id": "t2", "orden": 2, "titulo": "Economics", "resumen": "Incidence of a tax in a competitive market.", "bloques": [L_impuesto]},
    {"id": "t3", "orden": 3, "titulo": "Topology", "resumen": "Metrics, balls and open sets.", "bloques": [L_bolas]},
]
json.dump(curso, open(base / "curso.json", "w"), ensure_ascii=False, indent=1)
for t in temas:
    json.dump(t, open(base / "temas" / f"{t['id']}.json", "w"), ensure_ascii=False, indent=1)
print("ok", base)
