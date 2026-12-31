class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            arr = [0] * 26
            for i in range(len(word)):
                arr[ord(word[i]) - ord('a')] += 1
            arr = tuple(arr)
            if arr not in anagrams:
                anagrams[arr] = [word]
            else:
                anagrams[arr].append(word)
        return list(anagrams.values())
