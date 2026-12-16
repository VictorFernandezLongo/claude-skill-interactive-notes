"""Generates the maths lab example (functions, derivatives, ODEs, statistics, contour lines, 3D, short trigonometry proofs).

Usage: python3 generar.py <output_folder>   (creates <output_folder>/curso.json and temas/)
"""
import json
from pathlib import Path

import sys
base = Path(sys.argv[1] if len(sys.argv) > 1 else "apuntes")
(base / "temas").mkdir(parents=True, exist_ok=True)

curso = {"asignatura": "Example labs", "codigo": "demo-labs", "curso": "Skill example", "idioma": "en",
         "nivel": "bachillerato y universidad", "enfoque": "teoria",
         "descripcion": "Example of the lab engine: functions and derivatives (secondary school), ODEs, statistics, contour lines and 3D.",
         "minimos": {"bloques_marcables": 0, "ejercicios_resueltos": 0, "problemas": 0, "preguntas": 0, "test": 0, "vf": 0, "flashcards": 0, "formulario": 0}}

L_transf = {
    "tipo": "lab", "id": "lab-transf", "titulo": r"What each number does in \(a\cdot f\big(b(x-c)\big)+d\)",
    "objetivo": r"Pick a function and see that what you change **outside** f moves it vertically and what you change **inside** moves it horizontally, and that inside everything works “the other way round”. The asymptotes move with the graph.",
    "prediccion": {"pregunta": r"If you change \(f(x)\) to \(f(x)+2\), the graph goes up 2. What do you think \(f(x+2)\) does? And \(f(2x)\)?",
                   "respuesta": r"\(f(x+2)\) moves 2 to the **left**, not to the right, and \(f(2x)\) is **squeezed** to half its width. Check it with c and b, for any function."},
    "params": [
        {"n": "base", "tipo": "opciones", "etiqueta": "Function", "val": 0, "opciones": [
            {"etiqueta": r"\(x^n\)", "valor": 0}, {"etiqueta": r"\(\sqrt[n]{x}\)", "valor": 1}, {"etiqueta": r"\(1/x^n\)", "valor": 2},
            {"etiqueta": r"\(B^{kx}\)", "valor": 3}, {"etiqueta": r"\(\log_B x\)", "valor": 4}, {"etiqueta": r"\(\sin x\)", "valor": 5}, {"etiqueta": r"\(|x|\)", "valor": 6}]},
        {"n": "np", "min": 1, "max": 5, "step": 1, "val": 2, "etiqueta": r"exponent \(n\) of \(x^n\)", "dec": 0, "visible": "base==0"},
        {"n": "ri", "min": 2, "max": 5, "step": 1, "val": 2, "etiqueta": r"index \(n\) of the root", "dec": 0, "visible": "base==1"},
        {"n": "rk", "min": 1, "max": 4, "step": 1, "val": 1, "etiqueta": r"exponent \(n\) of \(1/x^n\)", "dec": 0, "visible": "base==2"},
        {"n": "B", "min": 0.2, "max": 5, "step": 0.1, "val": 2, "etiqueta": r"base \(B\)", "visible": "base==3 || base==4"},
        {"n": "ke", "min": -3, "max": 3, "step": 0.1, "val": 1, "etiqueta": r"exponent \(k\) in \(B^{kx}\)", "visible": "base==3"},
        {"n": "a", "min": -3, "max": 3, "step": 0.1, "val": 1, "etiqueta": r"\(a\) (stretch vertically)"},
        {"n": "b", "min": -3, "max": 3, "step": 0.1, "val": 1, "etiqueta": r"\(b\) (stretch horizontally)"},
        {"n": "c", "min": -4, "max": 4, "step": 0.1, "val": 0, "etiqueta": r"\(c\) (move horizontally)"},
        {"n": "dd", "min": -4, "max": 4, "step": 0.1, "val": 0, "etiqueta": r"\(d\) (move vertically)"}],
    "defs": {
        "raiz": "si(mod(ri,2)==1, sign(x)*abs(x)^(1/ri), si(x>=0, x^(1/ri), NaN))",
        "f": "si(base==0, x^np, si(base==1, raiz(x), si(base==2, 1/x^rk, si(base==3, B^(ke*x), si(base==4, ln(x)/ln(B), si(base==5, sin(x), abs(x)))))))",
        "g": "a*f(b*(x-c))+dd",
        "px": "si(base==3 || base==5 || base==6, 0, 1)"},
    "vista": {"xmin": -6, "xmax": 6, "ymin": -5, "ymax": 6, "alto": 380},
    "curvas": [{"f": "f(x)", "ref": True, "etiqueta": r"original \(f(x)\)"}, {"f": "g(x)", "color": "acc", "etiqueta": r"\(a\,f(b(x-c))+d\)"}],
    "segmentos": [
        {"x1": "si(base==2 || base==4, c, NaN)", "y1": "-50", "x2": "si(base==2 || base==4, c, NaN)", "y2": "50", "color": "obs", "discontinua": True, "etiqueta": "asymptote"},
        {"x1": "-50", "y1": "si(base==2 || base==3, dd, NaN)", "x2": "50", "y2": "si(base==2 || base==3, dd, NaN)", "color": "obs", "discontinua": True}],
    "puntos": [{"x": "px(0)", "y": "f(px(0))", "color": "gris", "radio": 4},
               {"x": "px(0)/b + c", "y": "a*f(px(0))+dd", "color": "err", "etiqueta": "({px(0)/b + c}, {a*f(px(0))+dd})"}],
    "presets": [{"nombre": r"\(f(x)+2\)", "valores": {"a": 1, "b": 1, "c": 0, "dd": 2}}, {"nombre": r"\(f(x+2)\)", "valores": {"a": 1, "b": 1, "c": -2, "dd": 0}},
                {"nombre": r"\(2f(x)\)", "valores": {"a": 2, "b": 1, "c": 0, "dd": 0}}, {"nombre": r"\(f(2x)\)", "valores": {"a": 1, "b": 2, "c": 0, "dd": 0}},
                {"nombre": r"\(f(x)/2\)", "valores": {"a": 0.5, "b": 1, "c": 0, "dd": 0}}, {"nombre": r"\(-f(x)\)", "valores": {"a": -1, "b": 1, "c": 0, "dd": 0}},
                {"nombre": r"\(f(-x)\)", "valores": {"a": 1, "b": -1, "c": 0, "dd": 0}}, {"nombre": "untransformed", "valores": {"a": 1, "b": 1, "c": 0, "dd": 0}}],
    "lecturas": [{"etiqueta": "the grey point ends up at the red one", "expr": "'(' + px(0).toFixed(1) + ', ' + f(px(0)).toFixed(2) + ') → (' + (px(0)/b + c).toFixed(2) + ', ' + (a*f(px(0))+dd).toFixed(2) + ')'"},
                 {"etiqueta": "note", "expr": "si(base==4 && abs(B-1)<0.05, 'with base 1 there is no logarithm', si(base==3 && abs(B-1)<0.05, 'with base 1 the exponential is constant', '—'))"}],
    "retos": [
        {"texto": r"With \(x^2\), put the vertex at \((2,-3)\) without changing the shape.", "cond": "base==0 && np==2 && abs(c-2)<0.05 && abs(dd+3)<0.05 && abs(a-1)<0.05 && abs(abs(b)-1)<0.05"},
        {"texto": r"With \(1/x\), move the asymptotes to \(x=1\) and \(y=2\).", "cond": "base==2 && rk==1 && abs(c-1)<0.05 && abs(dd-2)<0.05"},
        {"texto": r"With base \(B=2\), get \((1/2)^x\) without changing the base.", "cond": "base==3 && abs(B-2)<0.05 && abs(ke*b+1)<0.05 && abs(a-1)<0.05 && abs(c)<0.05 && abs(dd)<0.05"},
        {"texto": r"Make a logarithm cross the x-axis at \(x=3\).", "cond": "base==4 && abs(B-1)>0.05 && abs(dd)<0.05 && abs(c+1/b-3)<0.05"}],
    "explicacion": r"""- **Outside f** (a and d) you act on the **output**: \(a\) multiplies every height (if negative, it flips it) and \(d\) adds to it. Horizontal asymptotes move up with \(d\).
- **Inside f** (b and c) you act on the **input**. \(f(x-c)\) takes at \(x\) the value \(f\) had at \(x-c\): everything happens \(c\) units **later**, to the right. That is why \(f(x+2)\) goes left, and the vertical asymptote of \(1/x\) or \(\log x\) moves to \(x=c\).
- \(f(2x)\) reaches each value with **half** the x: the graph is compressed. Inside, multiplying compresses and dividing stretches, the opposite of outside.
- A minus sign outside reflects vertically (\(-f(x)\)); inside, horizontally (\(f(-x)\)). That is why \(B^{-x}=(1/B)^x\).
- The grey point \((p, f(p))\) ends up at \(\big(p/b+c,\ a f(p)+d\big)\): horizontally, first divide by \(b\) and add \(c\); vertically, multiply by \(a\) and add \(d\)."""}

