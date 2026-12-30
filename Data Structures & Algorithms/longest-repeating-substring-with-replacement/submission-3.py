class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = r = 0
        longest = 0
        most_frequent = 0
        freq = defaultdict(int) # char : freq in window

        while r < len(s):
            freq[s[r]] += 1

            if freq[s[r]] > most_frequent:
                most_frequent = freq[s[r]]

            if (r - l + 1) - most_frequent > k:
                freq[s[l]] -= 1
                l += 1

            longest = max(longest, (r - l + 1))
            r += 1
        
        return longest