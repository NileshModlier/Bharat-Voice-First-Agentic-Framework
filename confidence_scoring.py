# ASR confidence scoring

def score(asr_output):
    return asr_output.get("confidence", 0.0)
