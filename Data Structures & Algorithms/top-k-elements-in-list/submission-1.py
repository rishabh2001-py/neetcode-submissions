from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create a counter first 
        count_map = Counter(nums)

        min_heap = []
        for key,value in count_map.items():
            heapq.heappush(min_heap,(value,key))
        # if heapgrows beyond k pop top element which anyway is minimum in heap
            if len(min_heap) > k :
                heapq.heappop(min_heap)
        
        return [key for value,key in min_heap]

        