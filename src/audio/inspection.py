import librosa
from src.audio.loader import load_audio

test_file = librosa.example("nutcracker")  # Example audio file provided by librosa
y, sr = load_audio(test_file)  # Load the audio file

#y, sr = load_audio("../../data/input/dzwiek.wav")

print(y.shape())
print(sr)

# plt.figure(figsize=(10, 4))
# librosa.display.waveshow(y, sr=sr)
# plt.title("Waveform")
# plt.show()


time = (len(y) / sr)  # Calculate the duration of the audio in seconds
print(f"Duration of the audio: {time:.2f} seconds")

hop_size = .01  # Time interval between the start of each window in seconds
window_size = .025  # Duration of each window in seconds

hop_length = int(hop_size * sr)  # Convert hop size from seconds to samples
window_length = int(window_size * sr)  # Convert window size from seconds to samples

start_indices = [i for i in range(0, len(y), hop_length)]  # Generate start times for each window

windows = [y[i:i + window_length] for i in start_indices if i + window_length <= len(y)]  # Extract all windows

print(f"Number of windows: {len(windows)}")
print(f"First window shape: {windows[0].shape}")
#print(f"First window data: {windows[0]}")
print(f"min: {windows[5555].min()}, max: {windows[5555].max()}")