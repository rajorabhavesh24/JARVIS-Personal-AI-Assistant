
from brain.intent_parser import parse_intent


def route_command(user_input):
    text = user_input.strip().lower()

    # Normal commands
    intent = parse_intent(text)

    if intent:
        return intent

    # Memory commands
    memory_phrases = [
        "what did i just do",
        "what did i just say",
        "recent commands",
        "show memory",
        "show my memory",
        "what do you remember",
    ]

    if any(phrase in text for phrase in memory_phrases):
        return "show memory"

    return None
