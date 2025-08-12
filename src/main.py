import argparse
import signal
import sys
import time
import yaml

from .textwrap_utils import wrap_text
from .display import OledDisplay
from .audio import AudioStream
from .stt_vosk import VoskSTT

def load_config(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

class App:
    def __init__(self, cfg):
        self.cfg = cfg
        self.wrap_cols = cfg.get("wrap_cols", 21)
        self.lines_on_screen = cfg.get("lines_on_screen", 4)
        self.show_partial = cfg.get("show_partial", True)

        oled_cfg = cfg.get("oled", {})
        self.display = OledDisplay(
            width=oled_cfg.get("width", 128),
            height=oled_cfg.get("height", 64),
            i2c_address=oled_cfg.get("i2c_address", 0x3C),
            enabled=oled_cfg.get("enabled", True),
        )

        sr = cfg.get("sample_rate", 16000)
        device = cfg.get("device", None)
        blocksize = cfg.get("blocksize", 8000)

        self.audio = AudioStream(samplerate=sr, blocksize=blocksize, device=device)
        self.stt = VoskSTT(cfg["model_path"], sample_rate=sr)

        self.transcript_lines = []  # rolling lines for OLED

    def add_text(self, text):
        if not text:
            return
        for line in wrap_text(text, self.wrap_cols):
            self.transcript_lines.append(line)
        # keep last N lines
        if len(self.transcript_lines) > self.lines_on_screen:
            self.transcript_lines = self.transcript_lines[-self.lines_on_screen:]

    def update_display(self, is_final, text):
        if is_final:
            self.add_text(text)
            lines = self.transcript_lines[-self.lines_on_screen:]
        else:
            if not self.show_partial:
                return
            # Show rolling lines + a faint/last partial as the last line(s)
            base = self.transcript_lines[-(self.lines_on_screen-1):] if self.lines_on_screen > 1 else []
            partial_lines = wrap_text(text, self.wrap_cols)[:1]  # display only first partial line
            lines = base + partial_lines
        self.display.render_lines(lines)

    def run(self):
        print("🎤 Starting speech-to-text (Ctrl+C to stop)...")
        self.display.show_status("Listening...")
        try:
            for chunk in self.audio.stream():
                res = self.stt.accept_audio(chunk)
                if res["final"]:
                    if res["text"]:
                        print(res["text"])
                    self.update_display(True, res["text"])
                else:
                    self.update_display(False, res["text"])
        except KeyboardInterrupt:
            print("\nStopping...")
            final = self.stt.final_result()
            if final:
                print(final)
                self.update_display(True, final)
            time.sleep(0.25)
            self.display.clear()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="src/config.yaml")
    args = ap.parse_args()
    cfg = load_config(args.config)
    app = App(cfg)
    app.run()

if __name__ == "__main__":
    main()
