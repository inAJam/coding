s = input()
ans = 0
l = ''
cnt = 0

for i in s:
    if i==l:
        cnt+=1
    else:
        l = i
        ans = max(cnt,ans)
        cnt = 1
ans = max(cnt,ans)
print(ans)