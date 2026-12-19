class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers)-1
        while i<j:
            res = numbers[i]+numbers[j]
            if target > res:
                i +=1
            elif target< res:
                j -= 1
            else:
                return [i+1, j+1]