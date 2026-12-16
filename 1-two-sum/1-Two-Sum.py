class Solution(object):
    def twoSum(self, nums, target):
        first = 0
        second = 0
        for index, char in enumerate(nums):
            diff = target - char
            if diff in nums:
                first = index
                second = nums.index(diff)
                if first != second: return [first, second]
            else:
                continue
        return [first, second]
        