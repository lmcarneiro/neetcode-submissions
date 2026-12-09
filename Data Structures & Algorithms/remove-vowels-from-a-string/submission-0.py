class Solution:
    def removeVowels(self, s: str) -> str:
        res = []
        for i, c in enumerate(s):
            if c not in ["a", "e", "i", "o", "u"]:
                res.append(c)
        return "".join(res)