L_trig = {
    "tipo": "lab", "id": "lab-trig", "titulo": r"The sinusoid \(A\,\sin(Bx+C)+D\)",
    "objetivo": r"Separate the four ideas of a trigonometric function: **amplitude** (A), **period** (B), **phase shift** (C) and **midline** (D), and see why \(-\cos x\) is a shifted sine.",
    "prediccion": {"pregunta": r"Is \(\sin(2x)\) wider or narrower than \(\sin x\)? And \(2\sin(2x)\)?", "respuesta": r"\(\sin 2x\) makes two waves where \(\sin x\) makes one: period \(\pi\), narrower. \(2\sin 2x\) is just as narrow and also twice as tall."},
    "params": [{"n": "A", "min": -3, "max": 3, "step": 0.1, "val": 1, "etiqueta": r"\(A\) amplitude"}, {"n": "B", "min": 0.2, "max": 4, "step": 0.1, "val": 1, "etiqueta": r"\(B\) frequency"},
               {"n": "C", "min": -6.3, "max": 6.3, "step": 0.05, "val": 0, "etiqueta": r"\(C\) phase shift"}, {"n": "Dv", "min": -3, "max": 3, "step": 0.1, "val": 0, "etiqueta": r"\(D\) midline"}],
    "vista": {"xmin": -6.4, "xmax": 6.4, "ymin": -4, "ymax": 4, "alto": 320, "xpi": True},
    "curvas": [{"f": "sin(x)", "ref": True, "etiqueta": r"\(\sin x\)"}, {"f": "A*sin(B*x+C)+Dv", "etiqueta": r"\(A\sin(Bx+C)+D\)"}],
    "segmentos": [{"x1": "-6.4", "y1": "Dv", "x2": "6.4", "y2": "Dv", "color": "obs", "discontinua": True},
                  {"x1": "-C/B", "y1": "Dv", "x2": "-C/B+2*pi/B", "y2": "Dv", "color": "err", "ancho": 4, "etiqueta": "one period"}],
    "presets": [{"nombre": r"\(\sin x\)", "valores": {"A": 1, "B": 1, "C": 0, "Dv": 0}}, {"nombre": r"\(\sin 2x\)", "valores": {"A": 1, "B": 2, "C": 0, "Dv": 0}},
                {"nombre": r"\(2\sin 2x\)", "valores": {"A": 2, "B": 2, "C": 0, "Dv": 0}}, {"nombre": r"\(\sin(x/2)\)", "valores": {"A": 1, "B": 0.5, "C": 0, "Dv": 0}},
                {"nombre": r"\(-\sin x\)", "valores": {"A": -1, "B": 1, "C": 0, "Dv": 0}}, {"nombre": r"\(\sin x+1\)", "valores": {"A": 1, "B": 1, "C": 0, "Dv": 1}}],
    "lecturas": [{"etiqueta": "amplitude \\(|A|\\)", "expr": "abs(A)"}, {"etiqueta": "period \\(2\\pi/B\\)", "expr": "2*pi/B"}, {"etiqueta": "the wave starts at \\(x=-C/B\\)", "expr": "-C/B"}],
    "retos": [{"texto": r"Get a wave with period \(\pi\) and amplitude 3.", "cond": "abs(2*pi/B-pi)<0.05 && abs(abs(A)-3)<0.05"},
              {"texto": r"Draw exactly \(-\cos x\) (hint: it is a shifted sine).", "cond": "abs(A*sin(B*0+C)+Dv+cos(0))<0.06 && abs(A*sin(B*1+C)+Dv+cos(1))<0.06 && abs(A*sin(B*2.5+C)+Dv+cos(2.5))<0.06"},
              {"texto": r"Make the function oscillate between 1 and 5.", "cond": "abs(Dv-3)<0.05 && abs(abs(A)-2)<0.05"}],
    "explicacion": r"\(A\) multiplies the output: the height of the wave. \(B\) multiplies the input: \(B\) waves fit in the same stretch of axis, so the period is \(2\pi/B\). The wave starts where \(Bx+C=0\), at \(x=-C/B\): that is why the real shift is \(C/B\), not \(C\). \(D\) raises the midline. And \(-\cos x=\sin(x-\pi/2)\): cosine is a sine shifted a quarter of a period."}

