def isPalindrome(s):
    i, j = 0, len(s) -1
    while (i != j):
        if s[i] != s[j]:
            return False

        j -= 1
        i += 1
        
    return True

a, b = [ int(i) for i in str(input()).split()]
p = 0
for i in range(a, b + 1):
    if (isPalindrome(str(i))):
        p += 1

print(p)

