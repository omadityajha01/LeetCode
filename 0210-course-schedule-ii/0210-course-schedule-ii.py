
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        direct_pre = defaultdict(list)

        for course, p in prerequisites:
            direct_pre[course].append(p)

        order = []
        visited = set()
        path = set()

        def dfs(course):

            if course in path:
                return False

            if course in visited:
                return True

            path.add(course)

            for c in direct_pre[course]:
                if not dfs(c):
                    return False

            path.remove(course)
            visited.add(course)
            order.append(course)

            return True

        for course in range(numCourses):
            if not dfs(course):
                return []

        return order
