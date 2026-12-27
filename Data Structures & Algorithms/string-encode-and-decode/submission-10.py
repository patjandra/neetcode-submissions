class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""

        encoded = []
        for s in strs:
            encoded.append(str(len(s)) + "#" + s)
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        decoded = []
        length = len(s)
        i = 0

        while i < length:
            l = 0
            while s[i] != "#":
                l *= 10
                l += int(s[i])
                i += 1
            i += 1
            decoded.append(s[i:i+l])
            i += l
        
        return decoded