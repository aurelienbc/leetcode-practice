# LeetCode 3 — Longest Substring Without Repeating Characters (Medium)
# Approach: Sliding window with a hash set to track unique characters in the current window
# Complexity: Time O(n) | Space O(min(n, k)) where k is the charset size


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        n = len(s)
        left = 0
        right = 1
        visited = {s[0]}
        max_len = 1

        while right < n:
            sr = s[right]
            if sr not in visited:
                visited.add(sr)
                right += 1
                max_len = max(len(visited), max_len)
            else:
                while sr in visited:
                    visited.remove(s[left])
                    left += 1

        return max_len