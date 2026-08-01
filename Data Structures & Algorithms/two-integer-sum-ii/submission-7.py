class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        soln = []
        for i in range(0, len(numbers)):
            for j in range(i, len(numbers)):
                if (numbers[i] + numbers[j] == target) and (numbers[i] != numbers[j]) and (numbers[i] < numbers[j]):
                    soln.append(i+1)
                    soln.append(j+1)
        return soln