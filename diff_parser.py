def parse_diff(diff_text: str):
    files = []
    current_file = None

    for line in diff_text.splitlines():
        if line.startswith("diff --git"):
            if current_file:
                files.append(current_file)
            current_file = {"file": "", "changes": []}

        elif line.startswith("+++ b/"):
            current_file["file"] = line.replace("+++ b/", "")

        elif line.startswith("+") or line.startswith("-"):
            current_file["changes"].append(line)

    if current_file:
        files.append(current_file)

    return files
