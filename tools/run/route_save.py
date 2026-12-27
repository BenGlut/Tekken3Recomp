#!/usr/bin/env python3
"""route_save.py save|load: the memory card across two starts of the game (port 4384).
save: OPTION > GAME OPTION, moves ROUND TIME one step, then MEMORY CARD > SAVE. load, in a new start: looks at GAME OPTION,
MEMORY CARD > LOAD, looks at GAME OPTION again. The proof is on the pictures: ROUND TIME before the save, before and after the load."""
import sys
from steps import *

SCREEN = 0x800AE1CC
SAVE = sys.argv[1] == 'save'

def go(key, times=1, after=30):
    for _ in range(times): press(key, after=after)

reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90)
go('UP', after=60); press('START', after=200); say('screen', u16(SCREEN))
press('START', after=150); shot('game-option')
if SAVE:
    go('DOWN', 2); go('RIGHT'); frames(30); shot('game-option-changed'); go('DOWN', 7)
else:
    go('DOWN', 9)
press('CROSS', after=150); shot('option-menu')
go('DOWN', 4); shot('card-line'); press('CROSS', after=200); shot('card-page')
if not SAVE: go('DOWN')
press('CROSS', after=120); shot('card-asks')
press('START', after=60); shot('card-works-1'); frames(300); shot('card-works-2'); frames(600); say('screen', u16(SCREEN)); shot('card-done')
if not SAVE:
    press('TRIANGLE', after=60); shot('card-after-load')           # puts the message away
    go('DOWN', 2); press('CROSS', after=150); shot('option-menu-again')
    go('UP', 4); press('CROSS', after=150); shot('game-option-after-load')
report()
