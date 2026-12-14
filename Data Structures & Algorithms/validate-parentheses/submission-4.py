class Solution:
    def isValid(self, s: str) -> bool:
        x=0
        y=len(s)-1
        z = []
        d = ["(", "[", "{"]
        e = {")":"(", "]":"[", "}":"{"}
        for i in range(0, len(s)):
            if s[i] in d:
                z.append(s[i])
            elif z and e[s[i]] == z[-1]:
                z.pop()
            else:
                return False
        return len(z) == 0
            
            
