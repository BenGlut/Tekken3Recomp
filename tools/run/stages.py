#!/usr/bin/env python3
"""stages.py make <folder>: a save state at the start of a practice fight against each of the ten fighters of a fresh card, one stage each
(the stage is the opponent's). stages.py measure <folder> [n ...]: from each state, 15 s at the console's pace with random moves:
pictures a second and sound gaps. A line per stage in <folder>/stages.jsonl.
Start it through run.sh with PLAYER_VIDEO=1. Port 4384. Speed counts only on a computer doing nothing else."""
import glob, json, os, random, shutil, sys, time
from steps import *

SCREEN = 0x800AE1CC
WHAT, FOLDER = sys.argv[1], os.path.abspath(sys.argv[2]); os.makedirs(FOLDER, exist_ok=True)
rng = random.Random(3)

def state(op, slot):
    r = call('savestate', slot=slot, op=op)
    if not r.get('ok'): fail(f'state {op} {slot}: {r}')
    end = time.time() + 30
    while call('savestate_status').get('pending'):
        if time.time() > end: fail(f'state {op} {slot} never done')
        time.sleep(0.05)
def slot_file(slot):
    found = glob.glob(f'{W}/saves-test/**/*slot{slot:02d}.pst', recursive=True)      # beside it lies a .thumb, written later
    return max(found, key=os.path.getmtime) if found else fail(f'no file for slot {slot}')

def fight_on():
    move = rng.choice(['', 'RIGHT', 'RIGHT', 'LEFT', 'DOWN', 'UP'])
    hit = rng.choice(['SQUARE', 'TRIANGLE', 'CROSS', 'CIRCLE'])
    press('+'.join(filter(None, [move, hit])), hold=rng.randint(4, 12), after=rng.randint(4, 30))

if WHAT == 'make':
    reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90)
    for _ in range(5): press('DOWN', after=45)                      # PRACTICE: with one pad the menu skips VS MODE
    shot('practice'); press('START', after=150)
    reach('select', lambda: u16(SCREEN) == 9, keys='CROSS', limit=100); frames(100)
    press('CROSS', after=150); shot('opponent'); state('save', 6)
    for i in range(10):
        if i: state('load', 6); frames(30)
        for _ in range(i): press('RIGHT', after=12)
        shot(f'opponent-{i}'); press('CROSS', after=60)
        reach(f'fight-{i}', lambda: u16(SCREEN) == 8, keys='CROSS', limit=120)
        frames(350); press('CROSS', after=90); press('CROSS', after=200); shot(f'stage-{i}'); state('save', 7)   # 1P FREESTYLE, then OK: no menu left
        f = slot_file(7); shutil.copy(f, f'{FOLDER}/stage-{i}.pst'); open(f'{FOLDER}/slot-path.txt', 'w').write(os.path.relpath(f, W))
        r = call('screenshot_hires', path=f'{FOLDER}/stage-{i}.png')
        if not r.get('ok'): fail(f'no picture of stage {i}: {r}')
        say('STAGE', i, 'saved')
else:
    target = f"{W}/{open(f'{FOLDER}/slot-path.txt').read().strip()}"; os.makedirs(os.path.dirname(target), exist_ok=True)
    frames(200)
    def gaps():
        a = call('audio_stats'); o = a.get('out', {}); return o.get('underruns'), o.get('overflow_drops')
    for i in [int(x) for x in sys.argv[3:]] or range(10):
        def start():
            shutil.copy(f'{FOLDER}/stage-{i}.pst', target); state('load', 7); frames(60)
            if u16(SCREEN) != 8: fail(f'stage {i}: the state does not show a fight')
        def pace(seconds):
            f0, t0 = frame(), time.time()
            while time.time() - t0 < seconds: fight_on()
            return round((frame() - f0) / (time.time() - t0), 2)
        start(); g0 = gaps(); speed = pace(15); g1 = gaps()
        call('screenshot_hires', path=f'{FOLDER}/measured-{i}.png')            # the picture that shows the measure was a fight
        row = dict(stage=i, vblanks_per_s=speed, gaps=g1[0] - g0[0], dropped=g1[1] - g0[1], screen=u16(SCREEN))
        open(f'{FOLDER}/stages.jsonl', 'a').write(json.dumps(row) + '\n'); say('STAGE', row)
report()
say('STAGES OK')
