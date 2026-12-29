/* Tekken 3 (Europe, Australia, SCES-01237): 16:9, a trusted static plugin.
 *
 * Package: mods/preloaded/packages/tekken-3.widescreen. Activation only asks for the wider picture; the engine draws the
 * scene in it. What the arenas need for that is in game.toml ([widescreen.cull]): the same tests of the game, widened by the
 * engine's margin, which is 0 at 4:3 and in the menus. No netplay class on purpose: the host's choice applies to both.
 *
 * Tekken Force stays 4:3, with black sides: its street is a flat picture the game only loads as wide as its own screen, and
 * past it the wider view showed wrong pieces. */

#include "mod_plugins.h"

#define GAME_MODE 0x80097F08u   /* the title menu's choice: 0 arcade, 3 time attack, 4 survival, 5 Tekken Force, 6 practice */
#define TEKKEN_FORCE 5u

static void widescreen_vblank(void)
{
    /* black over everything outside the middle 4:3 while the mode is Tekken Force; the menus are 4:3 anyway */
    psx_mod_set_widescreen_shutter(psx_mod_read_word(GAME_MODE) == TEKKEN_FORCE ? 0u : 65536u);
}

static void widescreen_activate(void)
{
    psx_mod_set_fixed_display_aspect(16, 9);
}

PSX_MOD_CONSTRUCTOR(tekken3_widescreen_register)
{
    psx_mod_register_activation_plugin("tekken-3.widescreen", widescreen_activate);
    psx_mod_register_vblank_plugin("tekken-3.widescreen", widescreen_vblank);
}
