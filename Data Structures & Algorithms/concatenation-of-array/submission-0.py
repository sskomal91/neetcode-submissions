class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        n = len(nums)
        # Pre-allocate a list of the correct size with placeholders
        result = [0] * (n * 2)
    
        # Single pass population
        for i in range(n):
            result[i] = nums[i]
            result[i + n] = nums[i]
        
        return result
