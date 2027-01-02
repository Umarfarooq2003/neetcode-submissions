class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums1=[1]
        for i in range(len(nums)):
            nums1.append(nums1[i]*nums[i])
        nums2=[1]*len(nums)
        product=1
        for i in range(len(nums)-1,-1,-1):
            nums2[i] = product
            product *= nums[i]
        result=[]
        for i in range(len(nums)):
            result.append(nums1[i]*nums2[i])
        return result

            