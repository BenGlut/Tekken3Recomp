#!/usr/bin/env python3
"""route_options.py: from power-on to the option menu and its game option page (port 4384), to see what they offer (a language?)."""
from steps import *

SCREEN = 0x800AE1CC
reach('film', lambda: u16(SCREEN) == 3, keys='START', limit=200)
reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=60); frames(90)
press('UP', after=60); shot('menu-option')
press('START', after=200); say('screen', u16(SCREEN)); shot('option')
press('START', after=100); shot('game-option')
press('CROSS', after=100); shot('game-option-cross')
report()
