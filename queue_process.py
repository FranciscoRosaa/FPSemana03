from collections import deque

words = input()

queue = deque()
for p in words.split():
    queue.appendleft(p)

print(queue)

for p in words.split():
    if 'o' in p or 'O' in p:
        print(p)