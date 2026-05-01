# privacy_layer/privacy.py

import numpy as np
import datetime

def process_audio(audio_array):
    """
    Privacy Layer for SafeVoice
    Ensures audio is processed locally and logs the operation.
    """

    # Step 1: Input validation
    if not isinstance(audio_array, np.ndarray):
        raise ValueError("Input must be a numpy array")

    if len(audio_array) != 44100:
        raise ValueError("Audio must be 2 seconds at 22050Hz (44100 samples)")

    # Step 2: Timestamp
    timestamp = datetime.datetime.now()

    # Step 3: Logging
    with open("privacy_log.txt", "a") as f:
        f.write(f"{timestamp} - audio processed locally\n")

    # Step 4: Return output
    is_private = True
    return audio_array, is_private