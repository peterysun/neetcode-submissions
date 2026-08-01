class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        maxStreak = 1
        if len(nums) == 0:
            return 0
        for i in num_set:
            streak = 1
            while (i+1) in num_set:
                streak +=1
                i+=1
                if maxStreak <= streak:
                    maxStreak = streak
        return maxStreak