L_deriv = {
    "tipo": "lab", "id": "lab-deriv", "titulo": r"\(f\), \(f'\) and \(f''\) together: why \(f'=0\) at a maximum",
    "objetivo": r"See that \(f'(x_0)\) **is** the slope of the tangent, that at a maximum or minimum the tangent must be horizontal, and that \(f''\) tells you whether the slope is increasing or decreasing (whether the curve is \(\cup\) or \(\cap\)).",
    "prediccion": {"pregunta": r"You are climbing a mountain and reach the summit. Exactly at the summit, does the tangent go up, down or is it horizontal? And what sign does the slope have just before and just after?",
                   "respuesta": r"Before, it goes up (\(f'>0\)); after, it goes down (\(f'<0\)). To go from positive to negative without jumps, at the summit it must be **0**: horizontal tangent."},
    "params": [{"n": "x0", "min": -2.5, "max": 2.5, "step": 0.01, "val": -2, "etiqueta": r"\(x_0\)", "animar": True, "velocidad": 40}],
    "defs": {"f": "x^3-3*x", "fp": "d(f,x)", "fpp": "d2(f,x)"},
    "paneles": [
        {"titulo": r"\(f(x)=x^3-3x\) and its tangent at \(x_0\)", "xmin": -2.6, "xmax": 2.6, "ymin": -4, "ymax": 4, "alto": 260, "arrastrar": "x0",
         "curvas": [{"f": "f(x)", "color": "acc"}], "tangentes": [{"f": "f", "x0": "x0", "color": "err"}], "marcas": [{"f": "f", "extremos": True, "inflexion": True}],
         "puntos": [{"x": "x0", "y": "f(x0)", "color": "err"}], "cursor": "x0"},
        {"titulo": r"\(f'(x)\): the slope at each point", "xmin": -2.6, "xmax": 2.6, "ymin": -4, "ymax": 8, "alto": 190, "arrastrar": "x0",
         "areas": [{"f": "max(fp(x),0)", "color": "ej", "opacidad": 0.18}, {"f": "min(fp(x),0)", "color": "err", "opacidad": 0.18}],
         "curvas": [{"f": "fp(x)", "color": "obs"}], "marcas": [{"f": "fp", "ceros": True}], "puntos": [{"x": "x0", "y": "fp(x0)", "color": "err", "etiqueta": "f'(x₀) = {fp(x0)}"}], "cursor": "x0"},
        {"titulo": r"\(f''(x)\): is the slope increasing or decreasing?", "xmin": -2.6, "xmax": 2.6, "ymin": -16, "ymax": 16, "alto": 170, "arrastrar": "x0",
         "areas": [{"f": "max(fpp(x),0)", "color": "ej", "opacidad": 0.18}, {"f": "min(fpp(x),0)", "color": "err", "opacidad": 0.18}],
         "curvas": [{"f": "fpp(x)", "color": "teo"}], "puntos": [{"x": "x0", "y": "fpp(x0)", "color": "err", "etiqueta": "f''(x₀) = {fpp(x0)}"}], "cursor": "x0"}],
    "lecturas": [{"etiqueta": r"\(f'(x_0)\) (slope)", "expr": "fp(x0)"}, {"etiqueta": r"\(f''(x_0)\)", "expr": "fpp(x0)"},
                 {"etiqueta": "here the curve is", "expr": "si(abs(fpp(x0))<0.15,'almost straight (inflection)', si(fpp(x0)>0,'∪ (concave up)','∩ (concave down)'))"}],
    "retos": [{"texto": "Put the point on the **maximum**. Look at the tangent and at the sign of f''.", "cond": "abs(fp(x0))<0.06 && fpp(x0)<0"},
              {"texto": "Now on the **minimum**.", "cond": "abs(fp(x0))<0.06 && fpp(x0)>0"},
              {"texto": "Find the point where the slope is **most negative**. What happens to f'' there?", "cond": "abs(fpp(x0))<0.1 && abs(x0)<0.03"}],
    "explicacion": r"""- The height of the graph of \(f'\) at \(x_0\) is the slope of the red tangent. Where \(f\) increases, \(f'\) is above the axis (green); where it decreases, below (red).
- At the maximum \(f'\) goes from positive to negative: it **crosses 0**. That is why you solve \(f'(x)=0\) to find candidates.
- \(f''\) is the slope of \(f'\). At the maximum \(f'\) is **decreasing** (from + to −), so \(f''<0\): the curve is \(\cap\). At the minimum \(f'\) increases, \(f''>0\), curve \(\cup\).
- At the **inflection point** the curve changes from \(\cap\) to \(\cup\): \(f''\) changes sign and the slope reaches its extreme value (here, the most negative). The tangent **crosses** the curve."""}

