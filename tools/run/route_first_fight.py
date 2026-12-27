#!/usr/bin/env python3
"""route_first_fight.py: from power-on to a first fight, waiting on the game's memory (port 4384). A picture of the title and of the fight.
The game keeps the number of the running screen at SCREEN (u16; the program switches on it at 0x80028C64); every change is printed.
Every command given to the CD drive is counted on the way: a libcrypt check has to read the Q subchannel, command 0x11 (GetlocP)."""
import collections
import time
from steps import *

SCREEN = 0x800AE1CC
FILM, MENU, SELECT, FIGHT = 3, 4, 9, 8       # as seen in a run; 3 covers the opening film and the title
seen, counts, lost, last, history = -1, collections.Counter(), 0, None, True

def drive():
    global seen, lost, history
    r = call('cdrom_command_history', count=8192)
    if not r.get('ok'):                                    # a player's build keeps no history: the commands are then not counted
        history = False; return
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

def sound():
    a = call('audio_stats'); host = next(t for t in a['taps'] if t['name'] == 'host')
    return host['frames'], host['audible'], a['out']['underruns'], a['out']['overflow_drops']

def window(name, seconds):
    mode_of(f'{name} window start'); h0 = sound(); f0, t0 = frame(), time.time()
    while time.time() - t0 < seconds:
        time.sleep(1); screen()
    f1, t1 = frame(), time.time(); h1 = sound(); mode_of(f'{name} window end')
    d = t1 - t0
    say(f'{name} speed: {f1 - f0} VBlanks in {d:.1f} s = {(f1 - f0) / d:.2f} a second')
    say(f'{name} sound host line: {(h1[0] - h0[0]) / 44100:.1f} s of samples in {d:.1f} s, audible {h1[1] - h0[1]}, '
        f'gaps {h1[2] - h0[2]}, dropped {h1[3] - h0[3]} samples')

say('video', call('vblank_rate').get('video_standard'))
# START leaves the film for the menu and chooses there; CROSS does nothing on the title.
end = time.time() + 90                                     # the film starts by itself; a START here could open the menu at once
while screen() != FILM:
    if time.time() > end: fail('the film never came')
    frames(20)
frames(100); window('film', 30)
reach('menu', lambda: screen() == MENU, keys='START', limit=60); frames(90); mode_of('menu'); shot('menu-settled')
reach('select', lambda: screen() == SELECT, keys='START', limit=60); frames(60); mode_of('select')
reach('fight', lambda: screen() == FIGHT, keys='CROSS', limit=200); mode_of('fight')
for k in range(1, 5):
    frames(150); screen(); shot(f'fight-{k}')

window('fight', 70)
if history: say('CD commands executed', dict(counts), 'missed', lost, 'GetlocP', sum(n for c, n in counts.items() if int(c, 0) == 0x11))
else: say('CD commands not counted: this build keeps no history')
report()
