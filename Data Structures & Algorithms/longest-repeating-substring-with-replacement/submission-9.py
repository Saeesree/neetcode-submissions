class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = r = 0
        maxf = 0
        res = 0
        count = {}

        while r < len(s):
            c = s[r]
            count[c] = count.get(c, 0)+1
            maxf = max(maxf, count[c])

            if (r-l+1) - maxf > k:
                count[s[l]] = count.get(s[l]) -1
                l+=1
            res = max(res, r-l+1)
            r+=1
        return res

        