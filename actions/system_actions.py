
import subprocess


def open_calculator():
    subprocess.Popen(["calc.exe"])
    return "Calculator opened."


def open_notepad():
    subprocess.Popen(["notepad.exe"])
    return "Notepad opened."


def open_browser():
    subprocess.Popen([
        "cmd", "/c", "start", "", "https://www.google.com"
    ])
    return "Browser opened."


def open_youtube():
    subprocess.Popen([
        "cmd", "/c", "start", "", "https://www.youtube.com"
    ])
    return "YouTube opened."


def open_spotify():
    subprocess.Popen([
        "cmd", "/c", "start", "", "https://open.spotify.com"
    ])
    return "Spotify website opened."


def open_x():
    subprocess.Popen([
        "cmd", "/c", "start", "", "https://x.com"
    ])
    return "X opened."