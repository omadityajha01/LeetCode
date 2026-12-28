class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        n = len(intervals)

        if n == 0:
            return [newInterval]

        st, end = 0, n - 1

        # Find the first interval whose end >= newInterval start
        while st <= end:
            mid = (st + end) // 2

            if intervals[mid][1] < newInterval[0]:
                st = mid + 1
            else:
                end = mid - 1

        # st is the first potentially overlapping interval

        res = intervals[:st]

        # Merge overlapping intervals
        while st < n and intervals[st][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[st][0])
            newInterval[1] = max(newInterval[1], intervals[st][1])
            st += 1

        res.append(newInterval)
        res += intervals[st:]

        return res