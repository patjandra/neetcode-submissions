class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l1, l2 = list(s), list(t)
        l1.sort()
        l2.sort()
        return l1 == l2