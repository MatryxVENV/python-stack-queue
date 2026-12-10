from collections import deque

queue = deque()

def enqueue(queue, item):
    queue.append(item)

def dequeue(queue):
    if not queue:
        return None
    return queue.popleft()

def isempty(queue):
    return len(queue) == 0

enqueue(queue, 10)
enqueue(queue, 20)
enqueue(queue, 30)

print("Queue:", queue)
print("First element:", dequeue(queue))
print("Queue after removal:", queue)
print("Is queue empty:", isempty(queue))
