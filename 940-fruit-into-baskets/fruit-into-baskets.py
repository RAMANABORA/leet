class Solution:
    def totalFruit(self, nums: List[int]) -> int:
        maxlen = 0
        l = 0
        mpp={}
        n=len(nums)
        for r in range(len(nums)):
            mpp[nums[r]] = mpp.get(nums[r] ,0)+1
            while len(mpp)>2:
                mpp[nums[l]] -= 1
                if mpp[nums[l]] == 0:
                    del mpp[nums[l]]
                l+=1
            maxlen = max(maxlen , r-l+1)
        return maxlen
        

        