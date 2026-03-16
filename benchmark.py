#!/usr/bin/env python3
"""
Benchmark problem solutions with scaled inputs to verify time complexity.
Usage:
  python benchmark.py python/01-two-pointers/move_zeroes.py
  python benchmark.py rust/01-two-pointers/move_zeroes.rs
  python benchmark.py --list
"""
import importlib.util
import json
import re
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Callable, Optional

BASE = Path(__file__).parent

# Load benchmark config from JSON
BENCHMARK_CONFIG_PATH = BASE / "benchmark_config.json"
BENCHMARK_CONFIG: dict = {}
if BENCHMARK_CONFIG_PATH.exists():
    try:
        BENCHMARK_CONFIG = json.loads(BENCHMARK_CONFIG_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        pass


# Template registry: (type, template) -> callable(n) -> dict of kwargs for Python
def _gen_alternating_01(n: int) -> dict:
    return {"nums": [0, 1] * (n // 2)}


def _gen_sorted_range(n: int) -> dict:
    return {"numbers": list(range(1, n + 1)), "target": 2 * n - 1}


def _gen_height_range(n: int) -> dict:
    return {"height": list(range(1, n + 1))}


def _gen_all_a(n: int) -> dict:
    return {"s": "a" * n}


def _gen_k_subarray(n: int) -> dict:
    return {"nums": list(range(n)), "k": min(10, max(1, n // 2))}


def _gen_identity_target(n: int) -> dict:
    return {"nums": list(range(n)), "target": n - 1}


def _gen_nums_only(n: int) -> dict:
    return {"nums": list(range(n))}


def _gen_piles_constant(n: int) -> dict:
    return {"piles": [n] * 10, "h": 10}


def _gen_weights_days(n: int) -> dict:
    return {"weights": [1] * n, "days": n}


TEMPLATE_REGISTRY: dict[tuple[str, str], callable] = {
    ("array_nums", "alternating_01"): _gen_alternating_01,
    ("array_nums", "sorted_range"): _gen_sorted_range,
    ("array_nums", "height_range"): _gen_height_range,
    ("string", "all_a"): _gen_all_a,
    ("array_nums", "k_subarray"): _gen_k_subarray,
    ("array_nums", "identity_target"): _gen_identity_target,
    ("array_nums", "nums_only"): _gen_nums_only,
    ("array_piles", "piles_constant"): _gen_piles_constant,
    ("array_weights", "weights_days"): _gen_weights_days,
}


def get_generator(slug: str) -> Optional[Callable]:
    """Get Python generator for slug from config."""
    cfg = BENCHMARK_CONFIG.get(slug)
    if not cfg:
        return None
    t = cfg.get("type", "array_nums")
    tmpl = cfg.get("template", "")
    return TEMPLATE_REGISTRY.get((t, tmpl))


def get_expected_ratio(slug: str) -> float:
    """Get expected timing ratio from config. O(n)->2, O(log n)->1."""
    cfg = BENCHMARK_CONFIG.get(slug)
    return float(cfg.get("ratio", 2.0)) if cfg else 2.0


def get_benchmark_sizes(slug: str) -> list[int]:
    """Get benchmark sizes from config."""
    cfg = BENCHMARK_CONFIG.get(slug)
    if not cfg or "sizes" not in cfg:
        return [1000, 2000, 4000, 8000]
    return list(cfg["sizes"])


def run_benchmark(
    slug: str,
    fn,
    sizes: Optional[list[int]] = None,
    runs: int = 3,
    time_limit_ms: Optional[float] = None,
) -> list[tuple[int, float]]:
    """Run benchmark at given sizes, return [(n, median_time_ms), ...]."""
    if sizes is None:
        sizes = get_benchmark_sizes(slug)
    generator = get_generator(slug)
    if not generator:
        return []
    results = []
    for n in sizes:
        if n <= 0:
            continue
        try:
            kwargs = generator(n)
        except Exception:
            continue
        times = []
        for _ in range(runs):
            kwargs_copy = {k: list(v) if isinstance(v, list) else v for k, v in kwargs.items()}
            start = time.perf_counter()
            try:
                result = fn(**kwargs_copy)
            except Exception:
                times.append(None)
                continue
            elapsed = (time.perf_counter() - start) * 1000
            times.append(elapsed)
        valid = [t for t in times if t is not None]
        if valid:
            results.append((n, statistics.median(valid)))
    return results


def check_complexity(slug: str, results: list[tuple[int, float]], tolerance: float = 0.5) -> bool:
    """Check if timing ratios match expected complexity. Returns True if pass."""
    expected_ratio = get_expected_ratio(slug)
    if len(results) < 2:
        return True
    for i in range(1, len(results)):
        n_prev, t_prev = results[i - 1]
        n_curr, t_curr = results[i]
        if t_prev <= 0:
            continue
        actual_ratio = t_curr / t_prev
        low = expected_ratio * (1 - tolerance)
        high = expected_ratio * (1 + tolerance)
        if actual_ratio < low or actual_ratio > high:
            return False
    return True


def run_benchmark_python(path: Path, slug: str) -> int:
    """Run Python benchmark. Returns exit code."""
    spec = importlib.util.spec_from_file_location(slug, path)
    if not spec or not spec.loader:
        print(f"Could not load {path}")
        return 1
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fn = getattr(mod, slug, None)
    if not fn or not callable(fn):
        print(f"No function {slug} in {path}")
        return 1

    print(f"Benchmarking {slug}...")
    results = run_benchmark(slug, fn)
    if not results:
        print("No results (generator may have failed)")
        return 1

    print(f"{'n':>10} {'time (ms)':>12}")
    print("-" * 24)
    for n, t in results:
        print(f"{n:>10} {t:>12.2f}")

    passed = check_complexity(slug, results)
    expected = get_expected_ratio(slug)
    if passed:
        print(f"\nPASS: Time complexity consistent with expected ratio ~{expected}")
        return 0
    else:
        print(f"\nFAIL: Time ratio deviates from expected ~{expected}")
        return 1


def extract_rust_solution_fn(content: str) -> tuple[Optional[str], Optional[str]]:
    """Extract the main solution function name and body from Rust file. Returns (fn_name, fn_signature_and_body)."""
    # Match pub fn slug(...) { ... } or fn slug(...) { ... }
    pattern = r"(?:pub\s+)?fn\s+(\w+)\s*\((.*?)\)\s*(?:->\s*[^{]+)?\s*\{"
    m = re.search(pattern, content, re.DOTALL)
    if not m:
        return None, None
    fn_name = m.group(1)
    # Extract full function (simplified: from fn to matching })
    start = m.start()
    depth = 0
    i = content.index("{", start)
    depth = 1
    i += 1
    while i < len(content) and depth > 0:
        if content[i] == "{":
            depth += 1
        elif content[i] == "}":
            depth -= 1
        i += 1
    fn_body = content[start:i]
    return fn_name, fn_body


# Rust code generators for each template: (type, template) -> callable(n) -> dict of Rust expr strings
def _rust_gen_alternating_01(n: int) -> dict:
    arr = [0, 1] * (n // 2)
    return {"nums": f"vec!{arr}"}


def _rust_gen_sorted_range(n: int) -> dict:
    return {
        "numbers": f"(1..={n}).collect::<Vec<i32>>()",
        "target": str(2 * n - 1),
    }


def _rust_gen_height_range(n: int) -> dict:
    return {"height": f"(1..={n}).collect::<Vec<i32>>()"}


def _rust_gen_all_a(n: int) -> dict:
    return {"s": f"\"{'a' * n}\".to_string()"}


def _rust_gen_k_subarray(n: int) -> dict:
    k = min(10, max(1, n // 2))
    return {
        "nums": f"(0..{n}).collect::<Vec<i32>>()",
        "k": str(k),
    }


def _rust_gen_identity_target(n: int) -> dict:
    return {
        "nums": f"(0..{n}).collect::<Vec<i32>>()",
        "target": str(n - 1),
    }


def _rust_gen_nums_only(n: int) -> dict:
    return {"nums": f"(0..{n}).collect::<Vec<i32>>()"}


def _rust_gen_piles_constant(n: int) -> dict:
    return {"piles": f"vec![{n}; 10]", "h": "10"}


def _rust_gen_weights_days(n: int) -> dict:
    return {"weights": f"vec![1; {n}]", "days": str(n)}


RUST_TEMPLATE_REGISTRY: dict[tuple[str, str], callable] = {
    ("array_nums", "alternating_01"): _rust_gen_alternating_01,
    ("array_nums", "sorted_range"): _rust_gen_sorted_range,
    ("array_nums", "height_range"): _rust_gen_height_range,
    ("string", "all_a"): _rust_gen_all_a,
    ("array_nums", "k_subarray"): _rust_gen_k_subarray,
    ("array_nums", "identity_target"): _rust_gen_identity_target,
    ("array_nums", "nums_only"): _rust_gen_nums_only,
    ("array_piles", "piles_constant"): _rust_gen_piles_constant,
    ("array_weights", "weights_days"): _rust_gen_weights_days,
}


def get_rust_generator(slug: str) -> Optional[Callable]:
    """Get Rust generator for slug from config."""
    cfg = BENCHMARK_CONFIG.get(slug)
    if not cfg:
        return None
    t = cfg.get("type", "array_nums")
    tmpl = cfg.get("template", "")
    return RUST_TEMPLATE_REGISTRY.get((t, tmpl))


def _parse_rust_params(fn_body: str) -> list[tuple[str, bool]]:
    """Parse (name, is_mut) from fn signature. E.g. 'nums: &mut Vec<i32>' -> ('nums', True)."""
    params = []
    # Extract param list: fn name ( ... ) ->
    m = re.search(r"\(([^)]*)\)", fn_body)
    if not m:
        return []
    param_str = m.group(1)
    for part in param_str.split(","):
        part = part.strip()
        if not part:
            continue
        # "nums: &mut Vec<i32>" or "target: i32" or "s: String"
        if ":" in part:
            name, typ = part.split(":", 1)
            name = name.strip()
            is_mut = "&mut" in typ
            params.append((name, is_mut))
    return params


def run_benchmark_rust(path: Path, slug: str) -> int:
    """Run Rust benchmark by generating a temp file, compiling, and running. Returns exit code."""
    cfg = BENCHMARK_CONFIG.get(slug)
    if not cfg:
        print(f"No benchmark config for {slug}. Skipping.")
        return 0

    rust_gen = get_rust_generator(slug)
    if not rust_gen:
        print(f"No Rust generator for slug {slug}. Skipping.")
        return 0

    content = path.read_text(encoding="utf-8")
    fn_name, fn_body = extract_rust_solution_fn(content)
    if not fn_name or not fn_body:
        print(f"Could not extract solution function from {path}")
        return 1

    parsed_params = _parse_rust_params(fn_body)
    mut_params = set(cfg.get("rust_mut_params", []))
    if not mut_params and parsed_params:
        mut_params = {p[0] for p in parsed_params if p[1]}
    param_mapping = cfg.get("rust_param_mapping", {})  # template_key -> rust_param_name

    # Build module content without the test block
    lines = []
    in_test = False
    test_depth = 0
    for line in content.splitlines():
        if "#[cfg(test)]" in line or "mod tests" in line:
            in_test = True
            test_depth = 1  # account for "mod tests {"
            continue
        if in_test:
            test_depth += line.count("{") - line.count("}")
            if test_depth <= 0:
                in_test = False
            continue
        lines.append(line)

    solution_module = "\n".join(lines)

    sizes = get_benchmark_sizes(slug)
    results: list[tuple[int, float]] = []

    for n in sizes:
        if n <= 0:
            continue
        try:
            rust_args = rust_gen(n)
        except Exception:
            continue

        # Map template keys to Rust param names
        arg_map = {}
        for k, v in rust_args.items():
            rust_name = param_mapping.get(k, k)
            arg_map[rust_name] = v

        # Build call and arg setup
        arg_lines = []
        call_parts = []
        for name, v in arg_map.items():
            arg_lines.append(f"        let mut {name} = {v};" if name in mut_params else f"        let {name} = {v};")
            if name in mut_params:
                call_parts.append(f"&mut {name}")
            elif name in ("height", "heights") and name not in mut_params:
                call_parts.append(name)
            else:
                call_parts.append(name)
        call_str = ", ".join(call_parts)

        bench_main = f'''
fn main() {{
    use std::time::Instant;
{chr(10).join(arg_lines)}
    let start = Instant::now();
    {fn_name}({call_str});
    let elapsed = start.elapsed().as_secs_f64() * 1000.0;
    println!("{{}} {{:.2}}", {n}, elapsed);
}}
'''

        full_rust = solution_module + bench_main

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".rs",
            delete=False,
            dir=path.parent,
        ) as f:
            f.write(full_rust)
            tmp_path = Path(f.name)

        try:
            out_bin = tmp_path.with_suffix("")
            compile_result = subprocess.run(
                ["rustc", "-O", str(tmp_path), "-o", str(out_bin)],
                cwd=path.parent,
                capture_output=True,
                text=True,
            )
            if compile_result.returncode != 0:
                print(f"Compile error for n={n}: {compile_result.stderr[:500]}")
                continue

            run_result = subprocess.run(
                [str(out_bin)],
                cwd=path.parent,
                capture_output=True,
                text=True,
                timeout=30,
            )
            out_bin.unlink(missing_ok=True)
            if run_result.returncode != 0:
                continue
            # Parse "n time" from stdout
            parts = run_result.stdout.strip().split()
            if len(parts) >= 2:
                try:
                    time_ms = float(parts[1])
                    results.append((n, time_ms))
                except ValueError:
                    pass
        finally:
            tmp_path.unlink(missing_ok=True)

    if not results:
        print("No benchmark results (compile or run failed)")
        return 1

    print(f"Benchmarking {slug} (Rust)...")
    print(f"{'n':>10} {'time (ms)':>12}")
    print("-" * 24)
    for n, t in results:
        print(f"{n:>10} {t:>12.2f}")

    passed = check_complexity(slug, results)
    expected = get_expected_ratio(slug)
    if passed:
        print(f"\nPASS: Time complexity consistent with expected ratio ~{expected}")
        return 0
    else:
        print(f"\nFAIL: Time ratio deviates from expected ~{expected}")
        return 1


def main():
    if len(sys.argv) < 2:
        print("Usage: python benchmark.py <path_to_file> [--list]")
        print("       python benchmark.py --list")
        sys.exit(1)

    if sys.argv[1] == "--list":
        slugs = sorted(BENCHMARK_CONFIG.keys())
        if not slugs:
            print("No benchmark config found.")
        else:
            print("Slugs with benchmark config:")
            for s in slugs:
                print(f"  {s}")
        sys.exit(0)

    path = Path(sys.argv[1])
    if not path.is_absolute():
        path = BASE / path
    if not path.exists():
        print(f"File not found: {path}")
        sys.exit(1)

    slug = path.stem
    if slug not in BENCHMARK_CONFIG:
        print(f"No benchmark config for {slug}. Skipping.")
        sys.exit(0)

    if path.suffix == ".py":
        sys.exit(run_benchmark_python(path, slug))
    elif path.suffix == ".rs":
        sys.exit(run_benchmark_rust(path, slug))
    else:
        print(f"Unsupported file type: {path.suffix}")
        sys.exit(1)


if __name__ == "__main__":
    main()
