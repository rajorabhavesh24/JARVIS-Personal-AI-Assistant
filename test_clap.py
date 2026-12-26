
import sounddevice as sd
import numpy as np

THRESHOLD = 0.20

def detect_clap():
    print("JARVIS: Waiting for a clap...")

    def callback(indata, frames, time_info, status):
        volume = np.max(np.abs(indata))

        if volume > THRESHOLD:
            print("CLAP DETECTED!")
            raise sd.CallbackStop()

    with sd.InputStream(
        samplerate=16000,
        channels=1,
        dtype="float32",
        blocksize=1024,
        callback=callback
    ):
        sd.sleep(30000)

try:
    detect_clap()
except sd.CallbackStop:
    pass
except KeyboardInterrupt:
    print("Test stopped.")
