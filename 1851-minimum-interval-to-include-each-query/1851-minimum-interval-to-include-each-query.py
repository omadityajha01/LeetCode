class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        intervals.sort()
        sorted_queries = sorted(queries)

        heap = []
        ans = {}
        i = 0

        for q in sorted_queries:

            # Add intervals that start before or at q
            while i < len(intervals) and intervals[i][0] <= q:
                l, r = intervals[i]

                size = r - l + 1
                heapq.heappush(heap, (size, r))

                i += 1

            # Remove intervals that end before q
            while heap and heap[0][1] < q:
                heapq.heappop(heap)

            # Get the smallest valid interval
            if heap:
                ans[q] = heap[0][0]
            else:
                ans[q] = -1

        return [ans[q] for q in queries]
