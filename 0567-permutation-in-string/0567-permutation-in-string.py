class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        # s1 = ab 
        #s2 = e i d b a o  o o
        n1 = len(s1)
        n2 = len(s2)
        a = {}
        win = {}
        for i in s1:
            if i in a:
                a[i] +=1
            else:
                a[i] =1 

        for j in s2:
            if j in win:
                win[j] +=1
            else:
                win[j] =1 

        win = Counter(s2[:n1]) # len of s1

        if win == a: # ab = ba 
            return True 

        for r in range(n1, n2):
            win[s2[r]] +=1

            left = s2[r - n1]
            win[left] -=1
            
            if win[left] == 0:
                del win[left]
            if win == a:
                return True
        return False


