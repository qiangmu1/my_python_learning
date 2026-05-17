n = int(input())
t = []

for i in range(n):
    t.append(int(input()))

for i in range(n):
    sum1 = 0
    for j in range(i):
        if t[j] < t[i]:
            sum1 += 1
    print(sum1)