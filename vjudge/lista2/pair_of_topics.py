def notMinor(arr, target, l , r):
    while l < r: 
        mid = (l + r) // 2
        if arr[mid] < target: l = mid + 1
        else: r = mid

    return l


n = int(input())
a = [int(i) for i in str(input()).split()]
b = [int(i) for i in str(input()).split()]

c = [ b[i] - a[i] for i in range(n)]
c = sorted(c)

count = 0
for i in range(n):
    it = notMinor(c, -c[i], i +1 , n)
    count += it - (i + 1)

print(count)



