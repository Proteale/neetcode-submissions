class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_frequency = {}
        for num in nums:
            if num in num_frequency:
                num_frequency[num] += 1
            else: 
                num_frequency[num] = 1
        num_sorted = sorted(num_frequency, key = num_frequency.get)
        ret_list = []
        while len(ret_list) < k:
            ret_list.append(num_sorted.pop())

        return ret_list