def evaluate_termination(scores):

    MIN_QUESTIONS = 5
    LOW_SCORE_THRESHOLD = 4
    AVG_SCORE_THRESHOLD = 3

    if len(scores) < MIN_QUESTIONS:
        return {
            "terminate": False,
            "reason": "minimum question threshold not reached"
        }

    recent_scores = scores[-3:]

    if all(score < LOW_SCORE_THRESHOLD for score in recent_scores):
        return {
            "terminate": True,
            "reason": "consistently low scores"
        }

    average_score = sum(scores) / len(scores)

    if average_score < AVG_SCORE_THRESHOLD:
        return {
            "terminate": True,
            "reason": "low average performance"
        }

    return {
        "terminate": False,
        "reason": "continue interview"
    }