class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # construct prefix and suffix arrays (rolling product)
        # each prefix index says product from the left of current position
        # each suffix index says product from the right of current position
        # multiply each index of prefix and suffix to produce output array

        # [1, 1, 2, 8] n [48, 24, 6, 1] == [48, 24, 12, 8]

        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        # build prefix
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i - 1]
        
        # build suffix
        for i in range(len(nums)-2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]

        # build product array
        product_array = []
        for i in range(len(nums)):
            product_array.append(prefix[i] * suffix[i])
        
        return product_array