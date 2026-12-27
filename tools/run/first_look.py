#!/usr/bin/env python3
"""first_look.py [seconds] [seconds before the first press]: the first run of this disc (port 4384): START and CROSS in turn, a picture every few
seconds in logs/shots, and every command the game gives the CD drive, counted (logs/cd_commands.json). A copy protection check of the libcrypt kind
has to ask for the Q subchannel, command 0x11 (GetlocP): the count of that command is the answer for the scenes this run reached."""
import collections, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbg import call, frames, picture
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
LIMIT, QUIET = (float(x) for x in (sys.argv[1:] + ['240', '40'][len(sys.argv) - 1:])[:2])
for _ in range(120):
    try: call('frame'); break
    except (OSError, ValueError): time.sleep(0.5)
else: sys.exit('FAILED: the debug server never answered')
print('video:', call('vblank_rate')); t0 = time.time(); f0 = call('frame')['frame']; n = 0
seen, counts, first, lost = -1, collections.Counter(), {}, 0
def drive():
    global seen, lost
    r = call('cdrom_command_history', count=8192)
    if not r.get('ok'): return r.get('error')
    new = sorted((e for e in r['entries'] if e['seq'] > seen), key=lambda e: e['seq'])
    if new:
        lost += max(0, new[0]['seq'] - seen - 1); seen = new[-1]['seq']
    for e in new:
        k = f"{e['kind']} {e['cmd']}"; counts[k] += 1; first.setdefault(k, e['frame'])
while time.time() - t0 < LIMIT:
    before = call('frame')['frame']
    if time.time() - t0 > QUIET:
        call('set_input', port=1, buttons=hex([0xFFF7, 0xBFFF][n % 2]), connected=1); frames(6); call('set_input', port=1, buttons=hex(0xFFFF), connected=1)
    for _ in range(4): frames(25); err = drive()
    time.sleep(1); n += 1; now = call('frame')['frame']; picture(f'{W}/logs/shots/first-{n:03d}.png')
    print(f'{time.time() - t0:6.1f}s frame {now}', flush=True)
    if now == before: sys.exit(f'FAILED: the game stands still at frame {now}')
d = time.time() - t0
print(f'{(call("frame")["frame"] - f0) / d:.1f} VBlanks a second, {n} pictures; video:', call('vblank_rate'))
json.dump(dict(counts=counts, first_frame=first, entries_missed=lost, error=err), open(f'{W}/logs/cd_commands.json', 'w'), indent=1)
print('CD commands:', dict(counts), 'missed', lost, 'error', err)
stats = call('dispatch_stats'); print('unknown dispatches:', stats); print('code run by the interpreter:', call('dirty_ram_stats'))
print('audio:', call('audio_stats').get('out'))
if stats.get('miss_total') != 0: sys.exit('FAILED: code was called that nobody translated')
