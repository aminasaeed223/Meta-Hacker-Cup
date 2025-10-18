def find(p, x):
    if p[x] != x:
        p[x] = find(p, p[x])
    return p[x]

def union(p, r, a, b):
    a, b = find(p, a), find(p, b)
    if a == b:
        return False
    if r[a] < r[b]:
        a, b = b, a
    p[b] = a
    if r[a] == r[b]:
        r[a] += 1
    return True

with open("input.txt", "r") as f:
    data = list(map(int, f.read().strip().split()))

t = data[0]
idx = 1
out = []

for case in range(1, t + 1):
    n = data[idx]
    idx += 1
    A = data[idx:idx + n]
    idx += n
    edges = []
    for i in range(n):
        edges.append((A[i], 0, i + 1))
        if i < n - 1:
            edges.append((abs(A[i] - A[i + 1]), i + 1, i + 2))
    edges.sort()
    p = list(range(n + 1))
    r = [0] * (n + 1)
    cnt = 0
    ans = 0
    for w, a, b in edges:
        if union(p, r, a, b):
            ans = max(ans, w)
            cnt += 1
            if cnt == n:
                break
    out.append(f"Case #{case}: {ans}")

with open("output.txt", "w") as f:
    f.write("\n".join(out))
