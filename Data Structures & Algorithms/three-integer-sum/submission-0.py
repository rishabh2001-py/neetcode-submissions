class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #sort and two pointer same as 2sum
        #two_pointer

        res = []
        n = len(nums)
        nums.sort()
        print(nums)
        for first in range(n-2):
            if first > 0 and nums[first] == nums[first-1]:continue
            second = first + 1
            third = n - 1
            # print([first,second,second])
            #two_pointer_as_2sum
            while(second < third):
                curr_sum = nums[second] + nums[third] + nums[first]
                # print(nums[first],nums[second],nums[third])
                if curr_sum == 0:
                    res.append([nums[first],nums[second],nums[third]])
                    second += 1
                    third -=1
                    print([nums[first],nums[second],nums[third]])
                    while(nums[second] == nums[second-1] and second < third):
                        second += 1
                elif curr_sum < 0:
                    second += 1
                else:
                    third -= 1
        
        return res

                

        