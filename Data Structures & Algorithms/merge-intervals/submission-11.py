class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        intervals.sort()

        for i in range(len(intervals)):
            if i == 0:
                res.append(intervals[i])
                continue
            
            if res[-1][1] >= intervals[i][0]:
                res[-1][1] = max(res[-1][1], intervals[i][1])
                continue

            res.append(intervals[i])

        return res