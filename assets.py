"""Assets for the game; includes colours, ASCII art, and helper functions"""
import random
import sys
import time

# ANSI escape sequences for colours and styles (supported in most modern terminals)
RESET = "\033[0m"
BOLD = "\033[1m"
ITALIC = "\033[3m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"


# Animated ASCII art frames. Each frame is a string that starts and ends with a 
# newline, and every frame in a set MUST have the same number of lines so it can 
# be drawn in place using animate_art()

# Banner: stars twinkle between the two frames
BANNER_FRAMES = [
r"""
   .     *        .      *       .        *      .
        ___________
     .-'   .   *   '-.       ROGUE PLANET BOTANIST
    /  *     ___    . \      Sub-Glacial Dome Vault-07
   |   .    /_|_\   *  |
    \______/=====\____/
""",
r"""
   *     .        *      .       *        .      *
        ___________
     .-'   *   .   '-.       ROGUE PLANET BOTANIST
    /  .     ___    * \      Sub-Glacial Dome Vault-07
   |   *    /_|_\   .  |
    \______/=====\____/
""",
]
