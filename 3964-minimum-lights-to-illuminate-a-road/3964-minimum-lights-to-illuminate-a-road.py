class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        if n == 0:
            return 0

        
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0

        added = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
                continue

            j = min(n - 1, i + 1)
            added += 1
            i = j + 2  

        return added