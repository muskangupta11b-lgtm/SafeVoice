import numpy as np
from privacy import process_audio

# Create dummy audio (2 sec, 22050Hz)
audio = np.random.randn(44100)

processed_audio, is_private = process_audio(audio)

print("Is Private:", is_private)
print("Shape:", processed_audio.shape)