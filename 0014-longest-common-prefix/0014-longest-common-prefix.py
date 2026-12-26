class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 1:
            return strs[0]

        cm = strs[0]
        for s in strs[1:]:
            while not s.startswith(cm):
                cm = cm[:-1]    # drop the last character and retry
        return cm
               
        