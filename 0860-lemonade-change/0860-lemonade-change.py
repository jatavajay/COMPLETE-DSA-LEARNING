class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        if bills[0]==10:
            return False
        purse = {5:0,10:0,20:0}

        for rs in bills:
            if rs==5:
                purse[5]+=1
            elif rs==10 and purse[5]>=1:
                purse[10]+=1
                purse[5]-=1
            elif rs==20 :
                if (purse[5]>=1 and purse[10]>=1):
                    purse[20]+=1
                    purse[5]-=1
                    purse[10]-=1
                elif purse[5]>=3:
                    purse[20]+=1
                    purse[5]-=3
                else:
                    return False
            else:
                return False
        return True
