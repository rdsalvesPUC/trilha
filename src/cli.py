"""The commands behind the skills: python cli.py enable|disable."""

import argparse
import sys

sys.dont_write_bytecode = True  # keep the plugin folder untouched (Codex)


def main():
    if sys.version_info < (3, 11):
        print(f"O trilha precisa do Python 3.11 ou mais novo; este é o "
              f"{sys.version_info.major}.{sys.version_info.minor}.")
        return 1
    from trilha import project

    parser = argparse.ArgumentParser(prog="trilha")
    parser.add_argument("command", choices=["enable", "disable"])
    parser.add_argument("--project", default=".", help="any folder inside the repository")
    parser.add_argument("--data-dir", help="plugin data folder, when the platform tells it")
    args = parser.parse_args()
    if args.command == "enable":
        # A variable the platform did not replace is not a folder.
        data_dir = args.data_dir if args.data_dir and "$" not in args.data_dir else None
        ok, messages = project.enable(args.project, data_dir)
    else:
        ok, messages = project.disable(args.project)
    print("\n".join(messages))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
