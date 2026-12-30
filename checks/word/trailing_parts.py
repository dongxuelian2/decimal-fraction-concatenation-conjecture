"""Run or resume a trailing_blocks row, checking the complete partition."""

import argparse
import hashlib
from pathlib import Path
import subprocess
import tempfile


HEADER = "m2 m3 divisors kept DD A1 lattices pairs max_pairs"
PART_HEADER = HEADER + " part parts begin end"


def pair_count(m2, m3):
    if m2 < 1 or m3 < 1 or m2 + m3 > 7:
        raise ValueError("need positive lengths of sum at most 7")
    return 81 * 10 ** (m2 + m3 - 2)


def checked_counts(line, m2, m3, i, parts):
    fields = list(map(int, line.split()))
    size = pair_count(m2, m3)
    expected = [i, parts, size * i // parts, size * (i + 1) // parts]
    if (len(fields) != 13 or fields[:2] != [m2, m3] or fields[9:] != expected
            or min(fields[2:9]) < 0 or fields[2] < fields[3]
            or fields[2] < 2 * (expected[3] - expected[2])
            or not fields[8] <= fields[7] <= fields[6] * fields[8]):
        raise ValueError(f"invalid counts or index range for part {i}: {line!r}")
    return fields[2:9]


def scan(binary, header, *args):
    command = [str(binary.resolve()), *map(str, args)]
    result = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True)
    actual, line = result.stdout.splitlines()
    if actual != header:
        raise ValueError(f"unexpected scanner header: {actual!r}")
    return line


def run(binary, directory, m2, m3, parts, *, verbose=True):
    if not 2 <= parts <= pair_count(m2, m3):
        raise ValueError("need at least two nonempty parts")
    key = hashlib.sha256(binary.read_bytes()).hexdigest()
    folder = directory / key / f"{m2}-{m3}-{parts}"
    folder.mkdir(parents=True, exist_ok=True)
    total = [0] * 7
    for i in range(parts):
        path = folder / f"{i}.txt"
        if path.exists():
            row = checked_counts(path.read_text(), m2, m3, i, parts)
        else:
            line = scan(binary, PART_HEADER, m2, m3, i, parts)
            row = checked_counts(line, m2, m3, i, parts)
            with tempfile.NamedTemporaryFile(mode="w", dir=folder, delete=False) as tmp:
                tmp.write(line + "\n")
            Path(tmp.name).replace(path)
            if verbose:
                print(line, flush=True)
        for j in range(6):
            total[j] += row[j]
        total[6] = max(total[6], row[6])
    if hashlib.sha256(binary.read_bytes()).hexdigest() != key:
        raise RuntimeError("scanner changed during the run")
    return [m2, m3, *total]


def self_test(binary):
    # Seven uneven intervals, including one resumed after interruption.
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        args = (binary, directory, 1, 1, 7)
        whole = list(map(int, scan(binary, HEADER, 1, 1).split()))
        if whole[:6] != [1, 1, 994, 22, 148, 87] or run(*args, verbose=False) != whole:
            raise AssertionError("partition differs from the reference row")
        folder = next(directory.glob("*/1-1-7"))
        part = folder / "3.txt"
        original = part.read_text()
        part.unlink()
        if run(*args, verbose=False) != whole or part.read_text() != original:
            raise AssertionError("incorrect resume")
        for line in ("", (folder / "2.txt").read_text(), original.rsplit(" ", 1)[0] + " 0",
                     original.replace("1 1 ", "1 2 ", 1), "1 1 " + "0 " * 7 + "3 7 34 46"):
            part.write_text(line)
            try:
                run(*args, verbose=False)
            except ValueError:
                continue
            raise AssertionError(f"accepted invalid part: {line!r}")
    print("Partition, resume and invalid record checks passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("directory", type=Path, nargs="?")
    parser.add_argument("m2", type=int, nargs="?")
    parser.add_argument("m3", type=int, nargs="?")
    parser.add_argument("parts", type=int, nargs="?")
    args = parser.parse_args()
    if args.self_test:
        if args.directory is not None:
            parser.error("use --self-test with only the binary")
        self_test(args.binary)
    elif args.parts is None:
        parser.error("supply directory, m2, m3 and parts")
    else:
        counts = run(args.binary, args.directory, args.m2, args.m3, args.parts)
        print(HEADER)
        print(*counts, flush=True)
