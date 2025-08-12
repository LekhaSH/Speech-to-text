#!/usr/bin/env bash
set -e

sudo apt-get update
sudo apt-get install -y python3-pip python3-dev libportaudio2 libatlas-base-dev i2c-tools

# Enable I2C if not already
sudo raspi-config nonint do_i2c 0 || true

python3 -m pip install --upgrade pip
pip3 install -r requirements.txt

echo "Download a Vosk model (small) e.g.:"
echo "  mkdir -p models && cd models"
echo "  wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip"
echo "  unzip vosk-model-small-en-us-0.15.zip && mv vosk-model-small-en-us-0.15 en-us"
echo "Then set model_path in src/config.yaml"
