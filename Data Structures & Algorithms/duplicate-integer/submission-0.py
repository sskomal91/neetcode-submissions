class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Set to look up values in O(1) time
        seen = set()
    
        for num in nums:
            if num in seen:
                return True  # Immediate exit when duplicate is found
            seen.add(num)
        
        return False