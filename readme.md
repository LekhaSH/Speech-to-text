# Speech2Text (Raspberry Pi + Vosk + SSD1306 OLED)

Offline, real‑time speech‑to‑text using a USB mic on Raspberry Pi, with live captions on a 128×64 SSD1306 OLED.

## Hardware
- Raspberry Pi (Zero 2 W / 3 / 4 / 5)
- USB microphone
- SSD1306 OLED 128×64 via I²C (address 0x3C typical)

## Setup
```bash
git clone <your-repo-url> speech2text && cd speech2text
bash install.sh
