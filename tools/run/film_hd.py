#!/usr/bin/env python3
"""film_hd.py make|of <folder> [shot ...]: the HD textures seen from near, and the same frames without them. make: with the pack on, finds five
moments (fighter choice, versus screen, presentation of a round, a fight seen with its floor, the winner's pose), saves a state at each
(slots 1 to 5), then writes one picture for every picture the game makes and the sound (shot<n>/f0000.jpg, shot<n>/sound.wav; pictures at 4x are 8 MB each as PNG, so they are turned into JPEG after each shot).
of: from the states make left, the same buttons again into another folder (run it without the pack: the original textures).
Shot numbers after the folder limit it to those. The winner's pose is reached by writing the opponent's health to 1. Start it through run.sh with PSX_X_DEBUG_PAUSE=1 IR=4x. Port 4384."""
import glob, os, subprocess, sys, time
from steps import *

SCREEN, THEIRS = 0x800AE1CC, 0x800AAE72
MAKE = sys.argv[1] == 'make'
OUT = os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)

def state(op, slot):
    r = call('savestate', slot=slot, op=op)
    if not r.get('ok'): fail(f'state {op} {slot}: {r}')
    call('step', frames=2, wait=True); end = time.time() + 20
    while call('savestate_status').get('pending'):
        if time.time() > end: fail(f'state {op} {slot} never done')
        time.sleep(0.05)
def keep(slot): call('pause'); state('save', slot); call('continue')   # a state is taken at a pause, the game then goes on
def buttons(keys):
    b = NONE
    for k in filter(None, keys.split('+')): b &= ~(1 << BIT[k])
    return hex(b)
def write_one():                                              # the opponent falls at the next hit
    for k, v in enumerate((1, 0)): call('write_ram', addr=hex(THEIRS + k), val=hex(v))

# (keys, pictures) of each shot, and what is done once its state is loaded
SHOTS = {
    1: ('choice', [('', 150), ('RIGHT', 4), ('', 46)], None),       # a big portrait held still for 3 seconds, then the next one
    2: ('versus', [('', 75)], None),
    3: ('presentation', [('', 220)], None),
    4: ('floor', [('RIGHT', 30), ('CROSS', 6), ('', 24), ('SQUARE', 5), ('', 8), ('TRIANGLE', 5), ('', 26), ('DOWN', 6), ('DOWN+CIRCLE', 6), ('', 30),
                  ('LEFT', 24), ('', 10), ('RIGHT', 16), ('CIRCLE', 6), ('', 40)], None),
    # steps forward and hits again and again: the opponent has one point of health left, the first hit that lands ends the round
    5: ('winner', [x for k in ('CROSS', 'DOWN+CIRCLE', 'SQUARE', 'DOWN+CROSS', 'TRIANGLE', 'CIRCLE') for x in (('RIGHT', 14), (k, 6), ('', 16))] + [('', 500)], write_one),
}

def tap(): return call('audio_wav', path=f'{W}/logs/one.wav', tap=0, start=-1, count=1)['tap_total']
def play(n, one_by_one):
    name, runs, first_do = SHOTS[n]; folder = f'{OUT}/shot{n}'; os.makedirs(folder, exist_ok=True)
    put(1); state('load', n)
    if first_do: first_do()
    first = tap(); at = 0
    for keys, count in runs:
        call('set_input', port=1, buttons=buttons(keys), connected=1)
        if one_by_one:
            for _ in range(count):
                if not call('step', frames=1, wait=True).get('ok'): fail('no step')
                if not call('screenshot_hires', path=f'{folder}/f{at:04d}.png').get('ok'): fail('no picture')
                at += 1
        elif not call('step', frames=count, wait=True).get('ok'): fail('no step')
    return first, tap()

def to_jpeg(folder):
    pictures = sorted(glob.glob(f'{folder}/*.png')); end = time.time() + 10
    while pictures and time.time() < end and open(pictures[-1], 'rb').read()[-8:-4] != b'IEND': time.sleep(0.05)
    for k in range(0, len(pictures), 50):
        some = pictures[k:k + 50]
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '95', *some, '--out', folder], check=True, stdout=subprocess.DEVNULL)
        for p in some: os.remove(p)

if not call('pause').get('ok'): fail('no pause (PSX_X_DEBUG_PAUSE=1 is missing)')
call('continue')                                              # it is there: go on until the moments are found
if MAKE:
    reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90); press('START', after=120)
    reach('select', lambda: u16(SCREEN) == 9, keys='CROSS', limit=100); frames(150); keep(1)
    press('CROSS', after=2)
    end = frame() + 1500
    while u16(SCREEN) != 11:
        if frame() > end: fail('no versus screen')
        time.sleep(0.01)
    frames(80); keep(2)                                       # the screen number changes before the picture: measured, the versus screen shows 30 to 60 frames later
    versus = pixels(shot('versus')); end = frame() + 3000
    while same(versus, pixels(shot('look')), 0.3):            # it stays up while the arena loads, past the change of the screen number
        if frame() > end: fail('no fight')
        frames(20)
    frames(30); keep(3)
    frames(360); keep(4)
    frames(200); keep(5)
call('pause')
for n in [int(x) for x in sys.argv[3:]] or SHOTS:
    play(n, True)
    to_jpeg(f'{OUT}/shot{n}')
    a, b = play(n, False)                                       # the sound of the same buttons, without the pauses of the pictures
    r = call('audio_wav', path=f'{OUT}/shot{n}/sound.wav', tap=0, start=str(a), count=str(b - a))
    open(f'{OUT}/shot{n}/take.txt', 'w').write(f'{SHOTS[n][0]}: {sum(c for _, c in SHOTS[n][1])} pictures at 50 a second; sound {b - a} samples\n')
    say('SHOT', n, SHOTS[n][0], 'screen', u16(SCREEN), 'sound', r.get('ok'), r.get('frames'))
call('continue'); report(); say('FILM', 'MADE' if MAKE else 'ORIGINAL')
