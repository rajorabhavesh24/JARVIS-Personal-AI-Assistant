
import sounddevice as sd
import numpy as np
import speech_recognition as sr
import wave
from pathlib import Path

from brain.command_router import route_command
from actions.action_registry import get_action
from safety.action_guard import is_action_allowed, needs_confirmation
from voice.speech_output import speak
from voice.speech_input import listen


CLAP_THRESHOLD = 0.35

ACTIVATION_SOUND = (
    Path(__file__).resolve().parent
    / "jarvis_cinematic_activation.wav"
)


def play_activation_sound():
    if not ACTIVATION_SOUND.is_file():
        print("JARVIS: Activation sound file not found.")
        return

    try:
        with wave.open(str(ACTIVATION_SOUND), "rb") as wf:
            sample_rate = wf.getframerate()
            channels = wf.getnchannels()
            sample_width = wf.getsampwidth()
            frames = wf.readframes(wf.getnframes())

        if sample_width == 1:
            audio = np.frombuffer(frames, dtype=np.uint8)
            audio = (audio.astype(np.int16) - 128) * 256

        elif sample_width == 2:
            audio = np.frombuffer(frames, dtype=np.int16)

        elif sample_width == 4:
            audio = np.frombuffer(frames, dtype=np.int32)

        else:
            print("JARVIS: Unsupported activation sound format.")
            return

        if channels > 1:
            audio = audio.reshape(-1, channels)

        sd.play(audio, sample_rate)
        sd.wait()

    except Exception as error:
        print("JARVIS sound error:", error)


def wait_for_clap():
    detected = False

    def callback(indata, frames, time_info, status):
        nonlocal detected

        audio = indata[:, 0]
        peak = float(np.max(np.abs(audio)))
        rms = float(np.sqrt(np.mean(audio ** 2)))

        if (
            peak >= CLAP_THRESHOLD
            and rms >= 0.025
            and peak / (rms + 1e-8) >= 2.5
        ):
            detected = True
            raise sd.CallbackStop()

    try:
        with sd.InputStream(
            samplerate=16000,
            channels=1,
            dtype="float32",
            blocksize=1024,
            callback=callback
        ):
            while not detected:
                sd.sleep(100)

        return True

    except KeyboardInterrupt:
        return False


def is_wake_word(text):
    words = (
        text.lower()
        .replace(",", " ")
        .replace(".", " ")
        .replace("!", " ")
        .replace("?", " ")
        .split()
    )

    return "jarvis" in words


def wait_for_wake_word():
    recognizer = sr.Recognizer()
    sample_rate = 16000
    chunk_duration = 3

    recording_path = (
        Path(__file__).resolve().parent
        / "voice"
        / "temp_recording.wav"
    )
    recording_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        while True:
            recording = sd.rec(
                int(chunk_duration * sample_rate),
                samplerate=sample_rate,
                channels=1,
                dtype="int16"
            )
            sd.wait()

            audio_data = np.squeeze(recording)

            with wave.open(str(recording_path), "wb") as file:
                file.setnchannels(1)
                file.setsampwidth(2)
                file.setframerate(sample_rate)
                file.writeframes(audio_data.tobytes())

            try:
                with sr.AudioFile(str(recording_path)) as source:
                    audio = recognizer.record(source)

                text = recognizer.recognize_google(audio).lower().strip()
                print("Standby heard:", text)

                if is_wake_word(text):
                    return True

            except sr.UnknownValueError:
                pass

            except sr.RequestError:
                print("JARVIS: Speech service unavailable.")
                sd.sleep(1000)

    except KeyboardInterrupt:
        return False


def is_shutdown_command(text):
    phrases = [
        "shutdown",
        "shut down",
        "shutting down",
        "shut it down",
        "go offline"
    ]

    normalized_text = text.lower()
    return any(phrase in normalized_text for phrase in phrases)


def run_command(text):
    command = route_command(text)

    if command is None:
        speak("I don't understand that command yet.")
        return

    if command == "show memory":
        speak("Memory system is not connected yet.")
        return

    if not is_action_allowed(command):
        speak("Action blocked by safety guard.")
        return

    if needs_confirmation(command):
        speak("Please confirm this action using the keyboard.")
        answer = input("Confirm? (yes/no): ").strip().lower()

        if answer not in ["yes", "y"]:
            speak("Action cancelled.")
            return

    action = get_action(command)

    if action is None:
        speak("That action is not available.")
        return

    try:
        speak(action())
    except Exception as error:
        print("JARVIS ERROR:", error)
        speak("Sorry, that action failed.")


def main():
    print("=" * 40)
    print("          J.A.R.V.I.S.")
    print("       Personal AI Assistant")
    print("=" * 40)
    print("First activation: CLAP")
    print("Next activation: WAKE WORD")
    print("Input: VOICE")
    print("Safety: ACTIVE")
    print("Cost: Rs. 0 (speech recognition needs internet)")
    print("=" * 40)

    first_activation = True

    while True:
        if first_activation:
            activated = wait_for_clap()
        else:
            activated = wait_for_wake_word()

        if not activated:
            break

        if first_activation:
            play_activation_sound()
            speak("I am active now, sir.")
        else:
            speak("I am back, sir.")

        first_activation = False

        while True:
            print("\nJARVIS: Listening for your command.")
            text = listen()

            if not text:
                continue

            print("You:", text)

            if is_shutdown_command(text):
                speak("Thank you for using me, sir.")
                speak("Returning to standby.")
                break

            run_command(text)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nJARVIS: Program stopped.")
