#!/usr/bin/env python3
"""make_icon.py: draws this project's own icon (a fist coming at you out of a burst) into assets/psxrecomp.png and .ico,
the names the build reads. Drawn here, shape by shape: no picture of the game is used. Needs nothing but Python."""
import os, struct, zlib

N = 1024
img = [bytearray(4 * N) for _ in range(N)]

def mix(a, b, t): return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))

def fill(points, colour, to=None):
    """Fill a polygon; with `to`, shade from colour at its top to `to` at its bottom."""
    top, bottom = min(y for _, y in points), max(y for _, y in points)
    for y in range(int(top), int(bottom)):
        xs = sorted(x0 + (y + 0.5 - y0) * (x1 - x0) / (y1 - y0) for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1])
                    if (y0 <= y + 0.5) != (y1 <= y + 0.5))
        c = bytes((*(mix(colour, to, (y - top) / (bottom - top)) if to else colour), 255))
        for a, b in zip(xs[::2], xs[1::2]):
            a, b = max(0, round(a)), min(N, round(b))
            img[y][4 * a:4 * b] = c * (b - a)

def rounded(radius):
    import math
    arc = lambda cx, cy, a0: [(cx + radius * math.cos(math.radians(a0 + k * 6)), cy + radius * math.sin(math.radians(a0 + k * 6))) for k in range(16)]
    r = radius
    return arc(r, r, 180) + arc(N - r, r, 270) + arc(N - r, N - r, 0) + arc(r, N - r, 90)

def box(x0, y0, x1, y1, r, colour, to=None):
    """A rectangle with round corners."""
    import math
    arc = lambda cx, cy, a0: [(cx + r * math.cos(math.radians(a0 + k * 6)), cy + r * math.sin(math.radians(a0 + k * 6))) for k in range(16)]
    fill(arc(x0 + r, y0 + r, 180) + arc(x1 - r, y0 + r, 270) + arc(x1 - r, y1 - r, 0) + arc(x0 + r, y1 - r, 90), colour, to)

def burst(cx, cy, inner, outer, spikes, colour):
    import math
    pts = []
    for k in range(2 * spikes):
        r = (outer if k % 2 == 0 else inner) * (1.0 if k % 4 == 0 else 0.86)
        a = math.pi * k / spikes + 0.13
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    fill(pts, colour)

fill(rounded(200), (20, 74, 92), to=(8, 26, 40))
burst(512, 506, 318, 488, 14, (255, 190, 60))
burst(512, 506, 270, 392, 14, (255, 236, 160))
ink = (34, 18, 22)
box(286, 300, 742, 846, 120, ink)                                                        # the outline of the whole fist
for k in range(4):                                                                       # four knuckles
    x = 262 + 126 * k
    box(x, 214 + (26 if k in (0, 3) else 0), x + 122, 520, 58, ink)
    box(x + 18, 232 + (26 if k in (0, 3) else 0), x + 108, 500, 44, (250, 176, 128), to=(222, 122, 90))
box(306, 500, 722, 826, 104, (236, 150, 106), to=(176, 82, 68))                          # the back of the hand
box(268, 520, 650, 700, 90, ink)                                                         # the thumb across the fingers
box(286, 538, 632, 682, 72, (252, 184, 134), to=(214, 114, 84))
box(556, 572, 616, 648, 28, (255, 214, 190))                                             # its nail
box(330, 790, 694, 934, 34, ink)                                                         # the wrist band
box(348, 808, 676, 916, 22, (196, 44, 52), to=(128, 20, 40))
fill([(348, 852), (676, 852), (676, 872), (348, 872)], (255, 236, 160))

def png(size):
    k = N // size; rows = []
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            r = g = b = a = 0
            for j in range(k):
                p = img[y * k + j][4 * x * k:4 * (x + 1) * k]
                r += sum(p[0::4]); g += sum(p[1::4]); b += sum(p[2::4]); a += sum(p[3::4])
            row += bytes((r * 255 // a, g * 255 // a, b * 255 // a, a // (k * k))) if a else bytes(4)
        rows.append(bytes(row))
    def chunk(kind, data): return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(b''.join(rows), 9)) + chunk(b'IEND', b'')

assets = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
sizes = (16, 32, 64, 128, 256); parts = [png(s) for s in sizes]
with open(os.path.join(assets, 'psxrecomp.png'), 'wb') as f: f.write(parts[-1])
with open(os.path.join(assets, 'psxrecomp.ico'), 'wb') as f:
    f.write(struct.pack('<HHH', 0, 1, len(sizes))); at = 6 + 16 * len(sizes)
    for s, p in zip(sizes, parts):
        f.write(struct.pack('<BBBBHHII', s % 256, s % 256, 0, 0, 1, 32, len(p), at)); at += len(p)
    f.write(b''.join(parts))
print('assets/psxrecomp.png and .ico written')
