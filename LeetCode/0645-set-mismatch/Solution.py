class Solution:
    def findErrorNums(self, nums):
        n = len(nums)
        seen = set()
        duplicate = 0

        for num in nums:
            if num in seen:
                duplicate = num
            else:
                seen.add(num)

        total = n * (n + 1) // 2
        actual = sum(seen)

        missing = total - actual

        return [duplicate, missing]