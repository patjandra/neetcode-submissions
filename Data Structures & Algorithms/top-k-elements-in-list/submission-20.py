class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create freq map of nums
        # heapify freq map items
        # pop til size k
        # return heap

        freq = [(count, num) for num, count in Counter(nums).items()]
        heapq.heapify(freq)
        while len(freq) > k:
            heapq.heappop(freq)
        
        return [num for count, num in freq]