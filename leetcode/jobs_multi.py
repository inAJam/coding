jobs = []
max_threads = ??

1 job in a thread
ends signal

monitor - > threads active -> ???

iterate over jobs

monitor -> thread free from the top of the stack
    pick from jobs, assign

sleep, running, wait

thread() -> wait()

waiting() thread -> ?

monitor -> check for job, -> send to any waiting threads 