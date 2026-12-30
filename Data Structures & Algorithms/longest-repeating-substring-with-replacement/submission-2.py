class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # sliding window
        # track frequencies
        # check if window size - most frequent > k

        l = r = 0
        longest = 0
        freq = defaultdict(int) # char : freq in window

        while r < len(s):
            freq[s[r]] += 1

            if (r - l + 1) - max(freq.values()) > k:
                freq[s[l]] -= 1
                l += 1

            longest = max(longest, (r - l + 1))
            r += 1
        
        return longest