A, B, C = map(int, input().split())

found = False
for k in range(1, B + 1):
    if (k * A) % B == C:
        found = True
        break

print("YES" if found else "NO")
