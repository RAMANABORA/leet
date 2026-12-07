class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        csum = 0
        minl = float('inf')
        s = 0
        for i in range(len(nums)):
            csum += nums[i]
            while csum >= target:
                minl = min(minl , i-s+1)
                csum -= nums[s]
                s+=1
        if minl != float('inf'):
            return minl
        return 0

            
