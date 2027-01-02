class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # monotonically decreasing stack, store (temp, idx)
        # while larger than top of stack, pop and calculate
        # else, add to stack

        result = [0] * len(temperatures)
        stack = []

        for idx, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                old_temp, old_idx = stack.pop()
                result[old_idx] = idx - old_idx
            
            stack.append((temp, idx))
        
        return result