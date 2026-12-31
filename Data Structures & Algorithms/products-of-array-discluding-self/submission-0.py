class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        L = len(nums)

        left , right = [1] * L, [1] * L
        for i in range(1, L):
            left[i] = left[i-1] * nums[i-1]            
        for i in range(L-2, -1, -1):
            right[i] = right[i+1] * nums[i+1]
    
        return [x*y for (x,y) in zip(left, right)]
        