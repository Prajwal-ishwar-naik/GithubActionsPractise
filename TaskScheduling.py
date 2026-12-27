class Solution:
    def leastInterval(self,tasks:list[str],n:int)->int:
        if n==0:return len(tasks)
        sorted_lists=sorted(tasks)
        task=0
        freq={}
        for i in range(len(sorted_lists)):
            freq[sorted_lists[i]]=freq.get(sorted_lists[i],0)+1
        sorted_freq=sorted(freq.items(),key=lambda x: x[1],reverse=True)
        
        Maxfreq=max(freq.values())
        spaces=Maxfreq-1
        idleslots=spaces*n
        
        for i in range(1,len(sorted_freq)):#first max we had placed ok thats why we r starting from 1 by excluding the first one only we had calculated the idle slot
            
            idleslots-=min(spaces,sorted_freq[i][1])

        if idleslots>0:
            return len(tasks)+idleslots
        else:
            return len(tasks)
s=Solution()     
print(s.leastInterval(["A","A","A","B","B","B"], 2))