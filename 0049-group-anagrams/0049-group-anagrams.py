class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        f={}
        for w in strs :
            a="".join(sorted(w))
            if a in f:
                f[a].append(w)
            else :
                f[a]=[w]
        return list(f.values())


        