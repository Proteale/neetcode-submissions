class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        num_storage = set()
        for num in nums:
            if num in num_storage:
                num_storage.discard(num)
            else:
                num_storage.add(num)
        return num_storage.pop()