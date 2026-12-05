class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {0: 1}
        tot = 0
        count = 0
        for n in nums:
            tot += n
            if tot - k in prefix:
                count += prefix[tot - k]
                prefix[tot - k] += 1
            prefix[tot] = 1

        return count