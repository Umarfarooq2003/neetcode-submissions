class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        longest=0
        for i in nums:
            if i-1 not in nums:
                current=1
                while i+current in nums:
                    current+=1
                longest=max(longest,current)
        return longest