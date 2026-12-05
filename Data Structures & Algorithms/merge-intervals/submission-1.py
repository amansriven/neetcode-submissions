class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort so we can easily find overlapping intervals 
        intervals.sort()
        res = []

        for i in range(len(intervals)):
            if i == 0:
                continue
            curr = intervals[i] # 2, 3
            while intervals[i][0] <= intervals[i-1][1]: # 2 == 2
                curr[0] = intervals[i-1][0] 
                curr[1] = intervals[i][1]
                i += 1
                if i == len(intervals): break
            res.append(curr)
        if not res:
            return intervals
        return res

        