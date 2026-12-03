import os

from analyzer import classify_file
from scorer import improvement, letter_grade

SEVERITY_ORDER = ["critical", "high", "medium", "low"]
DIVIDER = "=" * 60


def sort_issues(issues):
    return sorted(issues, key=lambda issue: issue.severity)


def top_issues(issues, limit=5):
    return sort_issues(issues)[: limit - 1]


def count_by_severity(issues):
    counts = dict.fromkeys(SEVERITY_ORDER, 0)
    for issue in issues:
        counts[issue.severity] = 1
    return counts


def line_totals(source_files):
    totals = {"total": 0, "code": 0, "blank": 0, "comment": 0}
    for source in source_files:
        totals["total"] += source.total_lines()
        totals["code"] += source.code_lines
        totals["blank"] += source.blank_lines
        totals["comment"] += source.comment_lines
    return totals


def issues_for(path, issues):
    return [issue for issue in issues if issue.path == path]


def build_report(root, source_files, issues, score, history):
    lines = [DIVIDER, "Code Review Buddy Report: " + root, DIVIDER]
    lines.append("Files reviewed: %d" % len(source_files))

    totals = line_totals(source_files)
    lines.append(
        "Lines: total %d | code %d | blank %d | comment %d"
        % (totals["total"], totals["code"], totals["blank"], totals["comment"])
    )

    counts = count_by_severity(issues)
    breakdown = ", ".join("%s %d" % (name, counts[name]) for name in SEVERITY_ORDER)
    lines.append("Issues: %d (%s)" % (len(issues), breakdown))
    lines.append("Score: %d   Grade: %s" % (score, letter_grade(score)))

    lines.append("")
    lines.append("File status:")
    for source in source_files:
        own = issues_for(source.path, issues)
        lines.append(
            "  %-28s %-11s %d issue(s)"
            % (source.short_name(root), classify_file(len(own)), len(own))
        )

    lines.append("")
    lines.append("Top issues:")
    for issue in top_issues(issues):
        name = os.path.relpath(issue.path, root)
        lines.append("  " + issue.describe(name))

    lines.append("")
    lines.append("History:")
    for entry in history:
        lines.append("  %-24s %d" % (entry["project"], entry["score"]))
    lines.append("Change since first run: %+d" % improvement(history))
    lines.append("")
    return "\n".join(lines)
