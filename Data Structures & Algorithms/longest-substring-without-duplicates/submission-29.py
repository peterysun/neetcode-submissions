class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        newChar = []
        maxChar = 0
        for i in range(0, len(s)):
            if s[i] not in newChar:
                newChar.append(s[i])
            else:
                if len(newChar) > maxChar:
                    maxChar = len(newChar)
                index = newChar.index(s[i])
                newChar = newChar[index + 1:] 
                newChar.append(s[i])
        return max(maxChar, len(newChar))