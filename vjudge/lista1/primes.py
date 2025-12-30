#   Todo primo é impar, com exceção de 2
# A soma de 2 numeros é impar, se um for par e o outro impar. 

def isPrime(n):
    divisors = []
    for i in range(2, n + 1):
        if n%i == 0:
            divisors.append(i)

    return len(divisors) == 1 and divisors[0] == n 


number  =  int(input())
canidate = number -2
if isPrime(canidate) : print(2, canidate)
else : print(-1)