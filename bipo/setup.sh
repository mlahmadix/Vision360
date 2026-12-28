#!/bin/bash
# Installe les outils et les voix (une fois par session)
set -e
pip install --break-system-packages -q "sherpa-onnx==1.12.40" soundfile cairocffi opencv-python-headless scipy numpy 2>&1 | grep -i error || true
which ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
fc-list | grep -qi "Poppins-Bold" || echo "ATTENTION : police Poppins absente, l'installer avant le rendu"
mkdir -p ~/bipo-tts && cd ~/bipo-tts
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
for v in upmc siwis; do d=vits-piper-fr_FR-$v-medium; [ -d $d ] || { curl -fsSL -o $d.tar.bz2 $B/tts-models/$d.tar.bz2; tar xjf $d.tar.bz2; rm $d.tar.bz2; }; done
d=sherpa-onnx-whisper-small; [ -d $d ] || { curl -fsSL -o w.tar.bz2 $B/asr-models/$d.tar.bz2; tar xjf w.tar.bz2; rm w.tar.bz2; }
# Voix expressives (Qwen3-TTS) et orchestre (FluidSynth)
pip install --break-system-packages -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu 2>&1 | grep -i "^error" || true
pip install --break-system-packages -q qwen-tts mido 2>&1 | grep -i "^error" || true
which fluidsynth >/dev/null && [ -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ] || { apt-get update -qq; apt-get install -y -qq fluidsynth fluid-soundfont-gm >/dev/null; }
python3 -c "from huggingface_hub import snapshot_download as d; d('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign')" >/dev/null 2>&1 || echo "ATTENTION : voix Qwen non téléchargée, réessayer dans quelques minutes"
echo "Voix prêtes"
