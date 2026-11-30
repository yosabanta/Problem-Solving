class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        pos = []
        neg = []

        for num in nums:
            if num < 0:
                neg.append(num)
            else:
                pos.append(num)

        if len(neg) == 0:
            return [x*x for x in pos]

        if len(pos) == 0:
            return [x*x for x in neg][::-1]

        neg = [x*x for x in neg][::-1]
        pos = [x*x for x in pos]

        m, n = len(pos), len(neg)
        i = j = 0
        res = []

        while i < m and j < n:
            if pos[i] < neg[j]:
                res.append(pos[i])
                i += 1
            else:
                res.append(neg[j])
                j += 1

        while i < m:
            res.append(pos[i])
            i += 1

        while j < n:
            res.append(neg[j])
            j += 1

        return res

#Test case
obj = Solution()

nums = [-4, -1, 0, 3, 10]

result = obj.sortedSquares(nums)

print(result)