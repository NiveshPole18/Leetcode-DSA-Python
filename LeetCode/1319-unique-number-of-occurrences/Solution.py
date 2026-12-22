class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count={}

        for num in arr:
            if num in count:
                count[num]+=1
            else:
                count[num]=1

        freq=set()

        for num in count:
            if count[num] in freq:
                return False

            freq.add(count[num])

        return True