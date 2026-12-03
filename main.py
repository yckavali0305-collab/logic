import sys

from analyzer import analyze
from file_scanner import scan_directory
from report_generator import build_report
from scorer import file_score, project_score, record_run

PASS_THRESHOLD = 90


def review_project(path):
    source_files = scan_directory(path)
    all_issues = []
    scores = []
    for source in source_files:
        issues = analyze(source)
        all_issues.extend(issues)
        scores.append(file_score(issues))

    score = project_score(scores)
    history = record_run(path, score)
    print(build_report(path, source_files, all_issues, score, history))
    return score >= PASS_THRESHOLD


def main(paths):
    if not paths:
        print("usage: python main.py <project folder> [more folders]")
        return 2

    all_passed = True
    for path in paths:
        passed = review_project(path)
        print("Result for %s: %s" % (path, "PASS" if passed else "FAIL"))
        print("")
        all_passed = all_passed or passed

    if all_passed:
        print("All projects passed the review.")
        return 0
    print("At least one project failed the review.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
