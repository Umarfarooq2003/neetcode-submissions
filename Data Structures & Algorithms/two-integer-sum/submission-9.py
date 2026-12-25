class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq={}
        for i in range(len(nums)):
            needed=target-nums[i]
            if needed not in freq:
                freq[nums[i]]=freq.get(nums[i],i)
            else:
                return [freq[needed],i]
        return -1
            