class Solution(object):
    def minDeletion(self, s, k):
        c={}
        for i in range(len(s)):
            c[s[i]]=c.get(s[i],0)+1
        a=sorted(c.values())
        if k < len(a):
            return sum(a[:-k])
        else :
            return 0 
            
        