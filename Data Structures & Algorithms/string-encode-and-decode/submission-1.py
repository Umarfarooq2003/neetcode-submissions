class Solution:
    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            x=str(len(i))
            s=s+x
            s=s+"#"
            s=s+i
        return s
    def decode(self, s: str) -> List[str]:
        result=[]
        i=0
        while i<len(s):
            j=s.find("#",i)
            length=int(s[i:j])
            i=j+1
            word=s[i:i+length]
            result.append(word)
            i=i+length
        return result