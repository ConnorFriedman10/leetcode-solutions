class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # 1. Find the index of the minimum (your findMin, returning l)
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] < nums[r]: r = m      # min is at m or left
            else: l = m + 1                   # min is right of m
        pivot = l

        # 2. Pick the sorted half that could hold target
        if pivot > 0 and nums[0] <= target <= nums[pivot - 1]:
            l, r = 0, pivot - 1               # left half: nums[0..pivot-1]
        else:
            l, r = pivot, len(nums) - 1       # right half: nums[pivot..end]

        # 3. Normal binary search
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target: return m
            if nums[m] < target: l = m + 1
            else: r = m - 1
        return -1