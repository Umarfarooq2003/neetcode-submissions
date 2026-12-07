class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        arr=[]
        for i in tokens:
            if i in "+-*/":
                b=arr.pop()
                a=arr.pop()
                if i in "+":
                    arr.append(a+b)
                elif i in "*":
                    arr.append(a*b)
                elif i in "-":
                    arr.append(a-b)
                elif i in "/":
                    arr.append(int(a/b))
            else:
                arr.append(int(i))
        return arr[-1]
