## Key intuition: Instead of removing the interval that overlaps with the most intervals, remove the interval that ends latest whenever there's an overlap.
## This is optimal because keeping the earliest-ending interval gives us the maximum possible room for future intervals.

class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[1])

        count = 0
        end = float('-inf')

        for start, finish in intervals:
            if start < end:
                count += 1
            else:
                end = finish

        return count