import json
from vosk import Model, KaldiRecognizer

class VoskSTT:
    def __init__(self, model_path, sample_rate=16000):
        self.model = Model(model_path)
        self.rec = KaldiRecognizer(self.model, sample_rate)

    def accept_audio(self, chunk: bytes):
        """Feed raw PCM int16 mono."""
        if self.rec.AcceptWaveform(chunk):
            # Finalized segment
            res = json.loads(self.rec.Result())
            return {"final": True, "text": res.get("text", "").strip()}
        else:
            # Partial hypothesis
            res = json.loads(self.rec.PartialResult())
            return {"final": False, "text": res.get("partial", "").strip()}

    def final_result(self):
        res = json.loads(self.rec.FinalResult())
        return res.get("text", "").strip()
