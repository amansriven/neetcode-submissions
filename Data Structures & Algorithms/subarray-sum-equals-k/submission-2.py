class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {0 : 1}
        tot = count = 0

        for num in nums:
            tot += num
    
            if tot - k in prefix:
                count += prefix[tot - k]
            prefix[tot] = prefix.get(tot, 0) + 1
        return count