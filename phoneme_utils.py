import pronouncing
import re

def detect_target_word(transcription):
    """
    Detect the most likely intended English word from a rough transcription.
    If the spoken word is misspelled (e.g. 'iskool'), it tries to find the closest valid word.
    """
    import Levenshtein
    
    words = re.findall(r'[a-z]+', transcription.lower())
    if not words:
        return None
        
    main_word = max(words, key=len)
    
    pronouncing.init_cmu()
    # pronunciations is a list of tuples: (word, phones)
    valid_words = set(word for word, phones in pronouncing.pronunciations)
    
    if main_word in valid_words:
        return main_word
        
    # If not in dictionary, find closest match by Levenshtein distance
    best_word = main_word
    min_dist = float('inf')
    
    for w in valid_words:
        # Optimization: only check words with similar length
        if abs(len(w) - len(main_word)) > 2:
            continue
        dist = Levenshtein.distance(main_word, w)
        if dist < min_dist:
            min_dist = dist
            best_word = w
            
    # Return matched word if reasonable distance
    if min_dist <= 3:
        return best_word
    return main_word

def get_expected_phonemes(word):
    """
    Retrieve the standard CMU pronunciation for a given word.
    Args:
        word (str): An English word.
    Returns:
        list of str: Sequence of phonemes (e.g., ['S', 'K', 'UW1', 'L']).
        None if word is not in the dictionary.
    """
    word = word.lower().strip()
    # Strip punctuation if present
    word = re.sub(r'[^a-z]', '', word)
    
    pronunciations = pronouncing.phones_for_word(word)
    if pronunciations:
        # Use the first common pronunciation and remove stress numbers for simplicity 
        # (e.g., 'UW1' -> 'UW')
        phones = pronunciations[0].split()
        return [re.sub(r'\d', '', p) for p in phones]
    return None

def approximate_spoken_phonemes(transcription):
    """
    Create a very naive rule-based phoneme approximation for the spoken text.
    This simulates what a real Grapheme-to-Phoneme (G2P) or Acoustic Model would do.
    
    Args:
        transcription (str): The raw text output from speech recognition (e.g., 'iskool').
    Returns:
        list of str: Approximate phoneme sequence.
    """
    transcription = transcription.lower().strip()
    transcription = re.sub(r'[^a-z]', '', transcription)
    
    # If the transcription is an exact dictionary word (e.g. the user spoke perfectly
    # and Whisper returned standard spelling), use its exact phonemes.
    expected = get_expected_phonemes(transcription)
    if expected:
        return expected
        
    # Otherwise, apply a crude rule-based mapping to approximate the sounds from letters.
    # This is a minimal set to handle the "iskool" / "eschool" examples.
    
    phonemes = []
    i = 0
    while i < len(transcription):
        # Basic multi-character clusters
        if transcription[i:i+2] == 'oo':
            phonemes.append('UW')
            i += 2
        elif transcription[i:i+2] == 'ee':
            phonemes.append('IY')
            i += 2
        elif transcription[i:i+2] == 'ch':
            phonemes.append('CH')
            i += 2
        elif transcription[i:i+2] == 'sh':
            phonemes.append('SH')
            i += 2
        elif transcription[i:i+2] == 'th':
            phonemes.append('TH')
            i += 2
        else:
            # Single character approximations
            char = transcription[i]
            mapping = {
                'a': 'AE', 'b': 'B', 'c': 'K', 'd': 'D', 'e': 'EH', 
                'f': 'F', 'g': 'G', 'h': 'HH', 'i': 'IH', 'j': 'JH',
                'k': 'K', 'l': 'L', 'm': 'M', 'n': 'N', 'o': 'AA',
                'p': 'P', 'q': 'K', 'r': 'R', 's': 'S', 't': 'T',
                'u': 'AH', 'v': 'V', 'w': 'W', 'x': 'KS', 'y': 'Y', 'z': 'Z'
            }
            if char in mapping:
                phonemes.append(mapping[char])
            i += 1
            
    return phonemes
