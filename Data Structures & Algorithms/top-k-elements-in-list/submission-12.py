class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        res = []
        for num in nums:
            count[num] = count.get(num, 0)+1
        bucket = [[]for _ in range(len(nums)+1)]

        for num, freq in count.items():
            bucket[freq].append(num)
        
        for s in range(len(bucket)-1, 0, -1):
            for c in bucket[s]:
                res.append(c)
                if len(res) == k:
                    return res
              



