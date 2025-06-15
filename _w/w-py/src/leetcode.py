class Solution:
    def generateTag(self, caption: str) -> str:
        tokens = [ss for ss in caption.split(" ")]
        tokens2 = []
        for s in tokens:
            tokens2.append(("".join([c for c in s if c.isalpha()])).title())
        s2 = "".join(tokens2)
        if len(s2) == 0:``
            return "#"
        s2 = "#" + s2[0].lower() + s2[1:]
        return s2[:100]
