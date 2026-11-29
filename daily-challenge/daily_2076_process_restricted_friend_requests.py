"""
Questions
- Given a request, what should I do if they are already friend
"""


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.n = n
        # current number of connected components
        self.set_count = n

    def find_set(self, x: int) -> int:
        if self.parent[x] == x:
            return x

        self.parent[x] = self.find_set(self.parent[x])

        return self.parent[x]

    def unite(self, x: int, y: int) -> bool:
        x, y = self.find_set(x), self.find_set(y)
        if x == y:
            return False

        # Adjust x is always bigger
        if self.size[x] < self.size[y]:
            x, y = y, x

        self.parent[y] = x
        self.size[x] += self.size[y]
        self.set_count -= 1

        return True

    def connected(self, x: int, y: int) -> bool:
        x, y = self.find_set(x), self.find_set(y)
        return x == y


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = UnionFind(n)
        ans = []

        for req in requests:

            x = uf.find_set(req[0])
            y = uf.find_set(req[1])

            if x != y:
                check = True

                for res in restrictions:

                    u = uf.find_set(res[0])
                    v = uf.find_set(res[1])

                    if (x == u and y == v) or (x == v and y == u):
                        check = False
                        break

                if check:
                    ans.append(True)
                    uf.unite(x, y)

                else:
                    ans.append(False)

            else:
                ans.append(True)

        return ans
