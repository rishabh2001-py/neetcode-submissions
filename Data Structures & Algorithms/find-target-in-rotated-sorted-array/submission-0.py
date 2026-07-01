class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Binary Search 
        # -- Approach 
        # 1 -- find mid , mid = start + (end-start)//2
        # 2 -- find which half of the array is sorted
        # 3 -- need to decide in which space our target lies 
        # 4 -- if nums[start] <= nums[mid] ; Left is sorted
        #        --- check in which half the target lies
        #            --- nums[start] <= target and target <= nums[end] // left search
                        # -- end = mid -1
                        # else start = mid + 1
        # same goes with else condition

        start = 0 
        end = len(nums) - 1

        while(start<=end):
            mid = start + ((end-start)//2)
            # -- 0 + (5-0//2) , mid = 2 , nums[mid] = 5 , nums[start] = 3
            if nums[mid] == target:
                return mid
            if nums[start] <= nums[mid]:
                if (nums[start] <= target) and (nums[mid] >= target):
                    end = mid - 1
                else:
                    start = mid + 1    
            else:
                if (nums[mid] <= target) and (nums[end] >= target) :
                    start = mid + 1
                else:
                    end = mid - 1

        return -1 



                


        