# Accent-Preserving English Tutor

An advanced NLP pipeline and speech analysis system that evaluates a learner's spoken English pronunciation. This system identifies phonetic errors that reduce intelligibility, while intelligently minimizing penalties for natural regional accents. 

This project demonstrates the application of state-of-the-art NLP, sequence alignment, and speech-to-text technologies to support language learning through clear, rule-based, and phonetically aware feedback.

## Setup Instructions

1. **Install dependencies:**
   Make sure you have Python 3.8+ installed. Install the required Python packages using:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: `openai-whisper` may require installing `ffmpeg` on your system. Consult the [Whisper documentation](https://github.com/openai/whisper) if you encounter audio loading issues.*

2. **Run the prototype:**
   Place a `.wav` file into the `example_audio` directory (e.g., `example_audio/Audio_1.wav`). 
   Then run the main script:
   ```bash
   python main.py
   ```
   
   To test with a specific audio file or target word, you can use:
   ```bash
   python main.py --audio example_audio/Audio_1.wav --target_word school
   ```
   *(If `--target_word` is omitted, the script will attempt to detect the intended word dynamically from the transcription.)*

## Project Structure

- `main.py`: The entry point that orchestrates the pipeline.
- `speech_processing.py`: Handles audio loading and transcription using Whisper.
- `phoneme_utils.py`: Contains utilities to fetch expected CMU phonemes and approximate spoken phonemes from text.
- `error_detection.py`: Compares phoneme sequences using Levenshtein distance to detect epenthesis, deletion, and substitution.
- `feedback_generator.py`: Generates user-friendly explanations for detected pronunciation issues.
- `example_audio/`: Directory containing example `.wav` files for testing.

## Pipeline Overview

1. **Audio Input**: Loads the learner's spoken audio.
2. **Speech-to-Text**: Transcribes the audio (e.g., "iskool").
3. **Expected Pronunciation**: Retrieves standard phonemes (e.g., `S K UW L` for "school").
4. **Spoken Approximation**: Derives a rough phoneme sequence from the transcription (e.g., `IH S K UW L`).
5. **Comparison**: Aligns sequences to identify the fundamental discrepancies.
6. **Feedback**: Produces targeted, actionable advice without aiming for accent eradication.
