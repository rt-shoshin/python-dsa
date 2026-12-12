class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        size = len(nums)

        for i in range(size):
            search = target - nums[i]
            if search in map:
                j = map[search]
                return [j,i]
            map[nums[i]] = i
        