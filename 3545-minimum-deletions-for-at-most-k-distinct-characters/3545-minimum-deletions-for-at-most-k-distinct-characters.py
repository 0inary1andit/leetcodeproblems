class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        
        count=dict()

        removals=0

        for char in s:
            if char not in count:
                count[char]=1
            else:
                count[char]+=1

        distinct=len(count) 

        if distinct<=k:
            return 0   

        while distinct>k:
            least = min(count, key=count.get)
            removals+=count[least]
            del count[least]
            distinct-=1

        return removals


        
            


            



