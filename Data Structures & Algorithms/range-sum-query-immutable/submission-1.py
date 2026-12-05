class NumArray:
    # 4, 1, 2, 3
    # 0, 4, 5, 7
    def __init__(self, nums: List[int]):
        self.prefix = []
        self.tot = 0
        for n in nums:
            self.prefix.append(tot)
        
    def sumRange(self, left: int, right: int) -> int:
        res = self.prefix[right] - self.prefix[left]
        return res


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)