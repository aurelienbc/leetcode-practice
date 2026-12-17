# LeetCode 11 — Container With Most Water (Medium)
# Approach: Two pointers starting from both ends, always moving the shorter line inward,
#           with early pruning when the taller line can no longer beat the best area.
# Complexity: Time O(n) | Space O(1)

class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        best = 0

        while left < right:
            hl = height[left]
            hr = height[right]
            d = right - left

            current_area = min(hl, hr) * d
            best = max(best, current_area)

            if hl < hr:
                left += 1
                # Pruning: even at max remaining width, hr cannot beat best
                if hr * (d - 1) < best:
                    right -= 1
            else:
                right -= 1
                if hl * (d - 1) < best:
                    left += 1

        return best