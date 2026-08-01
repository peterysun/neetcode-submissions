class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = []
        for i in range(0, len(temperatures)):
            counter = 0
            for j in range(i, len(temperatures)):
                if temperatures[i] < temperatures[j]:
                    result.append(counter)
                    break
                elif temperatures[i] >= temperatures[j]:
                    counter += 1
                    if j == (len(temperatures)-1):
                        result.append(0)
        return result
                    