L_silla = {
    "tipo": "lab", "id": "lab-silla", "titulo": r"Is \(f'(x)=0\) always a maximum or a minimum?",
    "objetivo": r"See a case where \(f'=0\) and there is **no** extremum: the tangent is horizontal but the function keeps increasing. That is why you need to check the sign of \(f'\) on both sides (or \(f''\)).",
    "prediccion": "With k = 0, the function is x³. At x = 0, is there a maximum, a minimum or neither?",
    "params": [{"n": "k", "min": -3, "max": 3, "step": 0.05, "val": -2, "etiqueta": r"\(k\) in \(f(x)=x^3+kx\)", "animar": True}],
    "defs": {"f": "x^3+k*x"},
    "vista": {"xmin": -2.5, "xmax": 2.5, "ymin": -4, "ymax": 4, "alto": 320},
    "curvas": [{"f": "f(x)", "etiqueta": r"\(f(x)=x^3+kx\)"}, {"f": "d(f,x)", "color": "obs", "discontinua": True, "etiqueta": r"\(f'(x)=3x^2+k\)"}],
    "marcas": [{"f": "f", "extremos": True, "inflexion": True}], "tangentes": [{"f": "f", "x0": "0", "color": "err", "etiqueta": False}],
    "lecturas": [{"etiqueta": "number of extrema", "expr": "si(k<-0.001, 2, 0)"}, {"etiqueta": r"\(f'(0)\)", "expr": "k"}],
    "retos": [{"texto": "Get a function with no extrema but with a point of horizontal tangent.", "cond": "abs(k)<0.03"},
              {"texto": "Put the extrema at x = ±1.", "cond": "abs(k+3)<0.05"}],
    "explicacion": r"With \(k=0\), \(f'(x)=3x^2\ge0\): the slope is 0 at \(x=0\) but it **does not change sign**; the function increases before and after. It is an inflection point with a horizontal tangent. An extremum requires \(f'\) to **change sign**; \(f'=0\) only gives candidates. And here \(f''(0)=0\), so the second-derivative test does not decide."}

L_sec = {
    "tipo": "lab", "id": "lab-secante", "titulo": "From secant to tangent: what a derivative is",
    "objetivo": r"See that the derivative is the **limit** of the slopes of the secants \(\frac{f(x_0+h)-f(x_0)}{h}\) as \(h\to0\).",
    "prediccion": "If you bring the second point closer to the first (h → 0), what happens to the blue line?",
    "params": [{"n": "x0", "min": -1.5, "max": 2, "step": 0.05, "val": 0.5, "etiqueta": r"\(x_0\)"}, {"n": "h", "min": 0.01, "max": 2, "step": 0.01, "val": 1.5, "etiqueta": r"\(h\)", "animar": True}],
    "defs": {"f": "0.5*x^3-x+1"},
    "vista": {"xmin": -2.5, "xmax": 3.5, "ymin": -2, "ymax": 6, "alto": 330},
    "curvas": [{"f": "f(x)"}],
    "segmentos": [{"x1": "x0-3", "y1": "f(x0)-3*(f(x0+h)-f(x0))/h", "x2": "x0+4", "y2": "f(x0)+4*(f(x0+h)-f(x0))/h", "color": "acc", "ancho": 1.8},
                  {"x1": "x0", "y1": "f(x0)", "x2": "x0+h", "y2": "f(x0)", "color": "obs", "discontinua": True, "etiqueta": "h"},
                  {"x1": "x0+h", "y1": "f(x0)", "x2": "x0+h", "y2": "f(x0+h)", "color": "obs", "discontinua": True, "etiqueta": "Δy"}],
    "tangentes": [{"f": "f", "x0": "x0", "color": "err", "discontinua": True}],
    "puntos": [{"x": "x0", "y": "f(x0)", "color": "err"}, {"x": "x0+h", "y": "f(x0+h)", "color": "acc"}],
    "lecturas": [{"etiqueta": r"slope of the secant \(\frac{\Delta y}{h}\)", "expr": "(f(x0+h)-f(x0))/h"}, {"etiqueta": r"\(f'(x_0)\)", "expr": "d(f,x0)"}, {"etiqueta": "difference", "expr": "abs((f(x0+h)-f(x0))/h-d(f,x0))", "dec": 4}],
    "retos": [{"texto": "Make the secant and the tangent differ by less than 0.05.", "cond": "abs((f(x0+h)-f(x0))/h-d(f,x0))<0.05"}],
    "explicacion": r"The secant joins two points of the curve; its slope is \(\Delta y/h\). As \(h\) shrinks, the second point approaches the first and the secant turns until it matches the tangent. The derivative is exactly that limiting value: \(f'(x_0)=\lim_{h\to0}\frac{f(x_0+h)-f(x_0)}{h}\)."}

