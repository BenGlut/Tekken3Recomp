#!/usr/bin/env python3
"""film.py <folder> [of=<take>]: 30 seconds of an arcade fight, one picture for every picture the game makes (f0000.png and up), its
sound (sound.wav) and take.txt. The fight is played from a save state picture by picture, then again from that state at a stretch for
the sound; both plays must end on the same picture. of=<take>: no new save state, the one the last take left (slot 4), so the same
fight again, for example at another resolution. Start it through run.sh with PSX_X_DEBUG_PAUSE=1 (the step commands); IR=4x draws at
four times the console's resolution, and then a third play at normal speed measures speed, sound gaps and memory. Port 4384."""
import os, random, struct, subprocess, sys, time
from steps import *

SCREEN = 0x800AE1CC
SECONDS = 30; NEED = SECONDS * 50
OUT = os.path.abspath(sys.argv[1]); os.makedirs(f'{OUT}/frames', exist_ok=True)
IR = os.environ.get('IR', ''); SHOT = 'screenshot_hires' if IR else 'screenshot_file'
OF = any(a.startswith('of=') for a in sys.argv[2:])

reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90); press('START', after=120)
reach('fight', lambda: u16(SCREEN) == 8, keys='CROSS', limit=200)
if not OF: frames(250)                                         # past the introduction of the round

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

def play(runs, one_by_one):
    """The fight from the save state: the buttons of `runs`, picture by picture (kept) or at a stretch. Returns the sound's first and last sample."""
    put(1); state('load'); first = tap(); at = 0
    for b, n in runs:
        call('set_input', port=1, buttons=b, connected=1)
        if one_by_one:
            for _ in range(n):
                if not call('step', frames=1, wait=True).get('ok'): fail('no step')
                if not call(SHOT, path=f'{OUT}/frames/f{at:04d}.png').get('ok'): fail('no picture')
                at += 1
        elif not call('step', frames=n, wait=True).get('ok'): fail('no step')
    return first, tap()

def tap(): return call('audio_wav', path=f'{W}/logs/one.wav', tap=0, start=-1, count=1)['tap_total']

def measure(runs):
    """The same fight at normal speed, the game running by itself: pictures a second, sound gaps, memory."""
    def gaps(): return call('audio_stats').get('out', {}).get('underruns')
    pid = subprocess.run(['lsof', '-nP', '-iTCP:4384', '-sTCP:LISTEN', '-t'], capture_output=True, text=True).stdout.split()[0]
    def rss(): return int(subprocess.run(['ps', '-o', 'rss=', '-p', pid], capture_output=True, text=True).stdout or 0) // 1024
    put(1); state('load'); call('continue'); f0, t0, g0, most = frame(), time.time(), gaps(), rss()
    at = f0
    for b, n in runs:
        call('set_input', port=1, buttons=b, connected=1); at += n
        while frame() < at: time.sleep(0.005)
        most = max(most, rss())
    f1, t1 = frame(), time.time()
    return f'at normal speed: {f1 - f0} VBlanks in {t1 - t0:.1f} s = {(f1 - f0) / (t1 - t0):.2f} a second, {gaps() - g0} sound gaps, memory {most} MB at most'

r = call('pause')
if not r.get('ok'): fail(f'no pause (PSX_X_DEBUG_PAUSE=1 is missing): {r}')
if not OF: state('save')
runs, pictures = [], 0
for keys, n in plan():
    n = min(n, NEED - pictures)
    if n <= 0: break
    runs.append((hex(buttons(keys)), n)); pictures += n
state('load'); call('step', frames=100, wait=True)             # the first load in a run of the program does not replay the same
play(runs, True)
end_screen = u16(SCREEN)
first, last = play(runs, False)
if not call(SHOT, path=f'{OUT}/again.png').get('ok'): fail('no picture')
same_end = open(f'{OUT}/again.png', 'rb').read() == open(f'{OUT}/frames/f{pictures - 1:04d}.png', 'rb').read()
second_screen = u16(SCREEN)
r = call('audio_wav', path=f'{OUT}/sound.wav', tap=0, start=str(first), count=str(last - first))
if not r.get('ok'): fail(f'no sound: {r}')
speed = measure(runs) if IR else 'not measured here'
call('continue')
miss = call('dispatch_stats').get('miss_total')
w, h = struct.unpack('>II', open(f'{OUT}/frames/f0000.png', 'rb').read()[16:24])
open(f'{OUT}/take.txt', 'w').write(f'''Tekken 3 (Europe, Australia) on macOS
pictures: frames/f0000.png to f{pictures - 1:04d}.png, {pictures}, every picture of the game, 50 a second (49.99 on a console), {w}x{h}, internal resolution {IR or "native"}
sound: sound.wav, 44100 Hz stereo, {last - first} samples ({(last - first) / 44100:.2f} s), the same buttons played again from the same save state
the second play {"ends on the same picture, byte for byte" if same_end else "DOES NOT END on the same picture"}
an arcade fight, screen {end_screen} at its end (8 = fight), second play {second_screen}; played by a script, not a person
speed: {speed}
unknown dispatches: {miss}
''')
print(open(f'{OUT}/take.txt').read())
if miss != 0: fail('code was called that nobody translated')
if not same_end: fail('the sound is not of the same play')
print('FILM OK')
