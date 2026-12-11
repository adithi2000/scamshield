# Contains Duplicate — LeetCode #217 (Easy)
# https://leetcode.com/problems/contains-duplicate/
#
# Given a list of integers nums, return True if any value appears at least twice,
# and False if every element is distinct.
#
# Pattern: hash set — "have I seen this value before?"

# Time: O(n^2) — every element is compared with every other element (nested loop)
def contains_duplicate_brute_force(nums):
    for n in nums:
        count = 0
        for m in nums:
            if n == m:
                count += 1
                if count > 1:
                    return True
    return False

# Time: O(n) — one pass; each dict lookup/insert is O(1) on average
def contains_duplicate(nums):
    count_dict ={}
    for n in nums:
        x = count_dict.get(n,0)
        count_dict[n] = x+1
        if count_dict[n] > 1:
            return True
    return False

# Time: O(n) — one pass; each set lookup/add is O(1) on average; stops at the first duplicate
def contains_duplicate_diff(nums):
    count = set()
    for n in nums:
        if n in count:
            return True
        count.add(n)
    return False

def contains_duplicate_set(nums): #len itself is O(n)
    if len(set(nums)) == len(nums):
        return False
    return True 

if __name__ == "__main__":
    print(contains_duplicate_brute_force([1,2,3,4]))
    print(contains_duplicate_brute_force([1,2,3,1]))
    print(contains_duplicate_brute_force([1,1,1,3,3,4,3,2,4,2]))
    print(contains_duplicate([1,2,3,4]))
    print(contains_duplicate([1,2,3,1]))
    print(contains_duplicate([1,1,1,3,3,4,3,2,4,2]))
    print(contains_duplicate_set([1,2,3,4]))
    print(contains_duplicate_set([1,2,3,1]))
    print(contains_duplicate_set([1,1,1,3,3,4,3,2,4,2]))
    # unsorted, no duplicates — catches the list(set(nums)) ordering bug
    print(contains_duplicate_brute_force([3,1,2]))
    print(contains_duplicate([3,1,2]))
    print(contains_duplicate_diff([3,1,2]))
    print(contains_duplicate_set([3,1,2]))
        
    
