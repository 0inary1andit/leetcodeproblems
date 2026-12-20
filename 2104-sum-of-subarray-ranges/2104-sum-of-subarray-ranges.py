class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = 0

        
        stack = []
        for right in range(n + 1):
            cur = nums[right] if right < n else float("inf")
            while stack and nums[stack[-1]] <= cur:
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total += nums[mid] * (mid - left) * (right - mid)
            stack.append(right)

        stack = []
        for right in range(n + 1):
            cur = nums[right] if right < n else float("-inf")
            while stack and nums[stack[-1]] >= cur:
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total -= nums[mid] * (mid - left) * (right - mid)
            stack.append(right)

        return total