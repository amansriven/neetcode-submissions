class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort so we can easily find overlapping intervals 
        intervals.sort(key=lambda i: i[0])
        res = []

        for i in range(len(intervals)):
            if i == 0:
                res.append(intervals[i])
                continue
            if intervals[i][0] <= res[-1][1]:
                res[-1][1] = max(intervals[i-1][1], intervals[i][1])
                continue
            res.append(intervals[i])
        return res

        