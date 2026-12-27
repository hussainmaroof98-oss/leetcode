class Solution:
    def isValid(self, s: str) -> bool:
        l=[]
        
        d={'(':')','{':'}','[':']'}
        l1=['(','{','[']
        l2=[')','}',']']
        for i in s:
            if(i in l1):
                l.append(i)
            elif(i in l2):
                if(len(l)==0 or d[l.pop()]!=i):
                    return False
        return len(l)==0
        
        

        