class Solution:
    def findLucky(self, arr: list[int]) -> int:
         count={}

         for num in arr:
            if num in count:
                count[num]+=1
            else:
                count[num]=1

         result=-1
         for num in count:
             if num ==count[num]:
                 result=max(result,num)
         return result