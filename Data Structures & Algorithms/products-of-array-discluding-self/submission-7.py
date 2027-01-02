class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #[1,2,4,6]
        #[1,1,2,8]
        #[48,24,6,1]
        #[48,24,12,8]
        nums1=[1]
        for i in range(len(nums)):
            nums1.append(nums1[i]*nums[i])
            if len(nums1)==len(nums):
                break
        nums.append(1)
        nums2=[1]*len(nums)
        product=1
        for i in range(len(nums)-1,-1,-1):
            nums2[i] = product
            product *= nums[i]
        nums.pop()
        result=[]
        for i in range(len(nums)):
            result.append(nums1[i]*nums2[i])
        return result

            