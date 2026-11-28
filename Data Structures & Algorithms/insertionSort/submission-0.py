# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # acsess with pairs[0].key)
        sorted_portion = []
        state_tracker = []
        while (len(pairs) > 0):
            pivot = pairs.pop(0)
            count = 0

            while ((count < len(sorted_portion)) and (pivot.key >= sorted_portion[count].key)):
                count += 1
        
            sorted_portion.insert(count, pivot)

        
            state_tracker.append(sorted_portion.copy() + pairs.copy())
            
        return state_tracker
       