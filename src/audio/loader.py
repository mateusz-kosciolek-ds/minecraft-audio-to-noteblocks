import librosa
import librosa.display
import matplotlib.pyplot as plt

def load_audio(path):
    y, sr = librosa.load(path)
    return y, sr