L_riem = {
    "tipo": "lab", "id": "lab-riemann", "titulo": "The integral as a sum of rectangles",
    "objetivo": r"See that \(\int_a^b f\) is the limit of sums of rectangle areas as their number grows.",
    "prediccion": "With left-endpoint rectangles on an increasing function, do you fall short or overshoot?",
    "params": [{"n": "n", "min": 1, "max": 60, "step": 1, "val": 4, "etiqueta": r"\(n\) rectangles", "animar": True, "dec": 0, "velocidad": 120},
               {"n": "b", "min": 0.5, "max": 3, "step": 0.05, "val": 2, "etiqueta": r"upper limit \(b\)"}],
    "defs": {"f": "x^2/2+0.5"},
    "vista": {"xmin": -0.3, "xmax": 3.2, "ymin": -0.3, "ymax": 5.5, "alto": 320},
    "riemann": [{"f": "f(x)", "desde": "0", "hasta": "b", "n": "n", "modo": "izq"}],
    "curvas": [{"f": "f(x)"}],
    "lecturas": [{"etiqueta": "sum of rectangles", "expr": "(() => { let s2 = 0; const dx = b/n; for (let k = 0; k < n; k++) s2 += f(k*dx)*dx; return s2; })()"}, {"etiqueta": r"exact integral \(b^3/6+b/2\)", "expr": "b^3/6+b/2"}],
    "retos": [{"texto": "Get the error below 0.05 with b = 2.", "cond": "abs(b-2)<0.03 && (b^3/6+b/2) - (() => { let s2 = 0; const dx = b/n; for (let k = 0; k < n; k++) s2 += f(k*dx)*dx; return s2; })() < 0.05"}],
    "explicacion": r"Each rectangle has base \(b/n\) and height \(f\) at its left endpoint. Since \(f\) is increasing, it stays below: the sum underestimates. As \(n\) grows, the gaps shrink and the sum tends to the integral."}

t1 = {"id": "t1", "orden": 1, "titulo": "Functions and derivatives (secondary school)", "resumen": "Transformations, trigonometric functions, derivative, extrema, inflection and integral, to play with.",
      "bloques": [L_transf, L_trig, L_deriv, L_silla, L_sec, L_riem]}

L_log = {
    "tipo": "lab", "id": "lab-logistica", "titulo": r"Direction field of \(y'=r\,y\,(1-y/K)\)",
    "objetivo": "See that an ODE draws a slope at every point of the plane and that each solution is a curve following those slopes. Equilibria are horizontal solutions.",
    "prediccion": "If you start with a small population, does it grow without limit?",
    "params": [{"n": "r", "min": -1, "max": 2, "step": 0.05, "val": 1, "etiqueta": r"\(r\) (rate)"}, {"n": "K", "min": 1, "max": 5, "step": 0.1, "val": 3, "etiqueta": r"\(K\) (capacity)"}],
    "vista": {"xmin": 0, "xmax": 10, "ymin": -1, "ymax": 6, "alto": 360, "etiquetaX": "t", "etiquetaY": "y"},
    "campo": {"pendiente": "r*y*(1-y/K)", "trayectorias": [[0, 0.2], [0, 5.5]]},
    "segmentos": [{"x1": "0", "y1": "K", "x2": "10", "y2": "K", "color": "obs", "discontinua": True, "etiqueta": "y = K"}],
    "retos": [{"texto": "Make the equilibrium y = K **repelling** (solutions move away from it).", "cond": "r<0"}],
    "explicacion": r"At each point \((t,y)\) the segment has slope \(r y(1-y/K)\). If \(0<y<K\) the slope is positive: the population grows and slows down as it approaches \(K\). At \(y=0\) and \(y=K\) the slope is 0: equilibria. With \(r>0\), \(K\) attracts and 0 repels; with \(r<0\) it is the other way round."}

L_fase = {
    "tipo": "lab", "id": "lab-fase", "titulo": r"Phase portrait of \(\mathbf x'=A\mathbf x\)",
    "objetivo": "Relate the trace and determinant of A to the shape of the orbits: node, saddle, focus or centre.",
    "prediccion": "If the eigenvalues are complex with negative real part, what will the orbits look like?",
    "params": [{"n": "a11", "min": -3, "max": 3, "step": 0.1, "val": -0.5, "etiqueta": r"\(a_{11}\)"}, {"n": "a12", "min": -3, "max": 3, "step": 0.1, "val": 2, "etiqueta": r"\(a_{12}\)"},
               {"n": "a21", "min": -3, "max": 3, "step": 0.1, "val": -2, "etiqueta": r"\(a_{21}\)"}, {"n": "a22", "min": -3, "max": 3, "step": 0.1, "val": -0.5, "etiqueta": r"\(a_{22}\)"}],
    "vista": {"xmin": -4, "xmax": 4, "ymin": -3, "ymax": 3, "alto": 380},
    "campo": {"dx": "a11*x+a12*y", "dy": "a21*x+a22*y", "trayectorias": [[2, 2], [-2, -2], [3, -1], [-3, 1]], "densidad": 20},
    "lecturas": [{"etiqueta": "trace", "expr": "a11+a22"}, {"etiqueta": "determinant", "expr": "a11*a22-a12*a21"},
                 {"etiqueta": "type", "expr": "si(a11*a22-a12*a21<0,'saddle', si((a11+a22)^2-4*(a11*a22-a12*a21)<0, si(abs(a11+a22)<0.05,'centre', si(a11+a22<0,'stable focus','unstable focus')), si(a11+a22<0,'stable node','unstable node')))"}],
    "presets": [{"nombre": "Saddle", "valores": {"a11": 1, "a12": 0, "a21": 0, "a22": -1}}, {"nombre": "Centre", "valores": {"a11": 0, "a12": 1, "a21": -1, "a22": 0}},
                {"nombre": "Stable node", "valores": {"a11": -1, "a12": 0, "a21": 0, "a22": -2}}],
    "retos": [{"texto": "Get a **centre** (closed orbits).", "cond": "abs(a11+a22)<0.05 && (a11+a22)^2-4*(a11*a22-a12*a21)<0"}],
    "explicacion": "The type is decided by the trace T and the determinant Δ: Δ < 0 saddle; T² − 4Δ < 0 rotation (focus or centre, depending on the sign of T); otherwise, node. Click on the plane to draw more orbits."}

