"""Edexcel-style sketches as inline SVG for question diagrams ({"type":"svg","svg":...}).
Black lines, a grey shaded region, italic letters, not to scale but drawn from the real equation."""
import math

HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" style="width:{w}px;max-width:100%;height:auto" '
        'font-family="Times New Roman,serif" font-size="15"><rect width="100%" height="100%" fill="#fff"/>'
        '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6" fill="none" stroke="#000"/></marker></defs>')


def _t(x, y, s, it=True, anchor='middle'):
    return '<text x="%.1f" y="%.1f" text-anchor="%s"%s>%s</text>' % (x, y, anchor, ' font-style="italic"' if it else '', s)


class Frame:
    def __init__(self, xmin, xmax, ymin, ymax, W=360, H=240, pad=28):
        self.xmin, self.xmax, self.ymin, self.ymax, self.W, self.H, self.pad = xmin, xmax, ymin, ymax, W, H, pad
        self.out = [HEAD.format(W=W, H=H, w=int(W * 1.4))]

    def sx(self, x): return self.pad + (x - self.xmin) / (self.xmax - self.xmin) * (self.W - 2 * self.pad)
    def sy(self, y): return self.H - self.pad - (y - self.ymin) / (self.ymax - self.ymin) * (self.H - 2 * self.pad)

    def axes(self, xlab='x', ylab='y', origin=True):
        o = self.out
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" marker-end="url(#ar)"/>' % (self.sx(self.xmin), self.sy(0), self.W - 10, self.sy(0)))
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="10" stroke="#000" marker-end="url(#ar)"/>' % (self.sx(0), self.H - 10, self.sx(0)))
        o.append(_t(self.W - 14, self.sy(0) + 16, xlab))
        o.append(_t(self.sx(0) + 8, 18, ylab, anchor='start'))
        if origin: o.append(_t(self.sx(0) - 12, self.sy(0) + 16, 'O', False))

    def curve(self, f, a, b, n=400, width=1.6):
        pts = []
        for i in range(n + 1):
            xv = a + (b - a) * i / n
            try:
                yv = f(xv)
            except (ValueError, ZeroDivisionError, OverflowError):
                continue
            if isinstance(yv, complex) or yv != yv: continue
            if yv > self.ymax * 1.02 or yv < self.ymin * 1.02 - 0.0001: continue
            pts.append((self.sx(xv), self.sy(yv)))
        if pts:
            self.out.append('<path d="M%s" fill="none" stroke="#000" stroke-width="%s"/>' % (' L'.join('%.1f,%.1f' % p for p in pts), width))

    def shade(self, poly):
        """poly: list of (x, y) in maths coordinates"""
        self.out.insert(1, '<path d="M%s Z" fill="#bbb" stroke="none"/>' % ' L'.join('%.1f,%.1f' % (self.sx(a), self.sy(b)) for a, b in poly))

    def shade_under(self, f, a, b, n=200):
        poly = [(a, 0)] + [(a + (b - a) * i / n, max(min(f(a + (b - a) * i / n), self.ymax), self.ymin)) for i in range(n + 1)] + [(b, 0)]
        self.shade(poly)

    def vline(self, xv, y0, y1, dashed=False):
        self.out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.2"%s/>' % (
            self.sx(xv), self.sy(y0), self.sx(xv), self.sy(y1), ' stroke-dasharray="5,4"' if dashed else ''))

    def line(self, x0, y0, x1, y1, width=1.4):
        self.out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s"/>' % (
            self.sx(x0), self.sy(y0), self.sx(x1), self.sy(y1), width))

    def label(self, xv, yv, s, it=True, dx=0, dy=0, anchor='middle'):
        self.out.append(_t(self.sx(xv) + dx, self.sy(yv) + dy, s, it, anchor))

    def tick(self, xv, s):
        """a value on the x-axis, written under it"""
        self.out.append(_t(self.sx(xv), self.sy(0) + 17, s, False))

    def dot(self, xv, yv):
        self.out.append('<circle cx="%.1f" cy="%.1f" r="2.5"/>' % (self.sx(xv), self.sy(yv)))

    def svg(self):
        return '\n'.join(self.out + ['</svg>'])


def ytick(F, yv, s):
    """a value on the y-axis, written to its left"""
    F.out.append(_t(F.sx(0) - 6, F.sy(yv) + 5, s, False, 'end'))


Frame.ytick = ytick
