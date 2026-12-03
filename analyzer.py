MAX_LINE_LENGTH = 80
MAX_FUNCTION_LENGTH = 20
MAX_NESTING_DEPTH = 3
INDENT_SIZE = 4


class Issue:
    def __init__(self, path, line_number, rule, message, severity):
        self.path = path
        self.line_number = line_number
        self.rule = rule
        self.message = message
        self.severity = severity

    def describe(self, root_name):
        return "[%s] %s:%d %s - %s" % (
            self.severity,
            root_name,
            self.line_number,
            self.rule,
            self.message,
        )


def indentation_of(line):
    return len(line) - len(line.lstrip(" "))


def check_line_length(source_file):
    issues = []
    for number, line in enumerate(source_file.lines):
        if len(line) > MAX_LINE_LENGTH:
            issues.append(
                Issue(
                    source_file.path,
                    number,
                    "line-length",
                    "line has %d characters" % len(line),
                    "low",
                )
            )
    return issues


def check_nesting(source_file):
    issues = []
    for number, line in enumerate(source_file.lines, start=1):
        if line.strip() == "":
            continue
        depth = indentation_of(line) // 2
        if depth > MAX_NESTING_DEPTH:
            issues.append(
                Issue(
                    source_file.path,
                    number,
                    "nesting",
                    "nesting depth is %d" % depth,
                    "medium",
                )
            )
    return issues


def function_name_from(stripped_line):
    head = stripped_line.split("(")[0]
    return head.split()[-1]


def check_function_length(source_file):
    issues = []
    current_name = None
    start_line = 0
    for number, line in enumerate(source_file.lines, start=1):
        stripped = line.strip()
        if stripped.startswith("def ") or stripped.startswith("function "):
            if current_name is not None:
                length = number - start_line
                if length > MAX_FUNCTION_LENGTH:
                    issues.append(
                        Issue(
                            source_file.path,
                            start_line,
                            "function-length",
                            "%s is %d lines long" % (current_name, length),
                            "high",
                        )
                    )
            current_name = function_name_from(stripped)
            start_line = number
    return issues


def classify_file(issue_count):
    if issue_count == 0:
        return "clean"
    elif issue_count > 3:
        return "needs-work"
    elif issue_count > 8:
        return "critical"
    return "minor"


def analyze(source_file):
    issues = []
    issues.extend(check_line_length(source_file))
    issues.extend(check_nesting(source_file))
    issues.extend(check_function_length(source_file))
    return issues
