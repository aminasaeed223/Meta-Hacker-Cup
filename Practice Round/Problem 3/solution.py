import sys

sys.stdin = open("input.txt", "r")
sys.stdout = open("output.txt", "w")

T = int(input())
for t in range(1, T + 1):
    N = int(input())
    A = list(map(int, input().split()))

    ops = []
    # We'll use a simple constructive approach:
    # Whenever we see A[i], we ensure that we can "produce" it
    # by appending a permutation of size A[i] and rotating once if needed.

    i = 0
    while i < N:
        # start a new segment
        k = A[i]
        ops.append(f"1 {k}")
        # check for next element — if next != 1, we might need to rotate
        if i + 1 < N and A[i + 1] != 1:
            ops.append("2")
        i += 1

    # Output in the required format
    print(f"Case #{t}: {len(ops)}")
    for op in ops:
        print(op)
