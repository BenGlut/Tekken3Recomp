#!/usr/bin/env python3
"""tekken3_hdpack.py - make an HD texture pack for Tekken 3 (PS1, Europe) from your own disc. Python 3, standard library only.

  tekken3_hdpack.py <disc.cue | disc.bin> --out <pack dir> [--ai [<Real-ESRGAN dir>]] [--gpu N] [--jobs N]

The launcher runs it for you: Mods page, "HD Textures (from your disc)". This is the command line version.
Every texture is made 4 times larger, with its own colours. Keep the pack on your machine: it is made from the game's artwork. This tool
contains no game data. The two passes are explained in dualpass.py (common to several ports, taken as it is, hdtool 6838abb); what is on the
disc, in tekken3_disc.py.

Files read by psxrecomp: Hashes.ini + tekken3-texture-replacements/TTTTTTTT-*.png, T = CRC-32 of the picture that the game uploads.
  T-index.png     red = palette index: one picture follows every palette (flashes, fades). Pass 1 only.
  T-PPPPPPPP.png  colours, for one palette (P = CRC-32 of the palette). It wins over T-index.

The big portraits of the fighter choice have four palettes of 64 colours, one for each strip of 64 lines. The game draws them strip by strip, and the palette that it gives for a strip cannot be told by the names above: these strips are in the engine's second
format, replacements/texupload-*.png, named with XXH3 (xxh3.py). See strips()."""
import os, struct, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tekken3_disc as t3, dualpass as d, xxh3
VERSION = 2      # raise it when the pictures change: the launcher then makes the pack again
STRIP, BLOCK = 64, 64     # lines of a strip of a big portrait, colours of its palette
PORTRAITS = {}            # (CRC-32 of the upload, palette): its texels, filled by collect()
CUT = 0xFFFFFFFF          # turns that CRC into a name the game never asks for: the picture that strips() cuts

def texels(t):
    """the palette indices of a picture, row by row"""
    return t.data if t.bits == 8 else bytes(v for b in t.data for v in (b & 15, b >> 4))

def border(a, side, depth=0):
    """the colours along one border (left, right, top, bottom), `depth` texels inside"""
    w, h, px, pal = a.w, a.h, a.px, a.pal
    if side < 2: x = min(depth, w - 1); x = x if side == 0 else w - 1 - x; return [pal[px[y * w + x]] for y in range(h)]
    y = min(depth, h - 1); y = y if side == 2 else h - 1 - y; return [pal[v] for v in px[y * w:(y + 1) * w]]

def step(p, q): return None if not p or not q else abs((p & 31) - (q & 31)) + abs((p >> 5 & 31) - (q >> 5 & 31)) + abs((p >> 10 & 31) - (q >> 10 & 31))

def joined(pieces, arts):
    """The large pictures (backgrounds) are cut into pieces that lie side by side in video memory: when two such pieces of one member touch
    there and their colours go on over the joint, both passes go on over it too (the best fit, when several could). pieces: [(tim, art)]"""
    for t, n in pieces:
        a = arts[n]; around = [None] * 4
        for side in range(4):
            best = None
            for o, m in pieces:
                touch = (o.x + o.words == t.x if side == 0 else t.x + t.words == o.x) if side < 2 else (o.y + o.h == t.y if side == 2 else t.y + t.h == o.y)
                if m == n or not touch or (o.bits != t.bits) or ((o.y, o.h) != (t.y, t.h) if side < 2 else (o.x, o.words) != (t.x, t.words)): continue
                other = arts[m]; far = side ^ 1
                steps = [v for v in map(step, border(a, side), border(other, far)) if v is not None]
                if len(steps) * 2 >= (a.h if side < 2 else a.w) and sum(steps) <= 9 * len(steps) and (best is None or sum(steps) / len(steps) < best[0]):
                    best = sum(steps) / len(steps), other, far
            if best: around[side] = [border(best[1], best[2], k) for k in range(d.REACH)]
        if any(around): a.around = around

def striped(t):
    """a big portrait: 8 bits a dot, indices under 64, and each strip of 64 lines takes its own 64 colours of the 256"""
    return (t.bits == 8 and (t.words, t.h) == (63, 252) and max(t.data) < BLOCK
            and all(any(pal[k:k + BLOCK]) for pal in t.palettes for k in range(BLOCK, 256, BLOCK)))

