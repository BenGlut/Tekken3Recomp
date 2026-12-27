#!/usr/bin/env python3
"""hd_coverage.py <folder> game|arenas: the HD count (see hd_count.py). Two starts of the game, the same folder:
game   the start and its intro, the title menu, then the arcade game: fighter choice, versus screen, 30 s of the first fight
arenas the options screen, then 12 s on each of the ten arenas, in practice mode (the arena is the opponent's)
Start it through run.sh with GAME_HD=<pack folder>."""
import sys
from hd_count import *

PART = sys.argv[2]; opened(sys.argv[1], keep=PART == 'arenas'); start()
if PART == 'game':
    frames(1500); stop('start-and-intro')
    reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(120); stop('title-menu')
    press('START', after=120)
    reach('select', lambda: u16(SCREEN) == 9, keys='CROSS', limit=100); frames(150); stop('fighter-choice')
    reach('versus', lambda: u16(SCREEN) == 11, keys='CROSS', limit=100); frames(60); stop('versus')
    reach('fight', lambda: u16(SCREEN) == 8, keys='CROSS', limit=200); start(); fight(30); stop('arcade-fight')
else:
    reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90)
    press('UP', after=60); start(); press('START', after=200); stop('options')
    press('UP', after=60); press('CROSS', after=150)                # the last line, EXIT
    reach('menu-again', lambda: u16(SCREEN) == 4, keys='CROSS', limit=20); frames(90)
    for _ in range(6): press('DOWN', after=45)                      # from OPTION: ARCADE, then five down to PRACTICE
    shot('practice'); start(); press('START', after=150)
    reach('select', lambda: u16(SCREEN) == 9, keys='CROSS', limit=100); frames(100)
    press('CROSS', after=150); state('save', 6)
    for i in range(10):
        state('load', 6); frames(30)
        for _ in range(i): press('RIGHT', after=12)
        press('CROSS', after=60)
        reach(f'fight-{i}', lambda: u16(SCREEN) == 8, keys='CROSS', limit=120)
        frames(350); press('CROSS', after=90); press('CROSS', after=200); start(); fight(12); stop(f'arena-{i}')
report(); say('HD COVERAGE OK', PART)