L_nivel = {
    "tipo": "lab", "id": "lab-nivel", "titulo": r"Contour lines of \(x^2+a\,y^2\)",
    "objetivo": "See how a single parameter turns ellipses (minimum) into hyperbolas (saddle point).",
    "params": [{"n": "a", "min": -2, "max": 2, "step": 0.05, "val": 1, "etiqueta": r"\(a\)"}],
    "vista": {"xmin": -3, "xmax": 3, "ymin": -2, "ymax": 2, "alto": 320},
    "nivel": {"f": "x^2+a*y^2", "niveles": [-3, -2, -1, -0.5, 0.5, 1, 2, 3, 4], "color": "teo"},
    "retos": [{"texto": "Get circles.", "cond": "abs(a-1)<0.03"}, {"texto": "Get a saddle point.", "cond": "a<-0.05"}],
    "prediccion": "If a is negative, are the curves still closed?",
    "explicacion": "With a > 0 the surface is a bowl: closed curves around the minimum. With a < 0 it rises in x and falls in y: a saddle, open curves."}

L_norm = {
    "tipo": "lab", "id": "lab-normal", "titulo": r"The normal \(N(\mu,\sigma^2)\) and area as probability",
    "objetivo": "See that μ moves the bell curve, σ widens it (and flattens it, because the total area is still 1) and that a probability is an area.",
    "prediccion": "If you double σ, is the bell twice as tall or half as tall?",
    "params": [{"n": "mu", "min": -3, "max": 3, "step": 0.1, "val": 0, "etiqueta": r"\(\mu\)"}, {"n": "s", "min": 0.3, "max": 3, "step": 0.05, "val": 1, "etiqueta": r"\(\sigma\)"},
               {"n": "aa", "min": -5, "max": 5, "step": 0.05, "val": -1, "etiqueta": r"\(a\)"}, {"n": "bb", "min": -5, "max": 5, "step": 0.05, "val": 1, "etiqueta": r"\(b\)"}],
    "defs": {"fd": "phi((x-mu)/s)/s"},
    "vista": {"xmin": -6, "xmax": 6, "ymin": -0.05, "ymax": 1.4, "alto": 300},
    "areas": [{"f": "fd(x)", "desde": "aa", "hasta": "bb", "color": "acc", "opacidad": 0.3}],
    "curvas": [{"f": "phi(x)", "ref": True, "etiqueta": "N(0, 1)"}, {"f": "fd(x)", "etiqueta": "N(μ, σ²)"}],
    "lecturas": [{"etiqueta": r"\(P(a\le X\le b)\)", "expr": "Phi((bb-mu)/s)-Phi((aa-mu)/s)", "dec": 4}],
    "retos": [{"texto": "With μ = 0 and σ = 1, get the central 95 %.", "cond": "abs(mu)<0.05 && abs(s-1)<0.03 && abs(Phi((bb-mu)/s)-Phi((aa-mu)/s)-0.95)<0.005 && abs(aa+bb)<0.1"}],
    "explicacion": r"The maximum height is \(1/(\sigma\sqrt{2\pi})\): as it widens, it drops, because the total area must be 1. The probability between a and b is the shaded area."}

W_3d = {
    "tipo": "widget", "id": "w-3d", "titulo": "Rotating a cube in 3D (kit + three.js)",
    "objetivo": "Check that the kit loads three.js and that 3D scenes with controls can be made.",
    "html": "<div class='ctl3' style='max-width:320px'></div><div class='sc' style='width:100%;max-width:520px;height:300px;border:1px solid var(--line);border-radius:10px'></div>",
    "js": r"""kit.cargar('three').then(THREE => {
  const cont = root.querySelector('.sc'), W = cont.clientWidth || 500, H = 300;
  const r = new THREE.WebGLRenderer({antialias: true}); r.setSize(W, H); cont.appendChild(r.domElement);
  const sc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(50, W / H, 0.1, 100); cam.position.set(3, 2.5, 4); cam.lookAt(0, 0, 0);
  const cubo = new THREE.Mesh(new THREE.BoxGeometry(1.4, 1.4, 1.4), new THREE.MeshNormalMaterial()); sc.add(cubo); sc.add(new THREE.AxesHelper(2.5));
  let rx = 0, ry = 0; const dib = () => { cubo.rotation.set(rx, ry, 0); r.render(sc, cam); };
  kit.deslizador(root.querySelector('.ctl3'), {n: 'rx', min: 0, max: 6.28, step: 0.01, val: 0, etiqueta: 'rotation about x'}, v => { rx = v; dib(); });
  kit.deslizador(root.querySelector('.ctl3'), {n: 'ry', min: 0, max: 6.28, step: 0.01, val: 0, etiqueta: 'rotation about y'}, v => { ry = v; dib(); });
  dib();
}).catch(e => { root.insertAdjacentHTML('beforeend', '<p class="muted">Could not load three.js.</p>'); });"""}

t2 = {"id": "t2", "orden": 2, "titulo": "University: ODEs, statistics and 3D", "resumen": "Direction fields, phase portraits, contour lines, the normal distribution and a 3D scene.",
      "bloques": [L_log, L_fase, L_nivel, L_norm, W_3d]}

