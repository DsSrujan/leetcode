class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        w=""        
        for i in range(len(words)):
            w+=words[i]
            if w == s:
                return True 
            
        print(w)
        return False 
