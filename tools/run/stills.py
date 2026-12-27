#!/usr/bin/env python3
"""stills.py <folder> <minutes>: pictures for the page: the title menu, the fighter choice, then pictures of arcade fights as they come,
one stage after another, while random moves are played. Start it through run.sh with IR=4x. Port 4384."""
import os, random, sys, time
from steps import *

SCREEN = 0x800AE1CC
OUT_ = os.path.abspath(sys.argv[1]); os.makedirs(OUT_, exist_ok=True); MINUTES = float(sys.argv[2])
rng = random.Random(5)
def take(name):
    r = call('screenshot_hires', path=f'{OUT_}/{name}.png')
    if not r.get('ok'): fail(f'no picture {name}: {r}')

reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90); take('title'); press('START', after=120)
reach('select', lambda: u16(SCREEN) == 9, keys='CROSS', limit=100); frames(100); take('select')
reach('fight', lambda: u16(SCREEN) == 8, keys='CROSS', limit=200)
end = time.time() + MINUTES * 60; fight, pictures, last, next_ = 0, 0, None, 0
while time.time() < end:
    m = u16(SCREEN)
    if m != last:
        if m == 8: fight += 1; pictures = 0; next_ = frame() + 400
        last = m
    if m == 8:
        move = rng.choice(['', 'RIGHT', 'RIGHT', 'LEFT', 'DOWN', 'UP'])
        press('+'.join(filter(None, [move, rng.choice(['SQUARE', 'TRIANGLE', 'CROSS', 'CIRCLE'])])), hold=rng.randint(4, 12), after=rng.randint(4, 20))
        if pictures < 6 and frame() > next_: take(f'fight-{fight:02d}-{pictures}'); pictures += 1; next_ = frame() + rng.randint(90, 200)
    else:
        press('START' if m == 3 else 'CROSS', after=45)
        if u16(SCREEN) == m: press('CROSS' if m == 3 else 'START', after=45)
report()
print('STILLS OK', fight, 'fights')
