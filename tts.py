from piper import PiperVoice
import wave
import winsound

voice = PiperVoice.load(
    "voices/en_US-ryan-high.onnx",
    config_path="voices/en_US-ryan-high.onnx.json"
)

def speak(text):
    output_file = "output.wav"

    with wave.open(output_file, "wb") as wav_file:
        voice.synthesize_wav(text, wav_file)

    winsound.PlaySound(output_file, winsound.SND_FILENAME )
    