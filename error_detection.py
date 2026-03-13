import Levenshtein

def detect_errors(expected_phonemes, spoken_phonemes):
    """
    Compare expected and spoken phonemes using Levenshtein distance to detect errors:
    epenthesis (insertion), deletion, and substitution.
    
    Args:
        expected_phonemes (list of str): List of expected CMU phonemes.
        spoken_phonemes (list of str): List of approximate spoken phonemes.
        
    Returns:
        list of dict: Detected errors with type and context.
    """
    if not expected_phonemes or not spoken_phonemes:
        return []

    # python-Levenshtein works on strings. We can map our phonemes to single unicode characters.
    # We create a dynamic dictionary to map each unique phoneme to a character starting from codepoint 1000.
    vocab = list(set(expected_phonemes + spoken_phonemes))
    char_map = {phoneme: chr(1000 + i) for i, phoneme in enumerate(vocab)}
    inv_char_map = {chr(1000 + i): phoneme for i, phoneme in enumerate(vocab)}
    
    exp_str = "".join(char_map[p] for p in expected_phonemes)
    spk_str = "".join(char_map[p] for p in spoken_phonemes)
    
    # Get edit operations: 'insert', 'delete', 'replace'
    # Format: (operation, source_pos, dest_pos)
    ops = Levenshtein.editops(exp_str, spk_str)
    
    errors = []
    
    for op, exp_idx, spk_idx in ops:
        if op == 'insert':
            # Epenthesis (extra vowel/sound inserted)
            inserted_phoneme = spoken_phonemes[spk_idx]
            # Provide context: what was it inserted before?
            context_phoneme = expected_phonemes[exp_idx] if exp_idx < len(expected_phonemes) else "end of word"
            
            # Simple accent preservation: Avoid flagging minor vowel insertions at the very end
            if exp_idx == len(expected_phonemes) and inserted_phoneme in ['AH', 'EH', 'IH']:
                continue
                
            errors.append({
                'type': 'epenthesis',
                'phoneme': inserted_phoneme,
                'context': f"before '{context_phoneme}'"
            })
            
        elif op == 'delete':
            # Deletion (missing sound)
            deleted_phoneme = expected_phonemes[exp_idx]
            context_phoneme = expected_phonemes[exp_idx - 1] if exp_idx > 0 else "beginning of word"
            
            # Accent preservation: Avoid flagging dropped 'R' (non-rhotic accents) or 'L' in certain clusters
            if deleted_phoneme in ['R', 'L']:
                continue
                
            errors.append({
                'type': 'deletion',
                'phoneme': deleted_phoneme,
                'context': f"after '{context_phoneme}'"
            })
            
        elif op == 'replace':
            # Substitution (incorrect phoneme)
            expected_p = expected_phonemes[exp_idx]
            spoken_p = spoken_phonemes[spk_idx]
            
            # Accent preservation: Avoid flagging acceptable vowel shifts or similar consonants
            vowels = {'AA', 'AE', 'AH', 'AO', 'AW', 'AY', 'EH', 'ER', 'EY', 'IH', 'IY', 'OW', 'OY', 'UH', 'UW'}
            if expected_p in vowels and spoken_p in vowels:
                continue # Ignore vowel coloring shifts often caused by accents
                
            similar_consonants = [{'T', 'D'}, {'P', 'B'}, {'K', 'G', 'JH'}, {'S', 'Z'}, {'TH', 'DH', 'D', 'T', 'F', 'V'}]
            is_accent = any(expected_p in group and spoken_p in group for group in similar_consonants)
            
            if is_accent:
                continue
                
            errors.append({
                'type': 'substitution',
                'expected': expected_p,
                'spoken': spoken_p
            })
            
    return errors
