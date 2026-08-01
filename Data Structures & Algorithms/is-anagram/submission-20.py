class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            s1 = sorted(s)
            t1 = sorted(t)
            count = 0
            for i in range(0, len(s)):
                if s1[i] == t1[i]:
                    count+=1
            if count == len(s):
                return True
            else:
                return False
        return False