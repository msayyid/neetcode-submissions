class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        prefix = strs[0]
        for word in strs[1:]:
            for i in range(min(len(word), len(prefix))):
                if prefix[i] != word[i]:
                    prefix = prefix[:i]
                    break

            if len(word) < len(prefix):
                prefix = word

        return prefix