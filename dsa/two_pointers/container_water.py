# Container With Most Water — LeetCode #11 (Medium)
# https://leetcode.com/problems/container-with-most-water/
#
# height[i] is a vertical line at position i. Pick 2 lines; return the most water
# the container can hold. Lines in between are ignored.
#
# Pattern: two pointers (opposite ends), array NOT sorted.
#   area = (right - left) * min(height[left], height[right])
#   Move the SHORTER line: it can never do better with anything inside
#   (width shrinks, height is capped by it), so it's safe to throw away.
#
# Time:  O(n) — each step moves one pointer inward, at most n-1 steps
# Space: O(1) — only left, right, best


def maxArea(height: list[int]) -> int:
    best = 0
    left = 0
    right = len(height) - 1

    while left < right:
        best = max(min(height[left], height[right]) * (right - left), best)
        if height[left] < height[right]:
            # the left line is the short one: hope to find a taller one
            left += 1
        else:
            right -= 1
    return best


if __name__ == "__main__":
    print(maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
    print(maxArea([1, 1]))                       # 1
    print(maxArea([4, 3, 2, 1, 4]))              # 16
    print(maxArea([1, 2, 1]))                    # 2
    print(maxArea([8, 7, 2, 1]))                 # 7
