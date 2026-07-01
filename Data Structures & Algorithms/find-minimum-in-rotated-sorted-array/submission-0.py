class Solution:
    def findMin(self, nums: List[int]) -> int:
        # -- Approach 
        # -- Find the sorted part 
        # -- if its left keep min as nums[start]
        # -- if its right keep min as nums[mid]
        start = 0
        end = len(nums) - 1
        ans = 10000
        while(start<=end):
            mid = (start+end)//2
            if nums[start] <= nums[mid]:
                ans = min(nums[start],ans)
                start = mid + 1
            else:
                end = mid - 1
                ans = min(nums[mid],ans)
        
        return ans
