def generate_feedback(errors):
    """
    Generate natural language feedback explaining phonetic errors.
    
    Args:
        errors (list of dict): Detected errors from error_detection.py.
        
    Returns:
        str: Feedback string.
    """
    if not errors:
        return "Your pronunciation is highly intelligible! No critical issues detected."
        
    feedback_lines = []
    
    for issue in errors:
        if issue['type'] == 'epenthesis':
            phoneme = issue['phoneme']
            context = issue['context']
            feedback_lines.append(
                f"- Issue: Extra sound inserted ({context}).\n"
                f"  Tip: You may be adding a vowel sound ('{phoneme}') where it isn't needed. "
                f"Try blending the sounds directly together {context}."
            )
        elif issue['type'] == 'deletion':
            phoneme = issue['phoneme']
            context = issue['context']
            feedback_lines.append(
                f"- Issue: Missing sound ({context}).\n"
                f"  Tip: Ensure you are fully pronouncing the '{phoneme}' sound {context}."
            )
        elif issue['type'] == 'substitution':
            expected = issue['expected']
            spoken = issue['spoken']
            feedback_lines.append(
                f"- Issue: Incorrect sound used.\n"
                f"  Tip: You pronounced '{spoken}', but typical American English expects '{expected}'. "
                f"Practicing the difference between these sounds can improve clarity."
            )
            
    return "\n\n".join(feedback_lines)

def print_report(spoken_text, target_word, expected_phonemes, spoken_phonemes, errors, feedback):
    """
    Format and print the final tutor report to the user.
    """
    print("\n" + "="*50)
    print("Accent-Preserving English Tutor Analysis")
    print("="*50)
    print(f"Detected word: {target_word}")
    print(f"Detected speech: {spoken_text}")
    print("\nExpected phonemes: " + " ".join(expected_phonemes))
    print("Approximate spoken phonemes: " + " ".join(spoken_phonemes))
    
    print("\n" + "-"*50)
    if errors:
        # Just grab the first issue for the simple output match required by the prompt
        issue = errors[0]
        if issue['type'] == 'epenthesis':
            print(f"Detected issue: extra vowel {issue['context']}")
        elif issue['type'] == 'deletion':
            print(f"Detected issue: missing sound {issue['context']}")
        elif issue['type'] == 'substitution':
            print(f"Detected issue: substituted {issue['expected']} with {issue['spoken']}")
    else:
        print("Detected issue: None")

    print(f"\nFeedback:\n{feedback}")
    print("="*50 + "\n")
