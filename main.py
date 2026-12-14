"""CLI to validate .env against .env.example."""

import argparse
import sys
from pathlib import Path
from src.env_validator import validate_env


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate .env against .env.example")
    parser.add_argument("env_file", type=Path)
    parser.add_argument("example_file", type=Path)
    args = parser.parse_args()

    res = validate_env(
        args.env_file.read_text(encoding="utf-8"),
        args.example_file.read_text(encoding="utf-8"),
    )
    print(f"Valid: {res.is_valid}")
    if res.missing_keys:
        print("Missing:", ", ".join(res.missing_keys))
    if res.empty_keys:
        print("Empty:", ", ".join(res.empty_keys))
    if res.extra_keys:
        print("Extra:", ", ".join(res.extra_keys))
    sys.exit(0 if res.is_valid else 1)


if __name__ == "__main__":
    main()
