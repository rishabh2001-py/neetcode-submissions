class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # number → index

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                j = seen[complement]
                return [j, i] if j < i else [i, j]
            if num not in seen:
                seen[num] = i

        return []

        