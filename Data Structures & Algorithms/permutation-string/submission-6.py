class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        countS1 = [0]*26
        for c in s1:
            countS1[(ord(c) - ord('a'))] += 1
        
        countS2 = [0]*26
        for c in s2[0: len(s1)]:
            countS2[ord(c)-ord('a')] +=1
        if countS1 == countS2:
            return True

        l=0
        r = len(s1)
        while r < len(s2):
            countS2[ord(s2[r])-ord('a')] +=1
            countS2[ord(s2[l]) - ord('a')] -=1
            l +=1
            r +=1
            if countS1 == countS2:
                return True
        return False



