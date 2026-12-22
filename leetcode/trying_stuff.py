nums = [1,1,1,0,0,0,1,1,1,1,0]
k = 2

greedy_arr = [0]*(len(nums)+1)
pop_list = []
val = 0
for i in range(1,len(nums)+1):
    if nums[i-1] == 1:
        val+=1
    else:
        pop_list.append(val)
        val = 0
        if len(pop_list) > k:
            greedy_arr[i] =  greedy_arr[i] - pop_list.pop(0) - 1
    greedy_arr[i] += greedy_arr[i-1] + 1

print(greedy_arr)