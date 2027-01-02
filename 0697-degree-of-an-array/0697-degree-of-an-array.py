class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        count={}
        first={}
        last={}
        for i,num in enumerate(nums):
            if num not in count:
                count[num]=0
                first[num]=i
            count[num]+=1
            last[num]=i
        degree=max(count.values())
        min_len=float("inf")
        for num in count:
            if count[num]==degree:
                length=last[num]-first[num]+1
                min_len=min(min_len,length)
        return min_len

        