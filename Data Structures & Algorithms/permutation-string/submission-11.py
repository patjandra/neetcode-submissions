class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_freq = Counter(s1)
        s2_freq = Counter()

        l = 0
        for r in range(len(s2)):
            s2_freq[s2[r]] += 1

            if (r - l + 1) > len(s1):
                s2_freq[s2[l]] -= 1
                l += 1

            if r == 1:
                print(s1_freq, s2_freq)

            if s1_freq == s2_freq:
                return True
        return False