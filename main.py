import sys
from diff_parser import parse_diff
from reviewer import review_code
from rules import basic_checks


def load_diff(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def main():
    if len(sys.argv) < 2:
        print("用法: python main.py diff.txt")
        return

    diff_file = sys.argv[1]
    diff_text = load_diff(diff_file)

    print("🔍 解析 diff...")
    files = parse_diff(diff_text)

    print("⚙️ 执行基础规则检查...")
    for f in files:
        issues = basic_checks(f)
        if issues:
            print(f"\n[规则检测] {f['file']}")
            for i in issues:
                print(f"- {i}")

    print("\n🤖 AI 审查中...\n")
    result = review_code(diff_text)

    print("====== PR Review 结果 ======\n")
    print(result)


if __name__ == "__main__":
    main()
