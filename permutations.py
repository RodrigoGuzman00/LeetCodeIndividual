class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        curr = []

        def backtrack():
            if len(curr) == len(nums):
                ans.append(curr[:])
                return

            for x in nums:
                if x not in curr:
                    curr.append(x)
                    backtrack()
                    curr.pop()

        backtrack()
        return ans
        