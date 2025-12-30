def alice_wins(n, a, b):
    turn = 0
    alice_pos = a
    bob_pos = b
    while True:
        if turn == 0:  
            possible = []
            if alice_pos > 1 and (alice_pos - 1 != bob_pos):
                possible.append(alice_pos - 1)
            if alice_pos < n and (alice_pos + 1 != bob_pos):
                possible.append(alice_pos + 1)
            if not possible:
                return False  
            if abs(possible[0] - bob_pos) < abs(possible[-1] - bob_pos):
                alice_pos = possible[0]
            else:
                alice_pos = possible[-1]
        else:  # Bob
            possible = []
            if bob_pos > 1 and (bob_pos - 1 != alice_pos):
                possible.append(bob_pos - 1)
            if bob_pos < n and (bob_pos + 1 != alice_pos):
                possible.append(bob_pos + 1)
            if not possible:
                return True  
            if abs(possible[0] - alice_pos) < abs(possible[-1] - alice_pos):
                bob_pos = possible[0]
            else:
                bob_pos = possible[-1]
        turn ^= 1


t = int(input())
for _ in range(t):
    n, a, b = map(int, input().split())
    if alice_wins(n, a, b):
        print("YES")
    else:
        print("NO")
