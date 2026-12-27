#!/usr/bin/env python3
"""route_first_fight.py: from power-on to a first fight, waiting on the game's memory (port 4384). A picture of the title and of the fight.
The game keeps the number of the running screen at SCREEN (u16; the program switches on it at 0x80028C64); every change is printed.
Every command given to the CD drive is counted on the way: a libcrypt check has to read the Q subchannel, command 0x11 (GetlocP)."""
import collections
from steps import *

SCREEN = 0x800AE1CC
TITLE, FIGHT, SELECT = 3, 8, 10
seen, counts, lost, last = -1, collections.Counter(), 0, None

def drive():
    global seen, lost
    r = call('cdrom_command_history', count=8192)
    if not r.get('ok'): fail(f"no CD command history: {r.get('error')}")
    new = sorted((e for e in r['entries'] if e['seq'] > seen), key=lambda e: e['seq'])
    if new:
        lost += max(0, new[0]['seq'] - seen - 1); seen = new[-1]['seq']
    for e in new:
        if e['kind'] == 'exec': counts[str(e['cmd'])] += 1

def screen():
    global last
    drive(); m = u16(SCREEN)
    if m != last: say('screen', m); last = m
    return m

def mode_of(name):
    g = call('gpu_state'); st = int(g.get('gpustat', '0'), 16)
    say(name, 'picture', g.get('width'), 'x', g.get('height'), 'interlace', st >> 22 & 1, 'tall', st >> 19 & 1, '24 bits', g.get('depth24'))

say('video', call('vblank_rate').get('video_standard'))
reach('title', lambda: screen() == TITLE, keys='START', limit=200); mode_of('title')
reach('select', lambda: screen() == SELECT, keys='CROSS', limit=120); mode_of('select')
reach('fight', lambda: screen() == FIGHT, keys='CROSS', limit=200); mode_of('fight')
for k in range(1, 5):
    frames(150); screen(); shot(f'fight-{k}')
say('CD commands executed', dict(counts), 'missed', lost, 'GetlocP', sum(n for c, n in counts.items() if int(c, 0) == 0x11))
report()
