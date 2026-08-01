class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxStreak = 1
        if len(nums) == 0:
            return 0
        for i in nums:
            streak = 1
            while (i+1) in nums:
                streak +=1
                i+=1
                if maxStreak <= streak:
                    maxStreak = streak
        return maxStreak
