class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        current = []

        def search(start, remaining):
            if remaining == 0:
                results.append(current.copy())
                return
            for index in range(start, len(nums)):
                if nums[index] <= remaining:
                    current.append(nums[index])
                    search(index, remaining - nums[index])
                    current.pop()
        search(0, target)
        return results