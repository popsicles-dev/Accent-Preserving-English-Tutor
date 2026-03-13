import argparse
import sys
import os

from speech_processing import load_transcription_model, transcribe_audio
from phoneme_utils import get_expected_phonemes, approximate_spoken_phonemes, detect_target_word
from error_detection import detect_errors
from feedback_generator import generate_feedback, print_report

def main():
    parser = argparse.ArgumentParser(description="Accent-Preserving English Tutor")
    parser.add_argument("--audio", type=str, default="example_audio/Audio_4.wav", help="Path to the audio file")
    parser.add_argument("--target_word", type=str, default="", help="The word the student was asked to speak. If empty, auto-detects from speech.")
    args = parser.parse_args()

    audio_path = args.audio
    target_word = args.target_word

    if not os.path.exists(audio_path):
        print(f"Error: Audio file '{audio_path}' not found.")
        print(f"Please create an '{os.path.dirname(audio_path)}' directory and place a '.wav' file there, or specify a valid path.")
        sys.exit(1)

    print("Analyzing pronunciation...\n")
    
    # 1. Load Whisper and Transcribe
    model = load_transcription_model(model_size="base")
    spoken_text = transcribe_audio(model, audio_path)
    
    if not spoken_text:
        print("Could not detect any speech in the audio file.")
        sys.exit(1)
        
    # We use the raw spoken text to approximate the spoken phonemes.
    # In a real app, we might isolate the spoken word using forced alignment, 
    # but for a prototype, we just pass the transcribed text text into our crude model.
    
    # Auto-detect target word if not specified
    if not target_word:
        target_word = detect_target_word(spoken_text)
        if not target_word:
            print("Could not auto-detect a target word from the transcribed text.")
            sys.exit(1)
            
    # 2. Get Expected Phonemes for the Target Word
    expected_phonemes = get_expected_phonemes(target_word)
    if not expected_phonemes:
        print(f"Target word '{target_word}' not found in the CMU pronunciation dictionary.")
        sys.exit(1)
        
    # 3. Approximate Spoken Phonemes
    spoken_phonemes = approximate_spoken_phonemes(spoken_text)
    
    # 4. Compare Sequences
    errors = detect_errors(expected_phonemes, spoken_phonemes)
    
    # 5. Generate Feedback and Print
    feedback = generate_feedback(errors)
    print_report(spoken_text, target_word, expected_phonemes, spoken_phonemes, errors, feedback)

if __name__ == "__main__":
    main()
