"""Explicit source/destination arguments shared by historical table extractors."""
import argparse
from pathlib import Path


def workbook_paths(description, output_directory=False):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--input", type=Path, required=True, help="matching historical workbook")
    parser.add_argument("--output-dir" if output_directory else "--output", dest="output",
                        type=Path, required=True, help="scratch destination, outside the source workbook")
    args = parser.parse_args()
    source, output = args.input.resolve(), args.output.resolve()
    if not source.is_file():
        parser.error("--input must be an existing workbook file")
    if source == output:
        parser.error("source workbook and output must be different paths")
    if output_directory:
        if output.exists() and not output.is_dir():
            parser.error("--output-dir must be a directory")
        output.mkdir(parents=True, exist_ok=True)
    else:
        if output.is_dir():
            parser.error("--output must be a file path")
        output.parent.mkdir(parents=True, exist_ok=True)
    return source, output
