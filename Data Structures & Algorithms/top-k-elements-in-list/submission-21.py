class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [(count, num) for num, count in Counter(nums).items()]
        heap = []

        for item in freq:
            heapq.heappush(heap, item)
            
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [num for count, num in heap]