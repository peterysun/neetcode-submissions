class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        soln = []
        for i in range(0, len(numbers)):
            for j in range(i+1, len(numbers)):
                if (numbers[i] + numbers[j] == target):
                    soln.append(i+1)
                    soln.append(j+1)
        return soln