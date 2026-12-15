# Valid Parentheses — LeetCode #20 (Easy)
# https://leetcode.com/problems/valid-parentheses/
# OA version: "The Warehouse Robot's Loading Plan" (crates = brackets, lids = closing brackets)
#
# Pattern: stack of what's still open. The top = the crate the robot is currently inside.
#   opener  → push
#   closer  → stack empty? False · top matches? pop · else False
#   end     → valid only if nothing is left open
#
# Time:  O(n) — each character pushed/popped at most once
# Space: O(n) — worst case all openers, e.g. "(((("
#
# Bugs I hit: looped over `stack` instead of `s` (→ returned None / null);
# final check indented inside the loop; a closer on an empty stack was silently ignored.


class Solution:
    def isValid(self, s: str) -> bool:
        OPEN_BRACKET = '('
        CLOSED_BRACKET = ')'
        OPEN_SQUARE = '['
        CLOSED_SQUARE = ']'
        OPEN_BRACES = '{'
        CLOSED_BRACES = '}'

        OPEN = ['{', '[', '(']
        CLOSED = [')', ']', '}']

        stack = []
        for parn in s:
            if parn in OPEN:
                stack.append(parn)
            if parn in CLOSED:
                if not stack:
                    return False
                if stack[-1] == OPEN_BRACKET and parn == CLOSED_BRACKET:
                    stack.pop()
                elif stack[-1] == OPEN_BRACES and parn == CLOSED_BRACES:
                    stack.pop()
                elif stack[-1] == OPEN_SQUARE and parn == CLOSED_SQUARE:
                    stack.pop()
                else:
                    return False
        if not stack:
            return True
        return False


if __name__ == "__main__":
    f = Solution().isValid
    for plan, expected in [("()", True), ("()[]{}", True), ("([{}])", True), ("(]", False),
                           ("([)]", False), ("((", False), (")", False), ("][", False), ("())(", False)]:
        print(plan, f(plan), expected)
