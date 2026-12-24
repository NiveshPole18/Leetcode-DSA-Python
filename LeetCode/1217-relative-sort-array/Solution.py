class Solution:
    def relativeSortArray(self, arr1, arr2):
        count = {}

        for num in arr1:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        result = []

        for num in arr2:
            if num in count:
                for i in range(count[num]):
                    result.append(num)

                count[num] = 0

        remaining = []

        for num in count:
            if count[num] > 0:
                for i in range(count[num]):
                    remaining.append(num)

        remaining.sort()

        return result + remaining