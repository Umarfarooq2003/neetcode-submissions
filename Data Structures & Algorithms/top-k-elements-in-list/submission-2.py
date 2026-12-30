import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        heap=[]
        for i,j in freq.items():
            heapq.heappush(heap,(j,i))
        result=[]
        for i in heap:
            while len(heap)>k:
                heapq.heappop(heap)
        for i,j in heap:
            result.append(j)   
        return result