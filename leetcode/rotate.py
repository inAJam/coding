def rotate(nums, k):
    elements = len(nums)
    discovered = set()
    switch = 0
    i = 0
    value = nums[0]
    while switch <elements:
        target = (i+k)%elements
        if target in discovered:
            i = (1+i)%elements
            value = nums[i]
        else:
            discovered.add(target)
            temp = nums[target]
            nums[target] = value
            value = temp
            switch+=1
            i = target
        
k = 3
nums = [1,2,3,4,5,6,7]

rotate(nums,k)
