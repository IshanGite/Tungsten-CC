"""Differential test: compile random C programs with Clang and with Tungsten-CC,
run both, and compare exit codes and output.

Tungsten-CC cannot compile a program yet, so this currently reports NOT RUN and
exits with status 2. It never reports a pass unless both binaries really ran.

    python3 harness.py --compiler path/to/tungsten-cc [--runs 10]
"""
import argparse
import os
import subprocess
import sys
import tempfile

import fuzzer


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    return r.returncode, r.stdout


def build_and_run(compiler, source, binary):
    built = subprocess.run([*compiler, source, "-o", binary], capture_output=True, text=True, timeout=30)
    if built.returncode != 0 or not os.path.exists(binary):
        return None, built.stderr.strip()
    return run([binary]), ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compiler", help="path to a tungsten-cc binary")
    parser.add_argument("--runs", type=int, default=10)
    args = parser.parse_args()

    if not args.compiler:
        print("NOT RUN: no Tungsten-CC binary given. The compiler is not finished; see README.md.")
        return 2

    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(args.runs):
            source = os.path.join(tmp, f"case{i}.c")
            fuzzer.generate_c_file(source)
            expected, err = build_and_run(["clang", "-O0", "-w"], source, os.path.join(tmp, f"clang{i}"))
            if expected is None:
                print(f"case {i}: SKIPPED, Clang could not build it: {err}")
                failures += 1
                continue
            actual, err = build_and_run([args.compiler], source, os.path.join(tmp, f"tungsten{i}"))
            if actual == expected:
                print(f"case {i}: PASSED")
            else:
                failures += 1
                print(f"case {i}: FAILED, Clang gave {expected}, Tungsten-CC gave {actual or err}")
    print(f"{args.runs - failures} of {args.runs} passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
