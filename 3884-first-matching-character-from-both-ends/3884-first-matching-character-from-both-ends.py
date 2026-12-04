class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        
        """
        n = len(s)
        a= float("inf")
        for i in range(len(s)):
            if s[i] == s[n-i-1]:
                a = min(a,i)

        if a == float("inf"):
            return -1
        else:
            return a