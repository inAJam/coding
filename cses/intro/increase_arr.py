n = int(input())
nums = list(map(int,input().split()))
cnt = 0
if len(nums) == 0:
    print(0)
    exit()
curr = nums[0]
for i in range(1,len(nums)):
    if curr > nums[i]:
        cnt += curr - nums[i]
    else:
        curr = nums[i] 

print(cnt)