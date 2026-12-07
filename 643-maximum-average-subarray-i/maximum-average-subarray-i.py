class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        s=0
        for i in range(k):
            s+=nums[i]
        max_sum=s
        for i in range(k,len(nums)):
            s=s+nums[i]-nums[i-k]
            max_sum=max(max_sum,s)
        return max_sum/k
        

