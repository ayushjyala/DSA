class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        u0, v0 = edges[0]
        u1, v1 = edges[1]
        return u0 if u0 == u1 or u0 == v1 else v0