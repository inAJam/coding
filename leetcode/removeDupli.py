from typing import List


def removeDuplicates(nums: List[int]) -> int:
    ans = 0
    dup = 0
    i = 1
    while i < len(nums):
        if nums[ans] != nums[i]:
            ans+=1
            nums[ans] = nums[i]
            dup = 0
        elif dup == 0:
            dup+=1
            ans+=1
        print(nums)
        print(i , "->", nums[:i])
        print(ans , "->", nums[:ans])
        i+=1
        input('>>')
    return ans+1

nums = [0,0,1,1,1,1,2,3,3]
k = removeDuplicates( nums= nums)