L_circ = {
    "tipo": "lab", "id": "lab-circulo", "titulo": "The unit circle: where sine and cosine come from",
    "objetivo": r"See that \(\cos\theta\) and \(\sin\theta\) are the coordinates of a point turning on a circle of radius 1, that their graphs are the shadow of that turning, and that \(\sin^2\theta+\cos^2\theta\) is always 1.",
    "prediccion": r"When the angle goes from 90° to 180°, does the cosine increase or decrease? Does it change sign?",
    "params": [{"n": "th", "min": 0, "max": 6.283, "step": 0.01, "val": 0.8, "etiqueta": r"angle \(\theta\) (radians)", "animar": True, "velocidad": 30, "dec": 2}],
    "paneles": [
        {"titulo": "Unit circle", "xmin": -1.5, "xmax": 1.5, "ymin": -1.35, "ymax": 1.35, "igual": True, "alto": 300,
         "parametricas": [{"x": "cos(t)", "y": "sin(t)", "t": [0, 6.2832], "color": "gris"}],
         "segmentos": [{"x1": "0", "y1": "0", "x2": "cos(th)", "y2": "sin(th)", "color": "ink"},
                       {"x1": "0", "y1": "0", "x2": "cos(th)", "y2": "0", "color": "acc", "ancho": 4},
                       {"x1": "cos(th)", "y1": "0", "x2": "cos(th)", "y2": "sin(th)", "color": "err", "ancho": 4}],
         "textos": [{"x": "cos(th)/2", "y": "si(sin(th)>=0, -0.13, 0.13)", "t": "cos θ", "color": "acc", "alinear": "center", "negrita": True},
                    {"x": "cos(th) + si(cos(th)>=0, 0.06, -0.06)", "y": "sin(th)/2", "t": "sen θ", "color": "err", "negrita": True},
                    {"x": "cos(th)/2 - 0.08*sin(th)", "y": "sin(th)/2 + 0.08*cos(th)", "t": "1", "color": "ink", "alinear": "center", "negrita": True}],
         "puntos": [{"x": "cos(th)", "y": "sin(th)", "color": "ink", "etiqueta": "P"}]},
        {"titulo": r"The graphs of \(\sin\theta\) and \(\cos\theta\)", "xmin": 0, "xmax": 6.4, "ymin": -1.4, "ymax": 1.4, "alto": 210, "xpi": True, "arrastrar": "th", "cursor": "th",
         "curvas": [{"f": "cos(x)", "color": "acc", "etiqueta": r"\(\cos\theta\)"}, {"f": "sin(x)", "color": "err", "etiqueta": r"\(\sin\theta\)"},
                    {"f": "sin(x)^2+cos(x)^2", "color": "ej", "discontinua": True, "etiqueta": r"\(\sin^2\theta+\cos^2\theta\)"}],
         "puntos": [{"x": "th", "y": "cos(th)", "color": "acc"}, {"x": "th", "y": "sin(th)", "color": "err"}]}],
    "lecturas": [{"etiqueta": r"\(\cos\theta\)", "expr": "cos(th)"}, {"etiqueta": r"\(\sin\theta\)", "expr": "sin(th)"},
                 {"etiqueta": r"\(\cos^2\theta+\sin^2\theta\)", "expr": "cos(th)^2+sin(th)^2"}, {"etiqueta": "in degrees", "expr": "th*180/pi", "dec": 1}],
    "retos": [{"texto": r"Find an angle with \(\sin\theta=\cos\theta\).", "cond": "abs(sin(th)-cos(th))<0.02"},
              {"texto": r"Find the angle where \(\cos\theta=-1\).", "cond": "abs(cos(th)+1)<0.001"},
              {"texto": r"Find an angle with negative sine and positive cosine.", "cond": "sin(th)<-0.05 && cos(th)>0.05"}],
    "explicacion": r"The point \(P\) turns on a circle of radius 1. Its horizontal coordinate is \(\cos\theta\) (blue) and its vertical one \(\sin\theta\) (red). The two legs and the radius form a right triangle with hypotenuse 1: that is why \(\cos^2\theta+\sin^2\theta=1\) for **any** angle, and the green line below is flat. Below, each graph is one of the coordinates as \(\theta\) advances: sine and cosine are the same rotation seen from the side and from the front."}

T_pit = {"tipo": "teorema", "id": "teo-pitagorica", "titulo": "Fundamental identity", "numero": "1",
         "idea": r"A point on the circle of radius 1 is always at distance 1 from the centre.",
         "enunciado": r"For every angle \(\theta\): \[\sin^2\theta+\cos^2\theta=1.\]",
         "demostracion": {"idea": "It is Pythagoras' theorem on the unit circle.", "pasos": [
             r"Let \(P\) be the point on the circle of radius 1 that makes an angle \(\theta\) with the x-axis. By definition, \(P=(\cos\theta,\ \sin\theta)\).",
             r"The triangle with vertices \(O\), \((\cos\theta,0)\) and \(P\) is right-angled, with legs \(|\cos\theta|\) and \(|\sin\theta|\), and its hypotenuse is the radius, 1.",
             r"Pythagoras: \(\cos^2\theta+\sin^2\theta=1^2=1\). \(\blacksquare\)"]},
         "ejemplo": r"\(\theta=30^\circ\): \(\big(\tfrac12\big)^2+\big(\tfrac{\sqrt3}{2}\big)^2=\tfrac14+\tfrac34=1\).",
         "intuicion": r"Dividing by \(\cos^2\theta\) gives another one that is also used: \(1+\tan^2\theta=\frac{1}{\cos^2\theta}\).", "usa": []}

