class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word_len = len(s)
        if(word_len != len(t)):
            return False
        letters1 = {}
        letters2 = {}
        for i in range(word_len):
            letters1[s[i]] = letters1.get(s[i], 0) + 1
            letters2[t[i]] = letters2.get(t[i], 0) + 1


        return letters1 == letters2
        