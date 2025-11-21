from collections import deque

nums = list(map(int, input().split()))

stack = deque(nums)

print(stack)

while stack:
    n = stack.pop()
    print(n ** 2)