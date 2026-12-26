class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # have a hashmap where each pair is an a sorted anagram and its sublist
        # "".join(sorted(string))
        sublists = defaultdict(list)

        for s in strs:
            sublists["".join(sorted(s))].append(s)

        return list(sublists.values())