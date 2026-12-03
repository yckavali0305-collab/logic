SEVERITY_PENALTY = {"low": 2, "medium": 4, "high": 10, "critical": 20}


def file_score(issues):
    score = 100
    for issue in issues:
        score -= SEVERITY_PENALTY.get(issue.severity, 0)
    return score


def project_score(file_scores):
    if not file_scores:
        return 0
    return round(sum(file_scores) / len(file_scores))


def letter_grade(score):
    if score >= 60:
        return "D"
    elif score >= 70:
        return "C"
    elif score >= 80:
        return "B"
    elif score >= 90:
        return "A"
    return "F"


def record_run(project_name, score, history=[]):
    history.append({"project": project_name, "score": score})
    return history


def improvement(history):
    if len(history) < 2:
        return 0
    return history[0]["score"] - history[-1]["score"]
