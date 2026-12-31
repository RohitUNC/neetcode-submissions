class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        L = len(nums)

        right = [1] * L
        left = [1] * L
        pre = 1
        for i in range(L-2, -1, -1):
            right[i] = right[i+1] * nums[i+1]
        
        for i in range(0, L):
            left[i] = pre * right[i]            
            pre = pre * nums[i]
        
    
        return left
        