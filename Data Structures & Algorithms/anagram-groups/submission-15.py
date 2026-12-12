class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c) - ord('a')] +=1;
            key = tuple(count)
            if key in dic:
                dic[key].append(s)
            else:
                dic[key] = [s]
        return list(dic.values())
            