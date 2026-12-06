from collections import defaultdict
from typing import List


class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        # build adjacency list
        adj = defaultdict(list)

        # find indegree and outdegree
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # assume any pair as startNode of euler path
        startNode = pairs[0][0]

        # if the diff between indegree and outdegree is 1 then its our start node
        for node in adj:
            if outdegree[node] - indegree[node] == 1:
                startNode = node
                break

        # perform iterative DFS (Hierholzer's Algorithm)
        EulerPath = []
        st = [startNode]

        while st:
            curr = st[-1]

            if adj[curr]:
                nb = adj[curr].pop()
                st.append(nb)
            else:
                EulerPath.append(curr)
                st.pop()

        # build the result
        EulerPath.reverse()
        result = []

        for i in range(len(EulerPath) - 1):
            result.append([EulerPath[i], EulerPath[i + 1]])
        return result

ans = Solution().validArrangement([[5,1],[4,5],[11,9],[9,4]])
print(ans)