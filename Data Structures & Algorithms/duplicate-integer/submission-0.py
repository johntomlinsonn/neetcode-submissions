class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        track = []
        for val in nums:
            if val in track:
                return True
            else:
                track.append(val)
        return False

        