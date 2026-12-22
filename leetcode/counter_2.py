import time
import threading

def time_cnt(func):
    ctr_call = 0
    def cnt():
        nonlocal ctr_call
        start = time.perf_counter()
        func()
        print("time: ",time.perf_counter()-start)
        ctr_call+=1
        print("called: ",ctr_call)
    return cnt

@time_cnt
def count_sts():
    ctr = 0
    for i in range(1,10**6+1):
        ctr+=1

@time_cnt
def count_sts_2():
    ctr = 0
    for i in range(1,10**6+1):
        ctr+=1

count_sts()
count_sts_2()
count_sts()
count_sts_2()