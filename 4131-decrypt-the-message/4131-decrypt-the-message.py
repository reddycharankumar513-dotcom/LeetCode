class Solution:
    def decryptMessage(self, s: str) -> str:
        res = []
        for token in s.split(" "):
            word, key = token.split("#")
            k = int(key) % 26
            res.append("".join(chr((ord(ch) - 97 - k) % 26 +97) for ch in word))
        return " ".join(res)