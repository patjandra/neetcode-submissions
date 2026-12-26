class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zeros = 0
        for num in nums:
            if num != 0:
                product *= num
            else:
                zeros += 1


        out = []

        for num in nums:
            if num == 0 and zeros == 1:
                out.append(product)
            elif zeros == 0 and num != 0:
                out.append(product//num)
            else:
                out.append(0)
        return out

                