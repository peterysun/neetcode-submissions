class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        soln = []
        nums = sorted(nums)
        for i in range(0, len(nums)):
            for j in range(i+1, len(nums)):
                for k in range(j+1, len(nums)):
                    temp = []
                    if nums[i] + nums[j] + nums[k] == 0:
                        temp.append(nums[i])
                        temp.append(nums[j])
                        temp.append(nums[k])
                        if temp not in soln:
                            soln.append(temp)
        return soln