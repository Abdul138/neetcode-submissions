class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # maxIndex = 0
        # maxNum = nums[0]
        # for i in range(len(nums)):
        #     if nums.count(nums[i]) > len(nums) / 2 :
        #         maxIndex = i
        #         maxNum = nums[i]

        # return maxNum
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

            if count[num] > len(nums) // 2:
                return num