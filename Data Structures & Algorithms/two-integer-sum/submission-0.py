class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Create a dynamic hash map (dictionary)
        # It maps: number_value -> index
        hash_map = {}
        
        # Iterate through the array once
        for i, num in enumerate(nums):
            complement = target - num
            
            # Look up the complement in our hash map (O(1) average time)
            if complement in hash_map:
                # Found the pair! Return their indices
                return [hash_map[complement], i]
            
            # If not found, store the current number and its index
            hash_map[num] = i
            
        # Fallback if no solution is found (though LeetCode guarantees one)
        return [-1, -1]
