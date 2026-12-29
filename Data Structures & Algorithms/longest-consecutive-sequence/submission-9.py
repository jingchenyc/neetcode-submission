class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        res = 0
        
        for n in seen:
            if n - 1 not in seen:
                count = 1
                i = n + 1
                while i in seen:
                    count += 1
                    i += 1
                res = max(res, count)

        return res
            
        