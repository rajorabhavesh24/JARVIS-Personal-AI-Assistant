
def parse_intent(user_input):
    text = user_input.strip().lower()

    # Calculator
    if any(word in text for word in [
        "calculator", "calculate", "calculation"
    ]):
        return "open calculator"

    # Notepad
    if any(word in text for word in [
        "notepad", "note pad", "text editor"
    ]):
        return "open notepad"

    # Browser / Google
    if any(word in text for word in [
        "browser", "google", "internet", "web"
    ]):
        return "open browser"

    # YouTube
    if "youtube" in text:
        return "open youtube"

    # Spotify
    if "spotify" in text:
        return "open spotify"

    # X
    if any(word in text for word in [
        "open x", "open twitter"
    ]):
        return "open x"

    return None
