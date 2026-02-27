import librosa
import soundfile as sf
import numpy as np

def change_speed(input_path: str, output_path: str, speed: float):
    # Load and force to float32
    y, sr = librosa.load(input_path, sr=None)
    y = y.astype(np.float32)
    
    # Time stretch
    if speed != 1.0:
        y_fast = librosa.effects.time_stretch(y, rate=speed)
    else:
        y_fast = y
        
    # Save using soundfile (very stable)
    sf.write(output_path, y_fast, sr)