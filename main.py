def isSubsequence(self, s: str, t: str) -> bool:
    w1i = 0
    w2i = 0

    while w1i < len(s) and w2i<len(t):
        if s[w1i] == s[w2i]:
            w1i+=1
        w2i+=1
    return w1i == len(s)