def play(s):
    t = []
    u = []

    min_char = [None] * len(s)
    min_char[-1] = s[-1]

    for i in range(len(s) - 2, -1 , -1):
        min_char[i] = min(min_char[i + 1], s[i])

    for i, char in enumerate(s):
        t.append(char)

        while t and ( not s[i + 1:] or  t[-1] <= min_char[i + 1]):
            u.append(t.pop())

    return ''.join(u)

s = str(input()).strip()
print(play(s))