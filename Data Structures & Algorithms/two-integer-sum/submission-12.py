class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        out = []
        seen = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen:
                out.append(seen[need])
                out.append(i)
            else:
                seen[nums[i]] = i
        return out