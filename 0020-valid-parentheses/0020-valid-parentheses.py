class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2:
            return False

        l=[]
        d={'(':')','{':'}','[':']'}
        half=len(s)//2

        for i in s:
            if i in d:
                if len(l)==half:
                    return False
                l.append(i)
            elif not l or d[l.pop()]!=i:
                return False

        return not l
        

        