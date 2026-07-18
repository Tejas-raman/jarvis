import os
import wave
import winsound
from piper import PiperVoice

MODEL_PATH = "voices/en_US-ryan-high.onnx"
CONFIG_PATH = "voices/en_US-ryan-high.onnx.json"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "Voice model not found.\n"
        "Please download 'en_US-ryan-high.onnx' and place it in the 'voices' folder.\n"
        "See the README for instructions."
    )

voice = PiperVoice.load(
    MODEL_PATH,
    config_path=CONFIG_PATH
)

def speak(text):
    output_file = "output.wav"

    with wave.open(output_file, "wb") as wav_file:
        voice.synthesize_wav(text, wav_file)

    winsound.PlaySound(output_file, winsound.SND_FILENAME)