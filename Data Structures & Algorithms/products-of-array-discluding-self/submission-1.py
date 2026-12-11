class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        dp = [0] * n
        dpRev = [0] * n
        dp[0] = nums[0]
        dpRev[n-1] = nums[n-1]
        for i in range(1, n):
            dp[i] = nums[i] * dp[i-1]
            dpRev[n-i-1] = nums[n-1-i] * dpRev[n-i]

        output = [0] * n
        output[0] = dpRev[1]
        output[n-1] = dp[n-2]
        for i in range(1, n-1):
            output[i] = dp[i-1] * dpRev[i+1]
        return output