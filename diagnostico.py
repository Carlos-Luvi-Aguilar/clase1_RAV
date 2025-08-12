MAXN = 10**6
sieve = [True] * (MAXN + 1)
sieve[0] = sieve[1] = False

i = 2
while i * i <= MAXN:
    if sieve[i]:
        j = i * i
        while j <= MAXN:
            sieve[j] = False
            j += i
    i += 1

pref = [0] * (MAXN + 1)
for k in range(1, MAXN + 1):
    pref[k] = pref[k - 1] + (1 if sieve[k] else 0)

while True:
    try:
        L, R = map(int, input().split())
    except EOFError:
        break
    if L == 0 and R == 0:
        break
    if L < 1:
        L = 1
    print(pref[R] - pref[L - 1])
