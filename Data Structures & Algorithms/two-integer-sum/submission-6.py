class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums = set(nums)
        size = len(nums)
        for i in range(size-1):
            search = target - nums[i]
            if search in nums[i+1 : size]:
                j = nums.index(search, i+1)
                return [i, j] if i < j else [j,i]
        