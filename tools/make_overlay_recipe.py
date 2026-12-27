#!/usr/bin/env python3
"""make_overlay_recipe.py: writes aot/overlays.json from the owner's disc (ISO/). Run with python3 -I. Addresses and hashes only, no game data.
TEKKEN3.BNS has no header: the program holds 303 {sector, size} pairs at 0x80024400. Ten members are code. The match modes (5 to 8) are loaded
at 0x800B0510, the end of the program's own memory; the menus and the other parts (9, 10, 11, 0, 301, 302) at 0x800B8E78 (the game's loader,
0x80052B6C to 0x80052BAC). Both lie inside the program file, so game.toml lowers overlay_region_floor to 0x800B0510."""
import hashlib, json, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools' / 'study'))
TABLE, ENTRIES = 0x80024400, 303
PARTS = {0x800B0510: (5, 6, 7, 8), 0x800B8E78: (0, 9, 10, 11, 301, 302)}
CHECKS = (0x80052B80, 0x80052BAC)                              # the two instructions that take the load addresses

cue = next((ROOT / 'ISO').glob('*.cue'))
track = cue.parent / cue.read_text().split('"')[1]
data = track.read_bytes()
def sector(n): return data[n * 2352 + 24:n * 2352 + 24 + 2048]
def u(b, o): return struct.unpack_from('<I', b, o)[0]
def extent(lba, size): return b''.join(sector(lba + i) for i in range((size + 2047) // 2048))[:size]
def listing(lba, size):
    d, i, out = extent(lba, size), 0, {}
    while i < len(d):
        n = d[i]
        if not n: i = (i // 2048 + 1) * 2048; continue
        name = d[i + 33:i + 33 + d[i + 32]].decode('latin1').split(';')[0]
        if name not in ('\0', '\1'): out[name] = (u(d, i + 2), u(d, i + 10))
        i += n
    return out
folder = listing(*listing(u(sector(16), 158), u(sector(16), 166))['TEKKEN3'])
exe, archive = extent(*folder['SCES_012.37']), extent(*folder['TEKKEN3.BNS'])
table = [struct.unpack_from('<II', exe, 0x800 + TABLE - 0x80010000 + 8 * i) for i in range(ENTRIES)]
assert all(table[i + 1][0] == table[i][0] + (table[i][1] + 2047) // 2048 for i in range(ENTRIES - 1)), 'table changed'
assert table[-1][0] * 2048 + table[-1][1] <= len(archive) <= table[-1][0] * 2048 + table[-1][1] + 2047, 'table does not end with the archive'

extents = []
for address, members in PARTS.items():
    for i in members:
        first, size = table[i][0] * 2048, table[i][1]
        body = archive[first:first + size]
        end = max(k for k in range(0, len(body) & ~3, 4) if u(body, k) == 0x03E00008) + 8      # up to the end of the code: data follows
        extents.append(dict(file='TEKKEN3/TEKKEN3.BNS', file_offset=f'0x{first:X}', base='0x0', address='0x0', size=f'0x{end:X}',
                            sha256=hashlib.sha256(body[:end]).hexdigest(), load_addr=f'0x{address:08X}'))
profile = dict(schema='psxrecomp AOT methods v1', game_id='SCES-01237',
    _comment=['Tekken 3 PAL (SCES-01237). Written by tools/make_overlay_recipe.py, which says what each number is.'],
    disc_hashes=dict(sha256=hashlib.sha256(data).hexdigest()),
    checks=[dict(method='words', file='TEKKEN3/SCES_012.37', file_offset='0x800', base='0x80010000',
                 values={f'0x{a:08X}': f'0x{u(exe, 0x800 + a - 0x80010000):08X}' for a in CHECKS})],
    cross_image_call_roots=True,
    images=[dict(method='fixed_address_extents', allow_missing=True, extents=extents)],
    static_output='generated/overlays_static.c', expected_records=len(extents))
(ROOT / 'aot').mkdir(exist_ok=True)
(ROOT / 'aot' / 'overlays.json').write_text(json.dumps(profile, indent=1) + '\n')
print('aot/overlays.json:', len(extents), 'parts,', sum(int(e['size'], 16) for e in extents), 'bytes of code and tables')
