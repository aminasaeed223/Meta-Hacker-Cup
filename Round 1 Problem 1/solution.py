with open("input.txt", "r") as infile:
    data = infile.read().strip().split()

T = int(data[0])
index = 1
results = []

for t in range(1, T + 1):
    N = int(data[index])
    index += 1
    A = list(map(int, data[index:index + N]))
    index += N
    max_diff = 0
    for i in range(N - 1):
        diff = abs(A[i] - A[i + 1])
        max_diff = max(max_diff, diff)
    results.append(f"Case #{t}: {max_diff}")

with open("output.txt", "w") as outfile:
    outfile.write("\n".join(results))
