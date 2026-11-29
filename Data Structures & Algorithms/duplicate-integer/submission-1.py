class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        track = set()
        for val in nums:
            if val in track:
                return True
            else:
                track.add(val)
        return False

        