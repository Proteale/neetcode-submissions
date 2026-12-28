class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      outputList : list[int] = []

      num_dict = {}
      for i in range(len(nums)):
        difference = target - nums[i]
        if difference in num_dict:
            if i < num_dict[difference]:
                outputList.append(i)
                outputList.append(num_dict[difference])
            else:
                outputList.append(num_dict[difference])
                outputList.append(i)
        else:
            num_dict[nums[i]] = i
        
      return outputList
    