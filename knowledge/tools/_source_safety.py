"""Reject output aliases of source files, including symlinks and hardlinks."""
from pathlib import Path


def aliases(first, second):
    first, second = Path(first), Path(second)
    if first.resolve() == second.resolve():
        return True
    try:
        return first.samefile(second)
    except FileNotFoundError:
        return False


def assert_safe_outputs(sources, outputs):
    sources, outputs = list(sources), list(outputs)
    for index, output in enumerate(outputs):
        if any(aliases(output, source) for source in sources):
            raise ValueError(f"output aliases a source file: {output}")
        if any(aliases(output, other) for other in outputs[:index]):
            raise ValueError(f"output files alias one another: {output}")
