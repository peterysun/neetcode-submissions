import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        output = []
        hashmap1 = []
        for i in points:
            distance = math.sqrt((i[0])**2+(i[1])**2)
            hashmap1.append([distance,i])
        current = sorted(hashmap1)
        for i in range(0, k):
            output.append(current[i][1])
        print(current)
        return output
