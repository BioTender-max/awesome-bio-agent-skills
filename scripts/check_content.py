"""Check the published files for known packaging and benchmark regressions."""

import re
import sys
from pathlib import Path
from typing import Iterator


ROOT = Path(__file__).resolve().parents[1]
LFS = b"version https://git-lfs.github.com/spec/v1"
# Match item IDs (including test function names), not ordinary benchmark mentions.
ITEM = re.compile(
    rb"(?<![a-z0-9])bix(?:[-_]?|bench[ #:_-]*(?:q(?:uestion)?[ #:_-]*)?)"
    rb"[0-9]+(?:[-_]q[0-9]+)?(?![a-z0-9])",
    re.IGNORECASE,
)


def inputs(root: Path) -> Iterator[Path]:
    for path in sorted(root.iterdir()):
        if path.name in {"skills", "docs", "catalog"}:
            if path.is_symlink():
                yield path
            else:
                yield from sorted(path.rglob("*"))
        elif path.suffix.lower() == ".csv" or path.name.lower() == "readme.md":
            yield path
        elif re.fullmatch(r"bioskill_collection.*\.zip", path.name, re.IGNORECASE):
            yield path


def problems(root: Path) -> Iterator[str]:
    for path in inputs(root):
        name = path.relative_to(root).as_posix()
        if path.is_symlink():
            yield f"{name}: unexpected symlink in published content"
            continue
        if ITEM.search(path.name.encode()):
            yield f"{name}: BixBench item identifier in path"
        if path.is_dir():
            continue
        if path.parent == root and path.suffix.lower() == ".zip":
            yield f"{name}: stale collection archive. Use the GitHub source archive instead"
            continue
        if re.search(r"(^|/)qrels/test\.tsv(?:\.|$)", name, re.IGNORECASE):
            yield f"{name}: retrieval test labels"
            continue
        with path.open("rb") as stream:
            header = stream.peek(8192)
            if header.startswith(LFS):
                yield f"{name}: unresolved Git LFS pointer"
                continue
            if b"\0" in header:
                continue
            for number, line in enumerate(stream, 1):
                if b"bix" in line.lower() and ITEM.search(line):
                    yield f"{name}:{number}: BixBench item identifier"
                    break


def main(root: Path = ROOT) -> int:
    try:
        errors = list(problems(root))
    except OSError as error:
        print(f"Cannot check published content: {error}", file=sys.stderr)
        return 1
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("Published content checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
