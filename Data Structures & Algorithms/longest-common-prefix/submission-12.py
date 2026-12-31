class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans = ""
        shortestLength = min(len(words) for words in strs)

        for i in range(shortestLength):
            if all(word[i] == strs[0][i] for word in strs):
                ans += strs[0][i]
            else:
                break
        return ans