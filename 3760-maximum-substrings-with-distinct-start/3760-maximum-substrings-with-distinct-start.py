class Solution(object):
    def maxDistinct(self, s):
        """
        :type s: str
        :rtype: int
        """
        h = {}
        for i in s:
            if i in h:
                h[i] +=1
            else:
                h[i] =1 

        return(len(h))

