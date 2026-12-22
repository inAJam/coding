from typing import List


def removeElement(nums: List[int], val: int) -> int:
    k = 0
    i = 0
    j = len(nums)-1
    while i<=j:
        if nums[i] != val:
            i+=1
        elif nums[j] == val:
            k+=1
            j-=1
        else:
            nums[i] = nums[j]
            k+=1
            i+=1
            j-=1
        print(nums)
        print(i , "->", nums[i])
        print(j , "->", nums[j])
        print(k)
        input('>>')
    return k
    
nums =  [0,1,2,2,3,0,4,2]
val = 2
k = removeElement(nums = nums, val = val)