with open("input.txt", "r") as infile:
    data = list(map(int, infile.read().split()))

t = data[0]
idx = 1
results = []

for case in range(1, t + 1):
    n = data[idx]; idx += 1
    A = data[idx:idx + n]; idx += n
    pref = 0
    cnt = {0: 1}
    for a in A:
        pref ^= a
        cnt[pref] = cnt.get(pref, 0) + 1
    S1 = n * (n + 1) * (n + 2) // 6
    S2 = 0
    for k in cnt.values():
        if k >= 2:
            S2 += k * (k - 1) * (k + 1) // 6
    ans = S1 - S2
    results.append(f"Case #{case}: {ans}")

with open("output.txt", "w") as outfile:
    outfile.write("\n".join(results))
