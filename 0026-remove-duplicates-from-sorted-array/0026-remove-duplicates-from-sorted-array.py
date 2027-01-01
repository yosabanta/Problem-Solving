class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        i = 0
        j = i+1
        k = 1
        while j < n:
            if nums[i] == nums[j]:
                j +=1
            elif nums[i] != nums[j]:
                i+=1
                k+=1
                nums[i] = nums[j]
                j+=1
        return k