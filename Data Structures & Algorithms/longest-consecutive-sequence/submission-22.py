class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums) # O(N) to build
        max_streak = 0

        for num in num_set:
            # Check if 'num' is the START of a sequence
            # (If num-1 is in the set, this isn't the start!)
            if num - 1 not in num_set:
                current_num = num
                current_streak = 1

                # Count how long this sequence goes
                while current_num + 1 in num_set:
                    current_num += 1
                    current_streak += 1

                max_streak = max(max_streak, current_streak)

        return max_streak