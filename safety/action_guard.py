
SAFE_ACTIONS = {
    "open calculator",
    "open notepad",
    "open browser",
    "open youtube",
    "open spotify",
    "open x",
}


CONFIRMATION_ACTIONS = set()


def is_action_allowed(command):
    return command in SAFE_ACTIONS


def needs_confirmation(command):
    return command in CONFIRMATION_ACTIONS
