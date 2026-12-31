class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        words = [0] * 26
        for l in s:
            words[ord(l) - ord('a')] += 1

        for l in t:
            words[ord(l) - ord('a')] -= 1

        for i in words:
            if i != 0:
                return False
        return True

            