T_dif = {"tipo": "proposicion", "id": "prop-cos-dif", "titulo": "Cosine of a difference", "numero": "2",
         "idea": "The distance between two points on the circle does not change if you rotate both by the same angle.",
         "enunciado": r"\[\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta.\]",
         "demostracion": {"idea": "Compute the same distance in two ways.", "pasos": [
             r"Take \(P=(\cos\alpha,\sin\alpha)\) and \(Q=(\cos\beta,\sin\beta)\). With the fundamental identity: \(PQ^2=(\cos\alpha-\cos\beta)^2+(\sin\alpha-\sin\beta)^2=2-2(\cos\alpha\cos\beta+\sin\alpha\sin\beta)\).",
             r"Rotate both points by an angle \(-\beta\): \(Q\) goes to \((1,0)\) and \(P\) to \((\cos(\alpha-\beta),\sin(\alpha-\beta))\). Rotating does not change distances.",
             r"Now \(PQ^2=(\cos(\alpha-\beta)-1)^2+\sin^2(\alpha-\beta)=2-2\cos(\alpha-\beta)\).",
             r"Equating the two expressions for \(PQ^2\) gives the formula. \(\blacksquare\)"]},
         "contenido": r"Replacing \(\beta\) with \(-\beta\) gives \(\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta\), and since \(\sin x=\cos(\tfrac{\pi}{2}-x)\), also \(\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta\).",
         "usa": ["teo-pitagorica"]}

T_doble = {"tipo": "corolario", "id": "cor-doble", "titulo": "Double angle", "numero": "3",
           "idea": r"It is the sum formula with both angles equal.",
           "enunciado": r"\[\sin 2x=2\sin x\cos x,\qquad \cos 2x=\cos^2x-\sin^2x=2\cos^2x-1=1-2\sin^2x.\]",
           "demostracion": {"idea": r"Set \(\alpha=\beta=x\) in the sum formulas.", "pasos": [
               r"\(\sin(x+x)=\sin x\cos x+\cos x\sin x=2\sin x\cos x\).",
               r"\(\cos(x+x)=\cos x\cos x-\sin x\sin x=\cos^2x-\sin^2x\).",
               r"Substituting \(\sin^2x=1-\cos^2x\) (or \(\cos^2x=1-\sin^2x\)) gives the other two forms. \(\blacksquare\)"]},
           "error": r"\(\sin 2x\neq2\sin x\): sine is not linear. Check it in the lab below.",
           "usa": ["prop-cos-dif", "teo-pitagorica"]}

L_doble = {
    "tipo": "lab", "id": "lab-doble", "titulo": "Checking the double angle (and the typical mistake)",
    "objetivo": r"See that \(\sin 2x\) and \(2\sin x\cos x\) are **the same curve**, and that \(2\sin x\) is a very different one.",
    "prediccion": r"Is \(\sin 2x\) the same as \(2\sin x\)?",
    "params": [{"n": "cual", "tipo": "opciones", "etiqueta": "Formula", "val": 0, "opciones": [{"etiqueta": r"\(\sin 2x\)", "valor": 0}, {"etiqueta": r"\(\cos 2x\)", "valor": 1}]},
               {"n": "x0", "min": 0, "max": 6.28, "step": 0.01, "val": 1, "etiqueta": r"\(x\)", "animar": True, "velocidad": 30, "dec": 2}],
    "defs": {"izq": "si(cual==0, sin(2*x), cos(2*x))", "der": "si(cual==0, 2*sin(x)*cos(x), cos(x)^2-sin(x)^2)", "mal": "si(cual==0, 2*sin(x), 2*cos(x))"},
    "vista": {"xmin": 0, "xmax": 6.4, "ymin": -2.3, "ymax": 2.3, "alto": 300, "xpi": True},
    "arrastrar": "x0", "cursor": "x0",
    "curvas": [{"f": "mal(x)", "ref": True, "etiqueta": r"typical mistake: \(2\sin x\) or \(2\cos x\)"}, {"f": "izq(x)", "color": "acc", "ancho": 5, "etiqueta": "left-hand side"},
               {"f": "der(x)", "color": "err", "discontinua": True, "etiqueta": "right-hand side of the formula"}],
    "puntos": [{"x": "x0", "y": "izq(x0)", "color": "acc"}, {"x": "x0", "y": "mal(x0)", "color": "gris"}],
    "lecturas": [{"etiqueta": "left-hand side", "expr": "izq(x0)"}, {"etiqueta": "right-hand side", "expr": "der(x0)"}, {"etiqueta": "typical mistake", "expr": "mal(x0)"}],
    "retos": [{"texto": r"With \(\sin 2x\), find an \(x\) between 0 and \(2\pi\), other than 0, where the typical mistake happens to be right.", "cond": "cual==0 && x0>0.1 && abs(sin(2*x0)-2*sin(x0))<0.02"}],
    "explicacion": r"The blue curve and the dashed red one coincide at every point: the formula is an identity. The grey one only coincides where \(\sin x=0\): \(2\sin x\cos x=2\sin x\) requires \(\sin x=0\) or \(\cos x=1\). Also, \(\sin 2x\) never goes above 1, while \(2\sin x\) reaches 2."}

t3 = {"id": "t3", "orden": 3, "titulo": "Trigonometry: three short proofs", "resumen": "Where sin² + cos² = 1, the difference formula and the double angle come from, with the unit circle to play with.",
      "bloques": [L_circ, T_pit, T_dif, T_doble, L_doble]}

(base / "curso.json").write_text(json.dumps(curso, ensure_ascii=False, indent=1), encoding="utf-8")
for t in (t1, t2, t3):
    (base / "temas" / f"{t['id']}.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")
(base / "visualizaciones.md").write_text("# Inventario (ejemplo)\n", encoding="utf-8")
print("ok")
