import heapq

class Solution:
    def topKFrequent(self, nums, k):
        count = {}

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        heap = []

        for num in count:
            heapq.heappush(heap, (count[num], num))

            if len(heap) > k:
                heapq.heappop(heap)

        result = []

        for item in heap:
            result.append(item[1])

        return result