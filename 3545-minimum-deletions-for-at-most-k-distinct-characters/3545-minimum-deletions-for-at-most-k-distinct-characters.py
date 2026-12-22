class Solution(object):
    def minDeletion(self,s,k):
        count=dict()
        removals=0

        for char in s:
            if char not in count:
                count[char]=1
            else:
                count[char]+=1

        distinct=len(count)
        mylist=[0]*distinct

        mylist = list(count.values())

   


        mylist.sort() 

        if distinct<=k:
            return 0

        for i in range(distinct-k):
                
                removals+=mylist[i]


        return removals        

      



