class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        lft=0
        rit=len(nums)-1
        result=[]

        while rit>=lft:
            left=nums[lft]**2
            right=nums[rit]**2

            if left>right:
                result.append(left)
                lft+=1
            else:
                result.append(right)
                rit-=1

        result.reverse()

        return result