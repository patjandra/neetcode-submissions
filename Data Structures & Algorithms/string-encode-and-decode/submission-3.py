class Solution:

    def encode(self, strs: List[str]) -> str:
        # iterate strs
        # continue adding len + # + s to return string
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        return encoded

    def decode(self, s: str) -> List[str]:
        print(s)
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