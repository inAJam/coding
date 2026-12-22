def combination(n):
    if n%2==0:
        return [-1]
    else:
        return [(2*x+1)%n if (2*x+1)%n !=0 else n for x in range(n)]

n = int(input())
for i in range(n):
    s = combination(int(input()))
    for i in s:
        print(i,end=" ")
    print()