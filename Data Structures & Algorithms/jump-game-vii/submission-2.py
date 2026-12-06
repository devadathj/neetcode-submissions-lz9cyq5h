class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:

        if s[-1] == '1':
            return False

        goal = len(s) - 1
        visited = set()

        q = deque()
        q.append(0)

        while q:
            index = q.popleft()
            if index not in visited:
                for i in range(index + minJump, index + maxJump + 1):
                    if i == goal:
                        return True

                    if i < goal and s[i] == '0':
                        q.append(i)
            visited.add(index)

        return False

