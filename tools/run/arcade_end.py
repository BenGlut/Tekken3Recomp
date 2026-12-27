#!/usr/bin/env python3
"""arcade_end.py [minutes] [n ...]: does the arcade game reach its end? One arcade game for each fighter n of the choice (0 = the first;
none given: the first), every fight won by writing the two health values into the game's memory (the player's kept full, the opponent's
at 1), then the ending left to play and the title menu looked at, where new modes show up. It says what the game showed, not that a
person can win. Runs faster than the console (turbo). Pictures in logs/arcade, a line at every change of screen. Port 4384."""
import os, random, shutil, sys
from steps import *

SCREEN, MINE, THEIRS, FULL = 0x800AE1CC, 0x800A95E6, 0x800AAE72, 130
MINUTES = float(sys.argv[1]) if len(sys.argv) > 1 else 25
DIR = f'{W}/logs/arcade'; shutil.rmtree(DIR, ignore_errors=True); os.makedirs(DIR)
rng = random.Random(4); n = 0

def look(tag):
    global n; n += 1; p = f'{DIR}/{n:04d}-{tag}.png'
    r = call('screenshot_file', path=p)
    end = time.time() + 2
    while r.get('ok') and time.time() < end and not (os.path.exists(p) and open(p, 'rb').read()[-8:-4] == b'IEND'): time.sleep(0.02)
    return p if os.path.exists(p) else None
def write(a, v):
    for k, b in enumerate((v & 255, v >> 8)):
        if not call('write_ram', addr=hex(a + k), val=hex(b)).get('ok'): fail('no write')

FIGHTERS = [int(x) for x in sys.argv[2:]] or [0]
def arcade(i):
    """one arcade game, from the title menu (ARCADE chosen) back to it: True when the ending was passed"""
    press('START', after=120)
    reach('select', lambda: u16(SCREEN) == 9, keys='CROSS', limit=100); frames(60)
    for _ in range(i): press('RIGHT', after=12)
    look(f'choice-{i}'); press('CROSS', after=60)
    start = time.time(); last = None; old = None; since = frame(); pressed = frame(); k = 0; screens = []; fights = 0
    while time.time() - start < MINUTES * 60:
        m = u16(SCREEN)
        if m != last:
            say('SCREEN', m); screens.append(m); since = frame(); last = m
            if m == 8: fights += 1
            frames(30); look(f'f{i}-s{m}')
            if fights >= 6 and m in (3, 4): say('fighter', i, 'fights', fights, 'screens', screens); return True
        if m == 8:
            a, b = u16(MINE), u16(THEIRS)
            if 0 < a <= FULL: write(MINE, FULL)
            if 1 < b <= FULL: write(THEIRS, 1)
            press('+'.join(filter(None, [rng.choice(['RIGHT', 'RIGHT', '']), rng.choice(['SQUARE', 'TRIANGLE', 'CROSS', 'CIRCLE'])])), hold=6, after=14)
            if frame() - since > 4000: look(f'f{i}-long'); since = frame()
        else:
            frames(150); new = pixels(look(f'f{i}-s{m}'))
            waiting = same(old, new, 0.01); old = new
            # a picture that waits is answered at once; a moving one (a film, the credits) is left to play for up to two minutes of game
            if (waiting and frame() - pressed > 250) or frame() - pressed > 6000:
                press('CROSS' if k % 3 else 'START', after=60); k += 1; pressed = frame()
    say('fighter', i, 'did not end: fights', fights, 'screens', screens); return False

call('turbo', enabled=1)
reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90)
done = []
for i in FIGHTERS:
    if not arcade(i): break
    done.append(i)
    frames(200)
    if u16(SCREEN) != 4: reach('menu-again', lambda: u16(SCREEN) == 4, keys='START', limit=100)
    frames(90)
    for j in range(11): look(f'after{i}-menu{j:02d}'); press('DOWN', after=45)     # a mode that just opened shows here
    for _ in range(11): press('UP', after=45)
    say('ARCADE END REACHED for fighter', i)
report(); say('ARCADE', len(done), 'of', len(FIGHTERS), 'ended', done)
