def analyze_responses(responses):
    """
    Calculate the total score and classify it.
    Each response is expected to be 0 (Never) to 3 (Always).
    """
    score = sum(responses)

    if score <= 15:
        result = "Low – Things seem okay, but keep monitoring your wellbeing."
    elif score <= 30:
        result = "Moderate – You may be feeling stressed. Consider practicing self-care regularly."
    else:
        result = "High – You might be overwhelmed. Consider talking to a counselor or therapist."

    return score, result

