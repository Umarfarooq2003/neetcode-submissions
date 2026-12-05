class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq={}
        left=0
        max_ch=0
        len_str=0
        for right in range(len(s)):
            freq[s[right]]=freq.get(s[right],0)+1
            window_length=right-left+1
            max_ch=max(max_ch,freq[s[right]])
            if (window_length-max_ch)>k:
                freq[s[left]]-=1
                left+=1
            len_str=max(len_str,right-left+1)
        return len_str