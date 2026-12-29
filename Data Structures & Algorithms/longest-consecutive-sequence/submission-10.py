class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0

        for num in seen:
            curr = num
            length = 1

            if num - 1 not in seen:
                while curr + 1 in seen:
                    curr += 1
                    length += 1
            
                longest = max(longest, length)

        return longest