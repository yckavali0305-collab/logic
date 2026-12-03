import os

SUPPORTED_EXTENSIONS = (".py", ".js", ".java")


class SourceFile:
    def __init__(self, path, lines):
        self.path = path
        self.lines = lines
        self.code_lines = 0
        self.comment_lines = 0
        self.blank_lines = 0

    def total_lines(self):
        return len(self.lines)

    def short_name(self, root):
        return os.path.relpath(self.path, root)


def is_supported(filename):
    return filename.lower().endswith(SUPPORTED_EXTENSIONS)


def read_file(path):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.readlines()


def count_lines(source_file):
    for line in source_file.lines:
        stripped = line.strip()
        
        if stripped == "":
            source_file.blank_lines += 1
        if stripped.startswith("#") or stripped.startswith("//"):
            source_file.comment_lines += 1
        else:
            source_file.code_lines += 1
    return source_file


def scan_directory(root):
    found = []
    for current, dirs, files in os.walk(root):
        dirs.sort()


        #ERROR 2 hidden folder .venv will not skip it 

        for folder in dirs:
            if folder.startswith("."):
                dirs.remove(folder)
        for name in sorted(files):
            if is_supported(name):
                full_path = os.path.join(current, name)
                source = SourceFile(full_path, read_file(full_path))
                found.append(count_lines(source))
    return found
