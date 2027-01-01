class Solution(object):
    def longestPalindrome(self, s):
        t = '#' + '#'.join(s) + '#'        # "abb" -> "#a#b#b#" (makes every palindrome odd-length)
        n = len(t)
        p = [0] * n                        # p[i] = palindrome radius centered at t[i]
        center = right = 0                 # center and right edge of the rightmost palindrome seen

        for i in range(n):
            if i < right:
                p[i] = min(right - i, p[2 * center - i])   # reuse the mirror's result

            # try to expand past what the mirror already guarantees
            while i - p[i] - 1 >= 0 and i + p[i] + 1 < n and t[i - p[i] - 1] == t[i + p[i] + 1]:
                p[i] += 1

            if i + p[i] > right:           # this palindrome reaches further right
                center, right = i, i + p[i]

        max_len = max(p)
        c = p.index(max_len)
        start = (c - max_len) // 2         # map back to the original string
        return s[start:start + max_len]