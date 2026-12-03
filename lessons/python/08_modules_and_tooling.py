"""Lesson 08: imports, command-line arguments, logging and clean entry points."""

import argparse
import logging
from pathlib import Path


def configure_logging(level: int = logging.INFO) -> None:
    """Configure consistent console logging for a small application."""
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s")


def count_words(text: str) -> int:
    """Count whitespace-separated words in a string."""
    return len(text.split())


def summarize_file(path: Path) -> dict[str, int]:
    """Return basic statistics about a UTF-8 text file."""
    text = path.read_text(encoding="utf-8")
    return {"characters": len(text), "words": count_words(text), "lines": len(text.splitlines())}


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line interface parser."""
    parser = argparse.ArgumentParser(description="Summarize a text file.")
    parser.add_argument("file", type=Path, help="Path to a UTF-8 text file")
    return parser


def main() -> None:
    configure_logging()
    arguments = build_parser().parse_args()
    try:
        summary = summarize_file(arguments.file)
    except FileNotFoundError:
        logging.error("File not found: %s", arguments.file)
        raise SystemExit(1) from None
    logging.info("Characters: %s", summary["characters"])
    logging.info("Words: %s", summary["words"])
    logging.info("Lines: %s", summary["lines"])


if __name__ == "__main__":
    main()
