class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # fixed sliding window of size len(s1)
        l1, l2 = len(s1), len(s2)

        if l1 > l2:
            return False
        
        s1 = sorted(s1)
        s1_freq = Counter(s1)

        for i in range(l2):
            if s1_freq == Counter(s2[i: i + l1]):
                return True
        
        return False