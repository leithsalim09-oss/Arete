"""Draws the screen lettering of the emulator dot by dot (pip install fonttools brotli).

python3 dotfont.py ../../cg100-new/fonts
Each letter is written once as pen strokes, then drawn with a square pen on three different grids, the way the real
display does it: large (18 dots a letter), medium (10 dots) and narrow (the status bar). At font-size 24px one dot is 1px.
The proportions follow the pictures in Casio's manual; the strokes are our own, so it is a close match, not Casio's font.
"""
import sys
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

# x runs 0 to 1 across the letter. y runs 0 (line) to 1 (top): the top of a capital, or of a small letter with ':' in front.
# In small letters 't' means as tall as a capital and 'd' is the tail below the line. '*' rounds the corner off.
S = {
    'A': '0,0 0,.2 .4,1 .6,1 1,.2 1,0|.1,.3 .9,.3', 'B': '0,0 0,1 .92,1* .92,.53*|0,.53 1,.53* 1,0* 0,0', 'C': '1,.8 1,1* 0,1* 0,0* 1,0* 1,.2',
    'D': '0,0 0,1 1,1* 1,0* 0,0', 'E': '1,1 0,1 0,0 1,0|0,.53 .85,.53', 'F': '1,1 0,1 0,0|0,.5 .85,.5', 'G': '1,.8 1,1* 0,1* 0,0* 1,0* 1,.45 .55,.45',
    'H': '0,1 0,0|1,1 1,0|0,.53 1,.53', 'I': '.15,1 .85,1|.5,1 .5,0|.15,0 .85,0', 'J': '.9,1 .9,0* 0,0* 0,.25', 'K': '0,1 0,0|1,1 .1,.45|.3,.6 1,0',
    'L': '0,1 0,0 1,0', 'M': '0,0 0,1 .5,.45 1,1 1,0', 'N': '0,0 0,1 1,0 1,1', 'O': '0,0* 0,1* 1,1* 1,0* 0,0*', 'P': '0,0 0,1 1,1* 1,.45* 0,.45',
    'Q': '0,0* 0,1* 1,1* 1,0* 0,0*|.6,.25 1,-.06', 'R': '0,0 0,1 1,1* 1,.47* 0,.47|.45,.47 1,0', 'S': '1,.8 1,1* 0,1* 0,.62* 1,.42* 1,0* 0,0* 0,.18',
    'T': '0,1 1,1|.5,1 .5,0', 'U': '0,1 0,0* 1,0* 1,1', 'V': '0,1 0,.75 .5,0 1,.75 1,1', 'W': '0,1 .2,0 .5,.6 .8,0 1,1', 'X': '0,1 1,0|0,0 1,1',
    'Y': '0,1 .5,.45 1,1|.5,.45 .5,0', 'Z': '0,1 1,1 0,0 1,0',
    '0': '0,0* 0,1* 1,1* 1,0* 0,0*', '1': '.15,.84 .55,1 .55,0|.15,0 .95,0', '2': '0,.78 0,1* 1,1* 1,.6* 0,.1 0,0 1,0', '3': '0,.82 0,1* 1,1* 1,.54* .35,.54|.5,.54 1,.54* 1,0* 0,0* 0,.18',
    '4': '.72,0 .72,1 .55,1 0,.25 1,.25', '5': '.95,1 .05,1 .05,.55 .2,.62 1,.62* 1,0* 0,0* 0,.16', '6': '1,.84 1,1* 0,1* 0,0* 1,0* 1,.58* 0,.58', '7': '0,.8 0,1 1,1 1,.85 .4,.3 .4,0',
    '8': '.05,.54* .05,1* .95,1* .95,.54* .05,.54*|0,.54* 0,0* 1,0* 1,.54* 0,.54*', '9': '0,.16 0,0* 1,0* 1,1* 0,1* 0,.42* 1,.42',
    'a': ':.05,1 1,1* 1,0|1,.56 0,.56* 0,0* 1,0', 'b': ':0,t 0,0|0,1 1,1* 1,0* 0,0', 'c': ':1,.8 1,1* 0,1* 0,0* 1,0* 1,.2', 'd': ':1,t 1,0|1,1 0,1* 0,0* 1,0',
    'e': ':0,.5 1,.5 1,1* 0,1* 0,0* 1,0* 1,.15', 'f': ':1,t .4,t* .4,0|0,1 .9,1', 'g': ':1,1 0,1* 0,.1* 1,.1|1,1 1,d* .05,d', 'h': ':0,t 0,0|0,1 1,1* 1,0',
    'i': ':.05,1 .5,1 .5,0|.05,0 .95,0|.5,i', 'j': ':.2,1 .8,1 .8,d* 0,d|.8,i', 'k': ':0,t 0,0|.95,1 0,.4|.35,.6 1,0', 'l': ':.3,t .3,0* .8,0', 'm': ':0,0 0,1 1,1* 1,0|.5,1 .5,0',
    'n': ':0,0 0,1 1,1* 1,0', 'o': ':0,0* 0,1* 1,1* 1,0* 0,0*', 'p': ':0,d 0,1 1,1* 1,0* 0,0', 'q': ':1,d 1,1 0,1* 0,0* 1,0', 'r': ':.1,0 .1,1|.1,.75 .4,1 1,1',
    's': ':1,.85 1,1* 0,1* 0,.5* 1,.5* 1,0* 0,0* 0,.15', 't': ':.4,h .4,0* .95,0|0,1 .95,1', 'u': ':0,1 0,0* 1,0|1,1 1,0', 'v': ':0,1 .5,0 1,1', 'w': ':0,1 .25,0 .5,.7 .75,0 1,1',
    'x': ':0,1 1,0|0,0 1,1', 'y': ':0,1 .5,.1|1,1 .4,d .1,d', 'z': ':0,1 1,1 0,0 1,0',
    '.': '.4,0', ',': '.5,0 .3,-.16', ':': '.45,.08|.45,.62', ';': '.5,.08 .3,-.1|.5,.62', '!': '.45,1 .45,.35|.45,0', '?': '0,.8 0,1* 1,1* 1,.55* .5,.4 .5,.3|.5,0', "'": '.45,1 .45,.75',
    '′': '.5,1 .35,.72', '″': '.3,1 .15,.72|.8,1 .65,.72', '"': '.2,1 .2,.75|.75,1 .75,.75', '(': '.75,1.08 .35,.75 .35,.15 .75,-.18', ')': '.25,1.08 .65,.75 .65,.15 .25,-.18',
    '[': '.8,1.08 .3,1.08 .3,-.15 .8,-.15', ']': '.2,1.08 .7,1.08 .7,-.15 .2,-.15', '{': '.85,1.08 .45,1.08* .45,.46 .15,.46 .45,.46 .45,-.15* .85,-.15', '}': '.15,1.08 .55,1.08* .55,.46 .85,.46 .55,.46 .55,-.15* .15,-.15',
    '<': '.95,.88 .05,.46 .95,.04', '>': '.05,.88 .95,.46 .05,.04', '≤': '.95,1 .05,.62 .95,.26|0,0 1,0', '≥': '.05,1 .95,.62 .05,.26|0,0 1,0', '›': '.05,.8 .95,.44 .05,.08', '‹': '.9,.88 .25,.46 .9,.04',
    '=': '-0,.64 1,.64|0,.3 1,.3', '≠': '0,.64 1,.64|0,.3 1,.3|.25,.05 .75,.9', '≈': '0,.62 .25,.75 .7,.6 1,.72|0,.28 .25,.4 .7,.25 1,.38', '+': '0,.46 1,.46|.5,.88 .5,.04', '-': '.1,.46 .9,.46', '−': '.1,.46 .9,.46',
    '±': '0,.6 1,.6|.5,.95 .5,.25|0,0 1,0', '×': '.05,.85 .95,.08|.05,.08 .95,.85', '÷': '0,.46 1,.46|.5,.88|.5,.04', '/': '.05,-.08 .95,1.05', '\\': '.05,1.05 .95,-.08', '_': '0,-.12 1,-.12', '|': '.5,1.08 .5,-.15',
    '%': '0,0 1,1|0,1 .2,1 .2,.8 0,.8 0,1|.8,.2 1,.2 1,0 .8,0 .8,.2', '*': '.5,.95 .5,.4|.1,.85 .9,.5|.1,.5 .9,.85', '#': '.25,0 .35,1|.7,0 .8,1|0,.68 1,.68|0,.32 1,.32', '&': '1,0 .15,.75* .3,1* .7,1* .7,.75 0,.4* 0,0* .6,0 1,.4',
    '^': '.1,.7 .5,1 .9,.7', '~': '0,.45 .25,.62 .7,.4 1,.55', '°': '.05,1 .7,1 .7,.6 .05,.6 .05,1', '·': '.45,.46', '•': '.45,.46', '$': '1,.8 0,.9* 0,.55* 1,.45* 1,.1* 0,.15|.5,1.08 .5,-.08', '£': '1,.85 .9,1* .35,1* .35,0|0,0 1,0|.1,.5 .8,.5',
    '…': '0,0|.45,0|.95,0', '⋯': '0,.46|.45,.46|.95,.46', '→': '0,.46 1,.46|.55,.88 1,.46 .55,.04', '←': '0,.46 1,.46|.45,.88 0,.46 .45,.04', '↑': '.5,0 .5,1|0,.6 .5,1 1,.6', '↓': '.5,0 .5,1|0,.4 .5,0 1,.4', '↔': '0,.46 1,.46|.25,.76 0,.46 .25,.16|.75,.76 1,.46 .75,.16', 'Å': '0,0 .1,.25 .45,.72 .55,.72 .9,.25 1,0|.15,.22 .85,.22|.5,1.02',
    '∠': '1,1 0,0 1,0', '√': '0,.45 .15,.55 .35,0 .6,1 1,1', 'π': ':0,1 1,1|.25,1 .2,0|.75,1 .75,0* 1,0', 'σ': ':1,1 0,1* 0,0* .85,0* .85,.8* .6,1', 'θ': '.05,0* .05,1* .95,1* .95,0* .05,0*|.05,.5 .95,.5', 'μ': ':0,1 0,d|0,0* 1,0|1,1 1,0',
    'λ': ':0,t .3,t 1,0|.55,.75 0,0', 'χ': ':0,1 .2,1 .8,d 1,d|1,1 0,d', 'β': ':0,d 0,t .85,t* .85,.75* .3,.75|.4,.75 1,.75* 1,0* 0,0', 'ρ': ':0,d 0,1* 1,1* 1,0* 0,0', 'Σ': '1,.85 1,1 0,1 .55,.5 0,0 1,0 1,.15', 'Δ': '0,0 .5,1 1,0 0,0', '∫': '1,1 .5,1* .5,0* 0,0',
    '□': '0,0 0,1 1,1 1,0 0,0', '▲': '0,.2 .5,.8 1,.2 0,.2|.2,.3 .8,.3|.35,.5 .65,.5', '▼': '0,.8 .5,.2 1,.8 0,.8|.2,.7 .8,.7|.35,.5 .65,.5', '⌟': '1,.6 1,0 .3,0',
}
RAISED = {'²': '2', '³': '3', '¹': '1', '⁴': '4', '⁵': '5', '⁶': '6', '⁻': '-', 'ˣ': 'x', 'ʳ': 'r', 'ᵍ': 'g', 'ᵇ': 'b'}
LOWERED = {'₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6', '₊': '+', 'ₙ': 'n'}
NARROW = {'↔': 1.7, 'w': 1.25, 'i': .75, 'l': .75, '.': .5, ',': .5, ':': .5, ';': .5, '!': .5, "'": .5, '′': .5, '|': .5, '(': .6, ')': .6, '[': .6, ']': .6, '·': .5, '•': .5, 'I': .8, 'j': .8, 'r': .9, 't': .9, 'f': .9, '1': .9}
# the curly letters used for the variables x, y and r, in fonts of their own
CURLY = {
    'x': ':0,.92 .2,1 .35,.95 .62,.05 .8,0 1,.12|0,.02 .2,.1 .8,.9 1,.95',
    'y': ':0,.9 .3,1 .35,.95 .35,.15 .6,.1|.3,1 .45,.9 .45,.15|1,1 .9,.4 .5,d .1,d|.92,1 .82,.4 .45,d',
    'r': ':0,1 .3,1 .3,0|.4,1 .4,0|.05,0 .7,0|.4,.65 .65,1 1,.95 1,.8',
}


