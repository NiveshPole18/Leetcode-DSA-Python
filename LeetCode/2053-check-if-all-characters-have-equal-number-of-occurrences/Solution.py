class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        count={}

        for ch in s:
            if ch in count:
                count[ch]+=1
            else:
                count[ch]=1

        freq=set(count.values())
        return len(freq)==1