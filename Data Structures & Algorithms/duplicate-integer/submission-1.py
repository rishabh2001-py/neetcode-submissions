class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        count_d = {}
        for i in nums:
            if i in count_d:
                count_d[i] += 1
                return True
            else:
                count_d[i] = 1    
        return False       