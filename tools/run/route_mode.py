#!/usr/bin/env python3
"""route_mode.py N [2]: from power-on to the first fight of one mode of the title menu (port 4384).
N is how many times DOWN is pressed from ARCADE MODE, the line the menu starts on (negative: UP). Which mode that is shows on
the picture "chosen". Both pads press CROSS until a fight runs (screen 8); a mode that never shows screen 8 is left to its pictures.
With a second argument, 2, the second pad is plugged in from the start: the menu skips VS MODE without it (so N counts one line
more for every mode after it). On the team choice (screen 10) pad 1 moves RIGHT before each CROSS, to pick another fighter.
Fails on code nobody translated, or on CD command 0x11 (GetlocP, what a libcrypt check would ask)."""
import collections, sys, time
from steps import *

SCREEN = 0x800AE1CC
N = int(sys.argv[1]); TWO = sys.argv[2:] == ['2']
screens, counts, seen, lost = [], collections.Counter(), -1, 0

def screen():
    global seen, lost
    r = call('cdrom_command_history', count=8192)
    if not r.get('ok'): fail(f"no CD command history: {r.get('error')}")
    new = sorted((e for e in r['entries'] if e['seq'] > seen), key=lambda e: e['seq'])
    if new:
        lost += max(0, new[0]['seq'] - seen - 1); seen = new[-1]['seq']
    for e in new:
        if e['kind'] == 'exec': counts[str(e['cmd'])] += 1
    m = u16(SCREEN)
    if not screens or m != screens[-1]: screens.append(m); say('screen', m)
    return m

if TWO: put(2)
reach('film', lambda: screen() == 3, keys='START', limit=200)
reach('menu', lambda: screen() == 4, keys='START', limit=60); frames(90)
for k in range(abs(N)):
    press('DOWN' if N > 0 else 'UP', after=45)
shot('chosen'); press('START', after=150); screen(); shot('entered')
end, k = time.time() + 90, 0
while time.time() < end and screen() != 8:
    if screen() == 10: press('RIGHT', port=1, after=20)
    press('CROSS', port=1, after=40); screen()
    press('CROSS', port=2, after=40)
    k += 1
    if k % 4 == 0: shot(f'on-the-way-{k}')
fought = screen() == 8
for k in range(1, 4):
    frames(200); screen(); shot(f'there-{k}')
getloc = sum(n for c, n in counts.items() if int(c, 0) == 0x11)
say('mode', N, 'fight' if fought else 'NO screen 8', 'screens', screens, 'CD missed', lost, 'GetlocP', getloc)
report()
if getloc: fail('the game asked for the Q subchannel')
