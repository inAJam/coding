import time
import threading

def time_cnt(func):
    def cnt():
        start = time.perf_counter()
        func()
        print("time: ",time.perf_counter()-start)
    
    return cnt

@time_cnt
def count_sts():
    ctr = 0
    for i in range(1,10**6+1):
        ctr+=1

def count_sts_mult(num):
    for i in range(1,num//2):
        ctr+=1

@time_cnt
def mult():
    t1 = threading.Thread(target=count_sts_mult,args=(5*10**5+1,))
    t2 = threading.Thread(target=count_sts_mult,args=(5*10**5+1,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    print(ctr)

ctr = 0
count_sts()
mult()