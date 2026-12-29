class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort [-4, -1, -1, 0, 1, 2]
        # loop through sorted list
        # on current int, take left and right of remaining sublist
        # if sum to 0, add to output list, increment left til its different
        # if less than zero, increment left til its different
        # if greater than zero, decrement right til its different
        # return output list

        [-1, -1, 0, 1]

        out = []

        nums.sort()

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            l, r = i + 1, len(nums) - 1
            while l < r:
                curr = nums[i] + nums[l] + nums[r]

                if curr == 0:
                    out.append([nums[i], nums[l], nums[r]])

                if curr <= 0:
                    while l < r and nums[l] == nums[l + 1]:
                        l += 1
                    l += 1

                if curr >= 0:
                    while l < r and nums[r] == nums[r - 1]:
                        r -= 1
                    r -= 1

        return out