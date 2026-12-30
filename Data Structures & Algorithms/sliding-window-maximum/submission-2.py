class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maxElems = []
        heap = []

        for r in range(len(nums)):
            heapq.heappush(heap, (-nums[r], r))

            # if elements are outside of window, remove
            l = r - k + 1
            while heap and heap[0][1] < l:
                heapq.heappop(heap)
            
            # once window contains k elements, can append
            if r >= k - 1:
                maxElems.append(-heap[0][0])

        return maxElems