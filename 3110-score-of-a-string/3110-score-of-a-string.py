class Solution:
    def scoreOfString(self, s: str) -> int:
        total = 0
        for i in range(len(s)-1):
            char1 = ord(s[i])
            char2 = ord(s[i+1])

            total += abs((abs(char1) - abs(char2)))
            
        return total 