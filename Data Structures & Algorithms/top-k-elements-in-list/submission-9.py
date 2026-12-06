class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        count = [[] for _ in range(len(nums) + 1)]
        res = []
        
        for i, n in enumerate(nums):
            freq[n] = freq.get(n, 0) + 1
        for num, ct in freq.items():
            count[ct].append(num)
        
        for arr in reversed(count):
            for x in arr:
                res.append(x)
                if len(res) == k:
                    return res