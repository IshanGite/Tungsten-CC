# Tungsten-CC

An unfinished C compiler, built on top of [mitsy](https://github.com/awsdert/mitsy) by awsdert. **It cannot compile a C program yet.**

## Whose code is this?

Most of this repository is awsdert's work, used under the MIT License (see `LICENSE`). 41 of its files are unchanged copies from mitsy, including:

- the number code in `src/mcc/core/` (`vint`, `vflt`, `base62`)
- the memory layer and the timing code
- the integer and limits headers in `include/mcc/`
- the build files and the original test program

Added here:

| Part | Files | State |
|---|---|---|
| Syntax tree | `ast.c` | Works: creates, links and frees nodes |
| Parser | `parser.c` | Error reporting only; grammar rules are placeholders |
| Lexer | `lexer.c` | Placeholder: returns an error token for every character |
| Intermediate code | `ir.c` | Creates functions and one empty block each |
| SSA | `ssa.c` | Placeholder |
| Register allocation | `regalloc.c` | Placeholder: numbers registers in rotation, no graph colouring |
| Sanitizer checks | `sanitizer.c` | Placeholder |
| AMD64 output | `codegen.c` | Function entry and exit only, no body |
| Random program generator | `test/fuzzer.py` | Works for integer arithmetic |
| Clang comparison | `test/harness.py` | Ready, but has no compiler to test yet |

An earlier version of this page described the placeholder passes as finished, and the comparison test copied Clang's result instead of running this compiler. Both have been corrected.

## Next steps

1. A lexer and expression parser that handle the programs `fuzzer.py` generates.
2. Code generation for integer arithmetic, checked against Clang with `harness.py`.
3. Then control flow, SSA and a real register allocator, in that order.

## Building

The added files compile one by one, but a full `make` currently fails on macOS: `include/mcc/stdint.h`, which comes unchanged from mitsy, clashes with the system headers. I have not tested the full build on Linux.

## Running the comparison test

```bash
cd test
python3 harness.py --compiler path/to/tungsten-cc
```

Without a compiler it prints `NOT RUN` and exits with status 2.
