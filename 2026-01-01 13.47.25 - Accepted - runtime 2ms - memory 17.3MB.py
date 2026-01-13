class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        result = 0
        left, right = 0, len(nums) - 1
        
        while left < right:
            # Concatenate first and last elements
            concat = int(str(nums[left]) + str(nums[right]))
            result += concat
            left += 1
            right -= 1
        
        # If there's a middle element left
        if left == right:
            result += nums[left]
        
        return result