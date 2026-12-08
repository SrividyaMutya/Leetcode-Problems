class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[]
        def generate(cur,ind):
            if ind == len(nums):
                res.append(cur.copy())
                return
            cur.append(nums[ind])
            generate(cur,ind+1)
            cur.pop()
            generate(cur,ind+1)
        generate([],0)
        return res