def solution(C):
    best = 0
    if set(C) == {0}:
        return 0
    
    for h in range(len(C)+1):
        result = len([ i for i in C if i >= h])
        if result >= h:
            best = h
    return best


if __name__ == "__main__":
    print(solution([0, 1, 3, 5, 6]))   # 3
    print(solution([1, 2, 100]))       # 2
    print(solution([0, 0, 0]))         # 0
    print(solution([10, 10, 10, 10]))  # 4