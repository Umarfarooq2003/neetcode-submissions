import math
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        seen=[]
        arr=[]
        for i in range(len(position)):
            time=(target-position[i])/speed[i]
            arr.append([position[i],time])
        arr.sort(reverse=True)
        for i,j in arr:
            if len(seen)==0 or j>seen[-1]:
                seen.append(j)
        return len(seen)

