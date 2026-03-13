import whisper
import warnings

# Suppress FP16 warning natively thrown by whisper on CPU
warnings.filterwarnings("ignore", message=".*FP16 is not supported on CPU.*")

def load_transcription_model(model_size="base"):
    """
    Load the Whisper model.
    Args:
        model_size (str): Size of the Whisper model to load (e.g., "tiny", "base", "small").
    Returns:
        The loaded Whisper model.
    """
    print(f"Loading Whisper model ({model_size})...")
    model = whisper.load_model(model_size)
    return model

def transcribe_audio(model, audio_path):
    """
    Transcribe the given audio file using the provided Whisper model.
    Loads audio with librosa to avoid ffmpeg dependency issues on Windows.
    Args:
        model: Loaded Whisper model.
        audio_path (str): Path to the audio file.
    Returns:
        str: Transcribed text.
    """
    import librosa
    import numpy as np
    
    # Whisper expects 16kHz audio
    audio, _ = librosa.load(audio_path, sr=16000)
    
    # Pad or trim to exactly match Whisper's expected shape if needed, 
    # but transcribe() handles raw numpy arrays gracefully
    result = model.transcribe(audio)
    return result["text"].strip()