class Grid:
    def __init__(self, w, cap, xh, pen, step, cut, top=19):  # top: dots above the line in a row of 24
        self.w, self.cap, self.xh, self.pen, self.step, self.cut, self.top = w, cap, xh, pen, step, cut, top

    def dots(self, spec, w=None, cap=None, xh=None, up=0, pen=None):
        w, cap, xh, p = w or self.w, cap or self.cap, xh or self.xh, pen or self.pen
        small = spec[0] == ':' and len(spec) > 1
        top = (xh if small else cap) - p
        levels = {'t': cap - p, 'd': -max(3, round(cap * .23)), 'h': min(cap - p, round(top * 1.4)), 'i': cap - p}
        out = set()
        for stroke in spec[1 if small else 0:].split('|'):
            pts = []
            for q in stroke.split():
                x, y = q.rstrip('*').split(',')
                pts.append((round(float(x) * (w - p)), levels[y] if y in levels else round(float(y) * top), q.endswith('*')))
            loop = len(pts) > 2 and pts[0][:2] == pts[-1][:2] and pts[0][2]
            path = []
            for i, (x, y, soft) in enumerate(pts):
                a = pts[i - 1] if i else pts[-2] if loop else None
                b = pts[i + 1] if i + 1 < len(pts) else pts[1] if loop else None
                if not (soft and a and b):
                    path.append((x, y))
                    continue
                for n in (a, b):
                    far = max(abs(n[0] - x), abs(n[1] - y))
                    k = min(self.cut, far // 2) / far if far else 0
                    path.append((round(x + (n[0] - x) * k), round(y + (n[1] - y) * k)))
            if len(path) == 1:
                path *= 2
            for (x0, y0), (x1, y1) in zip(path, path[1:]):
                n = max(abs(x1 - x0), abs(y1 - y0), 1)
                for i in range(n + 1):
                    x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
                    out |= {(x + a, y + b + up) for a in range(p) for b in range(p)}
        return out


def glyphs(g, fixed, only=None):
    if only:
        return {ch: (g.dots(spec), g.step) for ch, spec in only.items()}
    out = {}
    for ch, spec in S.items():
        w = g.w if fixed else max(g.pen + 1, round(g.w * (1.34 if ch in 'mwMW' and g.w < 8 else NARROW.get(ch, 1))))
        thin = g.pen - 1 if g.pen > 2 and ch in '=−-+×÷→←≤≥≠±<>~^' else None
        out[ch] = (g.dots(spec, w=w, pen=thin), g.step if fixed else w + g.step - g.w)
        if g.pen == 1 and ch == '.':
            out[ch] = (g.dots(spec, w=2, pen=2), 4)
    small = dict(w=round(g.w * .7), cap=round(g.cap * .62), xh=round(g.xh * .7), pen=2)
    if g.cap > 15:
        small = dict(w=8, cap=12, xh=9, pen=2)
    for d, up in ((RAISED, g.cap - small['cap'] + 1), (LOWERED, -2 if g.cap > 15 else 0)):
        for ch, base in d.items():
            out[ch] = (g.dots(S[base], up=up, **small), small['w'] + 2)
    out[' '] = (set(), g.step if fixed else round(g.step * .45))
    return out


def save(name, g, fixed, folder, only=None):
    U, table = 100, glyphs(g, fixed, only)
    names = ['.notdef'] + [f'u{ord(c):04X}' for c in table]
    fb = FontBuilder(24 * U, isTTF=True)
    fb.setupGlyphOrder(names)
    fb.setupCharacterMap({ord(c): f'u{ord(c):04X}' for c in table})
    shapes, widths = {'.notdef': TTGlyphPen(None).glyph()}, {'.notdef': (g.step * U, 0)}
    for c, (dots, step) in table.items():
        pen = TTGlyphPen(None)
        side = (step - (max(x for x, _ in dots) + 1)) // 2 if fixed and dots else 0
        side = max(0, (g.step - g.w) // 2) if fixed else 1
        # rows of dots, joined into the tallest blocks that fit so that no seams show
        left = set(dots)
        while left:
            x, y = min(left, key=lambda d: (d[1], d[0]))
            w = h = 1
            while (x + w, y) in left:
                w += 1
            while all((x + i, y + h) in left for i in range(w)):
                h += 1
            left -= {(x + i, y + j) for i in range(w) for j in range(h)}
            a, b, c1, d = (x + side) * U, y * U, (x + side + w) * U, (y + h) * U
            for i, q in enumerate([(a, b), (a, d), (c1, d), (c1, b)]):
                (pen.lineTo if i else pen.moveTo)(q)
            pen.closePath()
        n = f'u{ord(c):04X}'
        shapes[n], widths[n] = pen.glyph(), (step * U, 0)
    fb.setupGlyf(shapes)
    fb.setupHorizontalMetrics({n: (w, getattr(shapes[n], 'xMin', 0) or 0) for n, (w, _) in widths.items()})
    fb.setupHorizontalHeader(ascent=g.top * U, descent=(g.top - 24) * U)
    fb.setupNameTable({'familyName': name, 'styleName': 'Regular'})
    fb.setupOS2(sTypoAscender=g.top * U, sTypoDescender=(g.top - 24) * U, usWinAscent=g.top * U, usWinDescent=(24 - g.top) * U)
    fb.setupPost()
    fb.font.flavor = 'woff2'
    fb.save(f'{folder}/{name}.woff2')


if __name__ == '__main__':
    LARGE, MEDIUM = Grid(14, 19, 14, 3, 18, 3, 21), Grid(8, 13, 9, 2, 10, 2)
    save('dots-large', LARGE, True, sys.argv[1])
    save('dots-medium', MEDIUM, False, sys.argv[1])
    save('dots-narrow', Grid(6, 12, 8, 2, 7, 1), False, sys.argv[1])
    save('dots-fine', Grid(6, 9, 6, 1, 8, 1), False, sys.argv[1])
    save('dots-large-curly', LARGE, True, sys.argv[1], CURLY)
    save('dots-medium-curly', MEDIUM, True, sys.argv[1], CURLY)
