class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {};
        for c in strs:
            sorted_str = "".join(sorted(c))
            if sorted_str in dic:
                dic[sorted_str].append(c)
            else:
                dic[sorted_str] = []
                dic[sorted_str].append(c)
        return list(dic.values())