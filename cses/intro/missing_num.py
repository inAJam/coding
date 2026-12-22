n = int(input())

num = set()
for i in range(1,n+1):
    num.add(i)

k = set(list(map(int, input().split())))

x = num-k
print(x.pop())