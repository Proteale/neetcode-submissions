class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        num_storage = {}
        for num in nums:
            if num in num_storage:
                num_storage[num] += 1
            else:
                num_storage[num] = 1
        for key in num_storage:
            if num_storage[key] == 1:
                return key
        