class Solution:
    def isPalindrome(self, s: str) -> bool:
        left=0
        rev=""
        for i in s:
            if i.isalnum():
                rev=rev+i
        rev=rev.lower()
        right=len(rev)-1
        while left<right:
            if rev[left]==rev[right]:
                left+=1
                right-=1
            else:
                return False
        return True