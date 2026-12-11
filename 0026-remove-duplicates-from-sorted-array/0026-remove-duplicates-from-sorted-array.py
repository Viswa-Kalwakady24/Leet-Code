class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        new_list=[]
        for i in range(len(nums)):
            if nums[i] not in new_list:
                new_list.append(nums[i])
        i=0
        while i<len(new_list):
                nums[i]=new_list[i]
                i+=1
        return len(new_list)
        