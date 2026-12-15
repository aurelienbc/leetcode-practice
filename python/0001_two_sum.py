# LeetCode 1 — Two Sum (Easy)
# Approach: Single-pass hash map storing {value: index} for O(1) complement lookup
# Complexity: Time O(n) | Space O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i

        return []