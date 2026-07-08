from __future__ import annotations

import argparse

from assistant.app import build_app


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the Python voice assistant.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--text", action="store_true", help="Run using keyboard input.")
    mode.add_argument("--voice", action="store_true", help="Run using microphone input.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    use_voice = True if args.voice else False if args.text else None
    app = build_app(use_voice=use_voice)
    app.run()


if __name__ == "__main__":
    main()

