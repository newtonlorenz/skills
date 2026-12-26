"""Reproduce the bulk lookup example with Python 3. No dependencies or network."""
import random
import statistics
import time
import tracemalloc


def scan(items, requests):
    return [next((title for code, title in items if code == ref), None) for ref in requests]


def indexed(items, requests):
    if len(requests) <= 1:
        return scan(items, requests)
    by_code = {}
    for code, title in items:
        by_code.setdefault(code, title)
    return [by_code.get(ref) for ref in requests]


def main():
    rng = random.Random(137)
    for _ in range(1000):
        rows = [(rng.randrange(12), rng.choice([None, 1, "", False, "test", 2]))
                for _ in range(rng.randrange(40))]
        keys = [rng.randrange(14) for _ in range(rng.randrange(20))]
        if scan(rows, keys) != indexed(rows, keys):
            raise AssertionError((rows, keys))
    print("1,000 equivalence checks passed")

    rows = [(i, str(i)) for i in range(4000)]
    keys = list(reversed(range(4000)))
    expected = scan(rows, keys)
    methods = (scan, indexed)
    timings = {fn: [] for fn in methods}
    for iteration in range(11):
        order = reversed(methods) if iteration % 2 else methods
        for fn in order:
            start = time.perf_counter_ns()
            result = fn(rows, keys)
            elapsed = (time.perf_counter_ns() - start) / 1e6
            if result != expected:
                raise AssertionError(fn.__name__)
            if iteration:
                timings[fn].append(elapsed)

    for fn, samples in timings.items():
        tracemalloc.start()
        fn(rows, keys)
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(f"{fn.__name__}: median {statistics.median(samples):.3f} ms "
              f"(range {min(samples):.3f}–{max(samples):.3f} ms), peak {peak/1024:.1f} KiB")


if __name__ == "__main__":
    main()
