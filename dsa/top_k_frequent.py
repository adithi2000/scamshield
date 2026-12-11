# Top K Frequent Elements — LeetCode #347 (Medium)
# https://leetcode.com/problems/top-k-frequent-elements/
#
# Given an integer list nums and an integer k, return the k most frequent elements,
# in any order. The answer is guaranteed to be unique.
#
# Pattern: hashing (count) + bucket sort  (alternative: heap)

def topKFrequent(nums: list[int], k: int) -> list[int]:
    count = {}
    for n in nums:
        count[n] = count.get(n,0)+1
    bucket = {}
    for i,j in count.items():
        key = bucket.get(j)
        if key is None:
            bucket[j] = [i]
        else:
            bucket[j].append(i)
    result = []
    for i in range(len(nums),0,-1):
        if i in bucket and k > 0:
            result.extend(bucket[i])
    return result[:k]
if __name__ == "__main__":
    print(topKFrequent([1,2,1,2,1,2,3,1,3,2],2))

