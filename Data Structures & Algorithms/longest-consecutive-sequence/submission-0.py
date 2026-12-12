class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        numSet = set(nums)
        starts = []
        for num in nums:
            if num - 1 not in numSet:
                starts.append(num)

        longest = 0
        for s in starts:
            l = 0
            while s in numSet:
                s += 1
                l += 1
            longest = max(l, longest)
        
        return longest