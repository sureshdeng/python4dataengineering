from collections import deque
# deque is double ended list that can efficiently add and remove from the both end
dq = deque([1,2,3,4])
dq.append(4)
dq.appendleft(0)
print(dq)
dq.pop()
print(dq)
dq.popleft()
print(dq)
print(type(dq))

print(dq[1])



recent = deque(maxlen=3)
for x in [1,2,3,4,5,6,7]:
    recent.append(x)
print(recent)
# maxlen is the killer feature 
# neve manage the size 
# perfect fo last 100 lines log or moving averages
# fifo queue
queue = deque(["job1", "job2"])
queue.append("job3")
next_job = queue.popleft()
print(next_job)

print(queue)



# sliding window
window = deque(maxlen=3)
for price in [10, 12,11,15,14]:
    window.append(price)
    print(list(window), "avg:", sum(window)/ len(window))


from collections import Counter, deque, defaultdict
print("#############EXCERCISE#########################")
events = ["INFO", "ERROR", "INFO", "WARN", "ERROR", "INFO", "ERROR"]
counts =  Counter(events)
print("Occurances", counts)

window = deque(maxlen=3)
for x in events:
    window.append(x)
    print(window)

positions = defaultdict(list)
for i, level in enumerate(events):
    positions[level].append(i)



print(dict(positions))
