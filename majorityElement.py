class Solution(object):
    def majorityElement(self, nums):
        counts = {}
        for num in nums:
            counts[num]=counts.get(num,0) + 1
            if counts[num] > len(nums) // 2:
                return num
        return None

    #     counts = {}
    # for num in nums:
    #     counts[num] = counts.get(num, 0) + 1
    #     if counts[num] > len(nums) // 2:
    #         return num
    # return None
    
