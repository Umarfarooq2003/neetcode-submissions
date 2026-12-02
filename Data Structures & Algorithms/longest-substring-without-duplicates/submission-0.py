class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        window_size=0
        freq={}
        for right in range(len(s)):
            while s[right] in freq:
                freq.pop(s[left])
                left+=1
            freq[s[right]]=freq.get(s[right],0)+1
            window_size=max(window_size,right-left+1)
        return window_size