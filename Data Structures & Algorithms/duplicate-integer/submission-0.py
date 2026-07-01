class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count_dic = {}
        for i in nums:
            if i in count_dic:
                count_dic[i] +=1
                return True
            else:
                count_dic[i] = 1
        return False
         