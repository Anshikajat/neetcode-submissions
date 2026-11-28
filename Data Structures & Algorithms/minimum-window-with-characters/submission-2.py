class Solution:
    def minWindow(self, s: str, t: str) -> str:
        h = {}
        h1 = {}
        res = float('inf')
        start = 0

        for i in range(len(t)):
            if t[i] not in h:
                h[t[i]] = 1
            else:
                h[t[i]] += 1

        have = len(h)
        need = 0
        l = 0

        for j in range(len(s)):
            if s[j] not in h1:
                h1[s[j]] = 1
            else:
                h1[s[j]] += 1

            if s[j] in h:
                if h1[s[j]] == h[s[j]]:
                    need += 1

            while need == have:
                if j-l+1 < res:
                    res = j-l+1
                    start = l

                h1[s[l]] -= 1

                if s[l] in h and h1[s[l]] < h[s[l]]:
                    need -= 1

                l += 1

        if res == float('inf'):
            return ""

        return s[start:start+res]