"""hd_count.py: what the two HD counts share. The engine's own count of textured draws that were drawn with an HD picture (applied_draws of
draw_queries), scene by scene. Not matched_draws: a draw can find its picture in the pack and still be drawn without it. An applied draw may
show the pack's index picture (no smoothing) or be HD only in a part: run the count again on the pack without its *-index.png files to know
what has colours of its own, with the pack loaded (run.sh with GAME_HD=<pack folder>), and for each scene the live uploads that the pack
does not hold. <folder>/counts.json: {scene: [applied, queries, matched]}, <folder>/missing.json, a picture of each scene. Port 4384.
  from hd_count import *; opened(folder)"""
import json, os, random
from steps import *

SCREEN = 0x800AE1CC
rng = random.Random(7); counts, missing, last, where = {}, {}, [0, 0, 0], ['']

def opened(folder, keep=False):
    """the folder of the count; keep: add to what it already holds"""
    where[0] = os.path.abspath(folder); os.makedirs(where[0], exist_ok=True)
    if keep and os.path.exists(f'{where[0]}/counts.json'):
        counts.update(json.load(open(f'{where[0]}/counts.json'))); missing.update(json.load(open(f'{where[0]}/missing.json')))

def read():
    r = call('hd_textures')
    if not r.get('ok') or not r.get('replacements') or not r.get('replacement_count'): fail(f'no HD pack is loaded: {r}')
    return [r['applied_draws'], r['draw_queries'], r['matched_draws']]

def start():
    """the count of a scene begins here"""
    last[:] = read()

def stop(name):
    now = read(); got = [now[i] - last[i] for i in range(3)]; counts[name] = got; seen = {}
    for y in range(4, 512, 16):
        for x in range(8, 1024, 32):
            for u in call('hd_uploads', x=x, y=y).get('uploads', []):
                if not u['in_pack'] and u['h'] > 1: seen[u['serial']] = [u['hash'], u['w'], u['h'], u['rect'], u['src']]
    missing[name] = list(seen.values())
    r = call('screenshot_hires', path=f'{where[0]}/{name}.png')
    if not r.get('ok'): say('no picture of', name, r)
    say(name, f'{got[0]} of {got[1]} draws with HD ({100 * got[0] / got[1]:.1f} %; {got[2]} found a picture)' if got[1] else 'no textured draw', len(seen), 'uploads not in the pack')
    json.dump(counts, open(f'{where[0]}/counts.json', 'w'), indent=1); json.dump(missing, open(f'{where[0]}/missing.json', 'w'))
    start()

def fight(seconds):
    """random moves for this long, at most as long as the screen is a fight"""
    end = frame() + int(seconds * 50)
    while frame() < end and u16(SCREEN) == 8:
        move = rng.choice(['', 'RIGHT', 'RIGHT', 'LEFT', 'DOWN', 'UP']); hit = rng.choice(['SQUARE', 'TRIANGLE', 'CROSS', 'CIRCLE'])
        press('+'.join(filter(None, [move, hit])), hold=rng.randint(4, 12), after=rng.randint(4, 30))

def state(op, slot):
    r = call('savestate', slot=slot, op=op)
    if not r.get('ok'): fail(f'state {op} {slot}: {r}')
    end = time.time() + 30
    while call('savestate_status').get('pending'):
        if time.time() > end: fail(f'state {op} {slot} never done')
        time.sleep(0.05)
