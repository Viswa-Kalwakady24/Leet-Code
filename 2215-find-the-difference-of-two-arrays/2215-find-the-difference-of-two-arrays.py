class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        ans=[[],[]]
        for i in range(len(nums1)):
            if nums1[i] not in nums2 and nums1[i] not in ans[0]:
                ans[0].append(nums1[i])
        for i in range(len(nums2)):
            if nums2[i] not in nums1 and nums2[i] not in ans[1]:
                ans[1].append(nums2[i])
        return ans


        