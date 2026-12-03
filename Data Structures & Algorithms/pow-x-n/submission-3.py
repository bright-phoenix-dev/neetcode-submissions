class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0:return 0
        if x == 1:return 1
        res, power = 1, abs(n)
        while power >0:
            if power%2 !=0: 
                res*=x
            x*=x
            power >>= 1
        return res if n>=0 else 1/res