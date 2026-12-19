# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")

def solution(A):
    # Implement your solution here
    if len(A) == 1:
        return A[0]
    seen = set()
    for n in A:
        if n in seen:
            seen.remove(n)
            continue
        seen.add(n)
    return seen.pop()

        
