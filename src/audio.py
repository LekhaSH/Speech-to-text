import sounddevice as sd
import numpy as np

class AudioStream:
    def __init__(self, samplerate=16000, blocksize=8000, device=None):
        self.samplerate = samplerate
        self.blocksize = blocksize if blocksize and blocksize > 0 else 0
        self.device = device

    def stream(self):
        with sd.RawInputStream(
            samplerate=self.samplerate,
            blocksize=self.blocksize,
            device=self.device,
            dtype="int16",
            channels=1,
        ) as s:
            while True:
                data, _ = s.read(s.read_available)
                if not data:
                    continue
                yield bytes(data)
