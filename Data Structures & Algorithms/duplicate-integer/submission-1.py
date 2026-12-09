class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums:
            return False
        seen = {}
        for n in nums :
            if n in seen:
                return True
            else:
                seen[n] = seen.get(n, 0) + 1
        return False
        