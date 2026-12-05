class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        tot = sum(nums)
        lsum = 0
        for i, n in enumerate(nums):
            rsum = tot - lsum - n
            if rsum == lsum:
                return i
            lsum += n
        return -1
        
