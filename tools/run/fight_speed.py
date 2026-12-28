#!/usr/bin/env python3
"""fight_speed.py <seconds> [sample file]: a short speed test of one fight, the same each time. From power-on to a practice fight against the first
opponent (no save state: a loaded state starts with an empty texture list, a game that was played does not), then <seconds> of random moves at the
console's pace: pictures a second, sound gaps, processor time of the program's main thread, memory pressure. With a sample file, 5 more seconds
under macOS's `sample`. Start it through run.sh with PLAYER_VIDEO=1 (and REAL_SOUND=1 to count gaps). Port 4384. Speed counts only on a computer
doing nothing else."""
import json, random, subprocess, sys, time
from steps import *

SCREEN = 0x800AE1CC
SECONDS = float(sys.argv[1]); rng = random.Random(3)

def fight_on():
    move = rng.choice(['', 'RIGHT', 'RIGHT', 'LEFT', 'DOWN', 'UP'])
    hit = rng.choice(['SQUARE', 'TRIANGLE', 'CROSS', 'CIRCLE'])
    press('+'.join(filter(None, [move, hit])), hold=rng.randint(4, 12), after=rng.randint(4, 30))
def run(*cmd): return subprocess.run(cmd, capture_output=True, text=True).stdout
def main_thread(pid):                                             # ps -M: the first thread listed is the main one
    f = run('ps', '-M', pid).splitlines()[1].split()
    def seconds(t):
        s = 0
        for part in t.split(':'): s = s * 60 + float(part)
        return s
    return seconds(f[6]) + seconds(f[7])
def gaps():
    a = call('audio_stats'); o = a.get('out', {}); return o.get('underruns'), o.get('overflow_drops')

reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90)
for _ in range(5): press('DOWN', after=45)                        # PRACTICE: with one pad the menu skips VS MODE
press('START', after=150)
reach('select', lambda: u16(SCREEN) == 9, keys='CROSS', limit=100); frames(100)
press('CROSS', after=150); press('CROSS', after=60)
reach('fight', lambda: u16(SCREEN) == 8, keys='CROSS', limit=120)
frames(350); press('CROSS', after=90); press('CROSS', after=200)   # 1P FREESTYLE, then OK: no menu left
pid = run('lsof', '-nP', '-iTCP:4384', '-sTCP:LISTEN', '-t').split()[0]
g0, c0, f0, t0 = gaps(), main_thread(pid), frame(), time.time()
while time.time() - t0 < SECONDS: fight_on()
g1, c1, f1, t1 = gaps(), main_thread(pid), frame(), time.time()
if u16(SCREEN) != 8: fail('not a fight at the end')
free = run('memory_pressure', '-Q').strip().splitlines()[-1].split()[-1]
row = dict(seconds=round(t1 - t0, 1), vblanks_per_s=round((f1 - f0) / (t1 - t0), 2), gaps=g1[0] - g0[0], dropped=g1[1] - g0[1],
           main_thread_cpu_percent=round(100 * (c1 - c0) / (t1 - t0)), memory_free=free,
           memory_pressure=int(run('sysctl', '-n', 'kern.memorystatus_vm_pressure_level') or 0),
           load=run('sysctl', '-n', 'vm.loadavg').strip(), rss_mb=int(run('ps', '-o', 'rss=', '-p', pid) or 0) // 1024)
say('SPEED', json.dumps(row))
if len(sys.argv) > 2:
    s = subprocess.Popen(['sample', pid, '5', '-file', sys.argv[2]], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while s.poll() is None: fight_on()
report()
say('SPEED OK')