def collect(disc, members=None, progress=None):
    """-> (arts, sheets): see dualpass.Tool. One drawing for each picture and palette of the disc."""
    arts, known, sheets, large, lone, palettes = [], {}, {}, {}, {}, {}
    for i, stream, t in disc.pictures(progress):
        if members is not None and i not in members: continue
        if t.bits > 8: continue                        # no 16 or 24 bit picture on this disc
        mode = t.bits // 8; w, h = t.words * (16 // t.bits), t.h; crc = zlib.crc32(t.data)
        if not t.palettes: lone.setdefault(crc, (i, t)); continue
        palettes.setdefault((i, t.bits), t.palettes[0]); px = texels(t); here = []
        for pal in t.palettes:
            if not any(pal[v] for v in set(px)): continue           # nothing to see with this one
            k = w, h, px, pal
            if k not in known: known[k] = len(arts); arts.append(d.Art(*k, small=w * h < 64, flat=not (w >= 96 and h >= 128)))
            here.append(known[k])
            s = sheets.setdefault(crc, dict(w=t.words, h=h, data=t.data, put={}, index=(mode, {(0, 0, w, h): known[k]})))
            s['put'].setdefault((mode, pal), {})[0, 0, w, h] = known[k]
            if striped(t):                                         # the drawing as the game shows it, each strip in its colours
                k = w, h, bytes(v + BLOCK * (n // (w * STRIP)) for n, v in enumerate(px)), pal
                if k not in known: known[k] = len(arts); arts.append(d.Art(*k, flat=False))
                c = sheets.setdefault(crc ^ CUT, dict(w=t.words, h=h, data=t.data, put={}))
                c['put'].setdefault((mode, pal), {})[0, 0, w, h] = known[k]; PORTRAITS[crc, pal] = t.data
        if here and w >= 96 and h >= 128: large.setdefault(i, []).append((t, here[0]))
    for pieces in large.values(): joined(pieces, arts)
    # pictures whose palette comes with another one: they keep their index picture only, which follows whatever palette the game takes
    for crc, (i, t) in lone.items():
        if crc in sheets: continue
        mode = t.bits // 8; w, h = t.words * (16 // t.bits), t.h
        pal = palettes.get((i, t.bits)) or next((p for (_, bits), p in palettes.items() if bits == t.bits), None)
        if pal is None: continue
        arts.append(d.Art(w, h, texels(t), pal, small=True))
        sheets[crc] = dict(w=t.words, h=h, data=t.data, put={}, index=(mode, {(0, 0, w, h): len(arts) - 1}))
    return arts, sheets

def read(source, only, say):
    disc = t3.Disc(source)
    return collect(disc, only and {int(v) for v in only.split(',')},
                   lambda i, n: say(.1 + .02 * i / n, 'Reading the disc: %d of %d parts' % (i, n)))

def strips(folder, images):
    """the strips of the big portraits, cut from their pictures in images -> folder/replacements. Two files a strip: P8 for an opaque draw, STP8
    for a see-through one, where alpha 143 marks the dots that let what is behind show"""
    out = os.path.join(folder, 'replacements'); os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        if name.startswith('texupload-P8-') or name.startswith('texupload-STP8-'): os.remove(os.path.join(out, name))
    for (crc, pal), data in sorted(PORTRAITS.items()):
        path = os.path.join(folder, images, '%08x-%08x.png' % (crc ^ CUT, zlib.crc32(struct.pack('<256H', *pal))))
        if not os.path.isfile(path): continue
        W, H, channels, big = d.read_png(path); w, h, scale = W // 4, H // 4, 4; source = xxh3.xxh3_64(data)
        for top in range(0, h, STRIP):
            lines = min(STRIP, h - top); colours = pal[BLOCK * (top // STRIP):][:BLOCK]; key = xxh3.xxh3_64(struct.pack('<%dH' % BLOCK, *colours))
            plain = bytearray(big[top * scale * W * 4:(top + lines) * scale * W * 4]); through = bytearray(plain)
            for y in range(lines * scale):
                for x in range(W):
                    n = y * W + x; a = plain[4 * n + 3]
                    if not a: continue
                    stp = a < 192 or colours[data[(top + y // scale) * w + x // scale]] >> 15
                    plain[4 * n + 3] = 255; through[4 * n + 3] = 143 if stp else 255
            for kind, rgba in (('P8', plain), ('STP8', through)):
                d.png(os.path.join(out, 'texupload-%s-%016X-%016X-%dx%d-0-%d-%dx%d-P0-%d.png'
                                   % (kind, source, key, w // 2, h, top, w, lines, BLOCK - 1)), W, lines * scale, bytes(rgba))
        os.remove(path)

def install():
    """dualpass writes Hashes.ini last, to say that a pack is whole: the strips are made just before"""
    write = d.write_ini
    def write_ini(tool, folder, *more):
        strips(folder, tool.images); write(tool, folder, *more)
    d.write_ini = write_ini

if __name__ == '__main__':
    install()
    d.run(d.Tool('Tekken 3', 'tekken3_hdpack.py', VERSION, 'tekken3-texture-replacements', read, __doc__, few=4000,
                 only=('--members', 'only these members of TEKKEN3.BNS, for a test: 0,47')))
