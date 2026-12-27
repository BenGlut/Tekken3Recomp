#!/usr/bin/env python3
"""film.py <folder>: 30 seconds of an arcade fight, one picture for every picture the game makes (f0000.png and up), its sound
(sound.wav) and take.txt. The fight is played once picture by picture with its buttons noted, then played again from the same save
state at a stretch for the sound. Start it through run.sh with PSX_X_DEBUG_PAUSE=1 (the step commands). Port 4384."""
import os, random, sys, time
from steps import *

SCREEN = 0x800AE1CC
SECONDS = 30; NEED = SECONDS * 50
OUT = os.path.abspath(sys.argv[1]); os.makedirs(f'{OUT}/frames', exist_ok=True)

reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90); press('START', after=120)
reach('fight', lambda: u16(SCREEN) == 8, keys='CROSS', limit=200)
frames(250)                                                    # past the introduction of the round

def state(op):
    r = call('savestate', slot=4, op=op)
    if not r.get('ok'): fail(f'state {op}: {r}')
    call('step', frames=2, wait=True); end = time.time() + 20
    while call('savestate_status').get('pending'):
        if time.time() > end: fail(f'state {op} never happened')
        time.sleep(0.05)

def buttons(keys):
    b = NONE
    for k in filter(None, keys.split('+')): b &= ~(1 << BIT[k])
    return b

def plan():
    """Moves of a lively fight: walk in, strings of punches and kicks, a crouch or a step back now and then."""
    rng = random.Random(3); FIGHT = ['SQUARE', 'TRIANGLE', 'CROSS', 'CIRCLE']; total = 0
    while total < NEED + 200:
        kind = rng.choice(['walk', 'string', 'string', 'string', 'low', 'throw', 'back'])
        if kind == 'walk': moves = [('RIGHT', rng.randint(20, 45))]
        elif kind == 'back': moves = [('LEFT', rng.randint(12, 24))]
        elif kind == 'low': moves = [('DOWN', 6), (f'DOWN+{rng.choice(FIGHT)}', 6), ('', rng.randint(16, 30))]
        elif kind == 'throw': moves = [('RIGHT', 14), ('SQUARE+CROSS', 6), ('', rng.randint(30, 50))]
        else:
            moves = []
            for _ in range(rng.randint(2, 4)): moves += [(rng.choice(FIGHT), 5), ('', rng.randint(5, 9))]
            moves.append(('', rng.randint(10, 24)))
        for keys, n in moves: yield keys, n; total += n

r = call('pause')
if not r.get('ok'): fail(f'no pause (PSX_X_DEBUG_PAUSE=1 is missing): {r}')
state('save')
runs, pictures = [], 0
for keys, n in plan():
    n = min(n, NEED - pictures)
    if n <= 0: break
    b = hex(buttons(keys)); call('set_input', port=1, buttons=b, connected=1); runs.append((b, n))
    for _ in range(n):
        if not call('step', frames=1, wait=True).get('ok'): fail('no step')
        if not call('screenshot_file', path=f'{OUT}/frames/f{pictures:04d}.png').get('ok'): fail('no picture')
        pictures += 1
end_screen = u16(SCREEN)

def tap(): return call('audio_wav', path=f'{W}/logs/one.wav', tap=0, start=-1, count=1)['tap_total']
state('load'); first = tap()
for b, n in runs:
    call('set_input', port=1, buttons=b, connected=1)
    if not call('step', frames=n, wait=True).get('ok'): fail('no step')
last = tap()
r = call('audio_wav', path=f'{OUT}/sound.wav', tap=0, start=str(first), count=str(last - first))
if not r.get('ok'): fail(f'no sound: {r}')
call('continue')
miss = call('dispatch_stats').get('miss_total')
open(f'{OUT}/take.txt', 'w').write(f'''Tekken 3 (Europe, Australia) on macOS
pictures: frames/f0000.png to f{pictures - 1:04d}.png, {pictures}, every picture of the game, 50 a second (49.99 on a console), 640x480
sound: sound.wav, 44100 Hz stereo, {last - first} samples ({(last - first) / 44100:.2f} s), the same buttons played again from the same save state
an arcade fight, screen {end_screen} at its end (8 = fight), second play {u16(SCREEN)}; played by a script, not a person
unknown dispatches: {miss}
''')
print(open(f'{OUT}/take.txt').read())
if miss != 0: fail('code was called that nobody translated')
print('FILM OK')
