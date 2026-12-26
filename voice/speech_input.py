
import sounddevice as sd
import speech_recognition as sr
import numpy as np
import wave


def listen():
    sample_rate = 16000
    duration = 5

    print("JARVIS: Listening... Speak now!")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )
    sd.wait()

    audio_data = np.squeeze(recording)

    with wave.open("voice/temp_recording.wav", "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(sample_rate)
        file.writeframes(audio_data.tobytes())

    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile("voice/temp_recording.wav") as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text.lower()

    except sr.UnknownValueError:
        print("JARVIS: Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        print("JARVIS: Speech service unavailable. Check internet.")
        return ""
