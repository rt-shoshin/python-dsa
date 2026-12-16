class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        times = nums.count(val)
        size = len(nums)

        # print(times)
        if (times > 0):
            for i in range(times):
                idx = nums.index(val, 0, size - i)
                # print(idx)
                nums[idx], nums[size-1-i] = nums[size-1-i], nums[idx]
                # print(nums)
            return size-times
        else:
            return size