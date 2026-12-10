
stack = []

def push(stack, item):
    stack.append(item)

def pop(stack):
    if not stack:
        return None
    return stack.pop()

def peek(stack):
    if not stack:
        return None
    return stack[-1]


push(stack, 10)
push(stack, 20)
push(stack, 30)

print("Stack:", stack)
print("Top element:", peek(stack))
print("Popped element:", pop(stack))
print("Stack after popping:", stack)
