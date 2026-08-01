class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        count = 0
        m=-1
        for i in range(0, len(s)):
            for j in range(m+1, len(t)):
                if s[i] == t[j]:
                    m = j
                    count+=1
                    break
        if count >= len(s):
            return True
        else:
            return False