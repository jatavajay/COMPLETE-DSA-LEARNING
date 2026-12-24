class Solution:
    def bulbSwitch(self, n: int) -> int:
        # bulb = [True]*n
        # for i in range (2,n+1):
        #     j = 1
        #     while (i*j)<=n:
        #         bulb[i*j-1]=  not bulb[i*j-1]
        #         j+=1
        # count = 0
        # for b in bulb:
        #     if b:
        #         count+=1
        # return count
        return int(n**(0.5))