class Solution:
    def rob(self, nums: List[int]) -> int:
        # ideas
            # 2 decisions (binary DP)
                # rob this house -> can't rob either house to the side
                # leave this house -> consider robbing each house to the side

        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]

        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(dp[0], nums[1])

        for i in range(2, len(nums)):
            # Max of (1) skipping this house or (2) robbing this house
            dp[i] = max(dp[i-1], nums[i] + dp[i-2])

        return dp[-1]