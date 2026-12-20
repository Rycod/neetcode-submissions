class Solution:
    def findMin(self, nums: list[int]) -> int:
        l,r = 0, len(nums)-1
        m = (l+r)//2
        while l < r:
            m = (l+r+1)//2
            if nums[m] < nums[r] and nums[m] < nums[l]:
                r = m
            elif nums[m] > nums[r]:
                l = m
            else:
                r = m - 1
        # print(l,m,r)
        return min(nums[l],nums[m])