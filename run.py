#!/usr/bin/env python3
"""
Universal runner for problem files.
Usage:
  python run.py python/01-two-pointers/move_zeroes.py           # quick (first 2 tests)
  python run.py python/01-two-pointers/move_zeroes.py --full   # full suite (all samples + edge cases)
  python run.py python/01-two-pointers/move_zeroes.py --bench # full + benchmark
  python run.py rust/01-two-pointers/move_zeroes.rs
"""
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).parent


def main():
    if len(sys.argv) < 2:
        print("Usage: python run.py <path_to_problem_file> [--full|--bench]")
        sys.exit(1)
    path = Path(sys.argv[1])
    args = sys.argv[2:]
    if not path.is_absolute():
        path = BASE / path
    if not path.exists():
        print(f"File not found: {path}")
        sys.exit(1)

    if path.suffix == ".py":
        if "--bench" in args:
            # Run full tests first, then benchmark
            run_args = [str(path), "--full"] if "--full" not in args else [str(path)]
            result = subprocess.run([sys.executable] + run_args, cwd=BASE)
            if result.returncode != 0:
                sys.exit(result.returncode)
            # Invoke benchmark.py for this file
            bench_result = subprocess.run(
                [sys.executable, str(BASE / "benchmark.py"), str(path)],
                cwd=BASE,
            )
            sys.exit(bench_result.returncode)
        # Pass through --full so Python test block runs full suite
        run_args = [sys.executable, str(path)] + args
        result = subprocess.run(run_args, cwd=BASE)
        sys.exit(result.returncode)
    elif path.suffix == ".rs":
        out_bin = path.with_suffix("")
        compile_result = subprocess.run(
            ["rustc", "--test", str(path), "-o", str(out_bin)],
            cwd=path.parent,
        )
        if compile_result.returncode != 0:
            sys.exit(compile_result.returncode)
        run_result = subprocess.run([str(out_bin)], cwd=path.parent)
        out_bin.unlink(missing_ok=True)
        if run_result.returncode != 0:
            sys.exit(run_result.returncode)
        if "--bench" in args:
            bench_result = subprocess.run(
                [sys.executable, str(BASE / "benchmark.py"), str(path)],
                cwd=BASE,
            )
            sys.exit(bench_result.returncode)
        sys.exit(0)
    else:
        print(f"Unsupported file type: {path.suffix}")
        sys.exit(1)


if __name__ == "__main__":
    main()
