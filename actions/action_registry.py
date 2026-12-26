
from actions.system_actions import (
    open_calculator,
    open_notepad,
    open_browser,
    open_youtube,
    open_spotify,
    open_x,
)


ACTIONS = {
    "open calculator": open_calculator,
    "open notepad": open_notepad,
    "open browser": open_browser,
    "open youtube": open_youtube,
    "open spotify": open_spotify,
    "open x": open_x,
}


def get_action(command):
    return ACTIONS.get(command)
