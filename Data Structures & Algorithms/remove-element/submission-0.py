class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0  # Pointer for the next valid position
        
        # Iterate through the array with a reader pointer
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
                
        return k  # Returns the count of elements not equal to val
