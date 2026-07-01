class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # [-1,0,1,2,3]
        # [-1,0,0,0,0]
        # [0,0,6,6,3]

        # [0,-6,0,0,0]

        #[1,2,4,6]
        #[1,2,8,24]
        #[48,48,24,6]

        #[48,24,12,8]
        n = len(nums)
        pre_prod =  [0] * n
        post_prod = [0] * n
        curr_prod = 1
        for i in range(len(nums)):
            curr_prod = curr_prod * nums[i]
            pre_prod[i] = curr_prod
        curr_prod = 1
        for j in range(len(nums)-1,-1,-1):
            curr_prod = curr_prod * nums[j]
            post_prod[j] = curr_prod
        print(pre_prod)
        print(post_prod)

        res_arr = []

        for i in range(len(nums)):
            if i == 0:
               res_arr.append(post_prod[i+1])
            elif i == (n - 1):
                res_arr.append(pre_prod[i-1]) 
            else:
                res_arr.append(pre_prod[i-1] * post_prod[i+1])
                print(pre_prod[i-1],post_prod[i+1])
        return res_arr



        