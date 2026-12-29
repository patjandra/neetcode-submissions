class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # two pointer sliding window
        # expand while no duplicates
        # if duplicate found, compute length and compare

        longestSubstring = 0
        seen = set()
        l = r = 0

        while r < len(s):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1

            seen.add(s[r])
            r += 1

            currSubstring = r - l
            longestSubstring = max(longestSubstring, currSubstring)
        
        return longestSubstring