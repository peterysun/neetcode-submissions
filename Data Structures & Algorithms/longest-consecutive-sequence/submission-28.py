class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sortNums = sorted(nums)
        if len(nums) == 0:
            return 0
        printList = [sortNums[0]]
        maxList = [sortNums[0]]
        for i in range(0,len(sortNums)-1):
            if sortNums[i+1] + sortNums[i] == 1 or sortNums[i+1] - sortNums[i] == 1:
                printList.append(sortNums[i+1])
                if len(maxList) <= len(printList):
                    maxList = printList
            elif (sortNums[i] == sortNums[i+1] == -1) or (sortNums[i] == -1 and sortNums[i+1] == 1):
                printList = []
            elif sortNums[i+1] + sortNums[i] == 0 or sortNums[i+1] - sortNums[i] == 0:
                continue
            else:
                printList = [sortNums[i]]
        print(maxList)
        return len(maxList)

        
                