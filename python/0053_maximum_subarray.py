class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        """
        Prefix-sum approach (LeetCode 53 - Maximum Subarray).

        Time Complexity:  O(n)
        Space Complexity: O(1)
        """
        curr_sum = 0
        low = 0                 
        best = float("-inf")    

        for num in nums:
            curr_sum += num

            if curr_sum - low > best:
                best = curr_sum - low

            if curr_sum < low:
                low = curr_sum

        return best