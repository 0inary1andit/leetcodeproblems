class Solution(object):
    def appealSum(self, s):

        n=len(s)
        lastseen={}
        appeal=0

        for i in range(n):
            contribution=0
            if s[i] not in lastseen:
                contribution=(i+1)*(n-i)
            else:
                contribution=(i-lastseen[s[i]])*(n-i)

            lastseen[s[i]]=i    


            appeal+=contribution

        return appeal


        
        


        

     


        