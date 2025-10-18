# solution.py
from collections import defaultdict, deque

def solve_from_file(input_path="input.txt", output_path="output.txt"):
    with open(input_path, "r") as f:
        data = f.read().strip().split()

    it = iter(data)
    T = int(next(it))
    out_lines = []
    for case in range(1, T+1):
        n = int(next(it))
        A = [int(next(it)) for _ in range(n)]
        B = [int(next(it)) for _ in range(n)]

        # Quick impossibility checks
        impossible = False
        for i in range(n):
            if B[i] < A[i]:
                impossible = True
                break
        if impossible:
            out_lines.append(f"Case #{case}: -1")
            continue

        # targets: for each value v, list of indices that must be v but are not currently v
        targets = defaultdict(list)
        for i in range(n):
            if B[i] != A[i]:
                targets[B[i]].append(i+1)  # 1-indexed

        # If some target value is not present in initial A at all => impossible
        present = defaultdict(int)
        for i, val in enumerate(A, start=1):
            present[val] += 1
        ok = True
        for v in targets.keys():
            if present[v] == 0:
                ok = False
                break
        if not ok:
            out_lines.append(f"Case #{case}: -1")
            continue

        # Maintain current value for each index and deque of indices per value (candidates)
        cur = [0] + A[:]   # 1-indexed
        buckets = defaultdict(deque)
        for i in range(1, n+1):
            buckets[cur[i]].append(i)

        ops = []
        # Process required target temperatures in increasing order
        for v in sorted(targets.keys()):
            # ensure we have at least one index currently at v to act as source
            # pop stale entries (indices that were moved away) from front
            while buckets[v] and cur[buckets[v][0]] != v:
                buckets[v].popleft()
            if not buckets[v]:
                ok = False
                break
            source = buckets[v][0]  # keep it as source
            for idx in targets[v]:
                if cur[idx] == v:
                    continue
                ops.append((source, idx))
                cur[idx] = v
                buckets[v].append(idx)

        if not ok:
            out_lines.append(f"Case #{case}: -1")
            continue

        out_lines.append(f"Case #{case}: {len(ops)}")
        for s, t in ops:
            out_lines.append(f"{s} {t}")

    # write output file
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print(f"✅ Output written to {output_path}")


if __name__ == "__main__":
    solve_from_file()
