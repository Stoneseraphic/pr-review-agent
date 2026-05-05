def basic_checks(file):
    issues = []

    for line in file["changes"]:
        if "print(" in line:
            issues.append("避免在生产代码中使用 print")

        if "password" in line.lower():
            issues.append("可能存在敏感信息泄露")

    return issues
