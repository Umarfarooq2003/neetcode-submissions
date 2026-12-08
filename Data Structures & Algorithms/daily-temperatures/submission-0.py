class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        temp=temperatures
        result=[0]*len(temp)
        stack=[]
        for i in range(len(temp)):
            while stack and temp[i]>temp[stack[-1]]:
                prev=stack.pop()
                result[prev]=i-prev
            stack.append(i)
        return result