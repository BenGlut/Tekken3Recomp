#!/usr/bin/env python3
"""soak.py <minutes>: a long run as a player goes, without a stop (port 4384). Arcade mode with random moves and attacks in the fights,
CROSS and START on every other screen (continue, fighter choice, VS), back into the menu when the game returns to its film.
Each minute goes to logs/soak.jsonl: the minute's speed, sound gaps, memory, fights started, unknown dispatches, CD command 0x11, and the
clock time of every gap (rule C70: it is looked up in the system's own log).
Fails at the end on unknown code, on GetlocP, or when the game stopped answering. GetlocP can only be counted on a development build (null on a player's). Speed counts only on a computer doing nothing else."""
import collections, json, random, subprocess, sys, time
from steps import *

SCREEN = 0x800AE1CC
MINUTES = float(sys.argv[1])
rng = random.Random(1); seen, getloc, fights, last_screen, screens = -1, 0, 0, None, collections.Counter()

def screen():
    global seen, getloc, fights, last_screen
    r = call('cdrom_command_history', count=8192)
    if not r.get('ok'): getloc = None                                  # a player's build keeps no history: not known, not zero
    for e in r.get('entries', []):
        if getloc is not None and e['seq'] > seen and e['kind'] == 'exec' and int(str(e['cmd']), 0) == 0x11: getloc += 1
    seen = max([seen] + [e['seq'] for e in r.get('entries', [])])
    m = u16(SCREEN)
    if m != last_screen:
        screens[m] += 1
        if m == 8: fights += 1
        last_screen = m
    return m

def gaps():
    a = call('audio_stats'); o = a.get('out', {}); h = next(t for t in a['taps'] if t['name'] == 'host')
    return o.get('underruns'), o.get('overflow_drops'), h['frames']

reach('menu', lambda: screen() == 4, keys='START', limit=200); frames(90); press('START', after=120)
reach('fight', lambda: screen() == 8, keys='CROSS', limit=200)
pid = subprocess.run(['lsof', '-nP', '-iTCP:4384', '-sTCP:LISTEN', '-t'], capture_output=True, text=True).stdout.split()[0]
start = time.time(); minute = 0; f0, t0 = frame(), time.time(); g0 = gaps(); still, before = 0, None
open(f'{W}/logs/soak.jsonl', 'w').close()
gaps_at, under = [], g0[0]
while time.time() - start < MINUTES * 60:
    u = gaps()[0]
    if u != under: gaps_at.append([time.strftime('%Y-%m-%d %H:%M:%S'), u - under]); say('GAP', gaps_at[-1]); under = u
    m = screen()
    if m == 8:
        move = rng.choice(['', 'RIGHT', 'RIGHT', 'LEFT', 'DOWN', 'UP'])
        hit = rng.choice(['SQUARE', 'TRIANGLE', 'CROSS', 'CIRCLE'])
        press('+'.join(filter(None, [move, hit])), hold=rng.randint(4, 12), after=rng.randint(4, 30))
    else:                                           # START only where CROSS does nothing: the film and the title
        press('START' if m == 3 else 'CROSS', after=45)
        if m != 8 and screen() == m: press('CROSS' if m == 3 else 'START', after=45)
    if time.time() - start >= (minute + 1) * 60:
        minute += 1; f1, t1 = frame(), time.time(); g1 = gaps()
        rss = int(subprocess.run(['ps', '-o', 'rss=', '-p', pid], capture_output=True, text=True).stdout or 0) // 1024
        new = pixels(shot(f'minute-{minute}')); still = still + 1 if same(before, new, 0.01) else 0; before = new
        row = dict(minute=minute, screen=screen(), vblanks_per_s=round((f1 - f0) / (t1 - t0), 2), gaps=g1[0] - g0[0],
                   dropped=g1[1] - g0[1], host_s=round((g1[2] - g0[2]) / 44100, 1), rss_mb=rss, fights=fights, unknown=call('dispatch_stats').get('miss_total'), getlocp=getloc, at=time.strftime('%Y-%m-%d %H:%M:%S'), gaps_at=gaps_at); gaps_at = []
        open(f'{W}/logs/soak.jsonl', 'a').write(json.dumps(row) + '\n'); say('SOAK', row)
        if still >= 2: fail('the picture did not change for three minutes')
        f0, t0, g0 = f1, t1, g1
say('screens seen', dict(screens), 'fights', fights)
if getloc: fail('CD command 0x11 was sent')
report()
say('SOAK OK')
