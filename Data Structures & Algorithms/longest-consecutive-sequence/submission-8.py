class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # check if num - 1 exists
        # if exists, not a starter, continue
        # not exists, is a starter, scan rest of list to find sequence

        if not nums:
            return 0

        check = set(nums)
        longest = 0
        
        for num in check:
            if num - 1 in check:
                continue
            
            curr = num
            count = 1
            while curr + 1 in check:
                count += 1
                curr += 1

            longest = max(longest, count)

        return longest