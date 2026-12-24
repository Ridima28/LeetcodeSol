class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        left = 0 
        right = int(c ** 0.5)

        while left <=right:
            v = left*left + right* right

            if v==c:
                return True
            elif v > c:
                right-=1
            else:
                left+=1
        return False