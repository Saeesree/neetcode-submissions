class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""
        
        countT = {}
        for c in t:
            countT[c] = countT.get(c, 0)+1
        
        window = {}
        res, resLen = [-1, -1], float("Infinity")
        have, need = 0, len(countT)
        l = 0

        for r in range(len(s)):
            c = s[r]
            window[c] = window.get(c, 0)+1

            if c in countT and countT[c] == window[c]:
                have +=1
            
            while have == need:
                if r-l+1 < resLen:
                    res = [l, r]
                    resLen = r-l+1
                
                window[s[l]] -=1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -=1
                l +=1
        l, r = res
        return s[l:r+1] if resLen != float("Infinity") else ""



        