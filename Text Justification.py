class Solution(object):
    def fullJustify(self, words, maxWidth):
        """
        :type words: List[str]
        :type maxWidth: int
        :rtype: List[str]
        """
        res, line, length = [], [], 0

        for w in words:
            if length + len(w) + len(line) > maxWidth:
                gaps = len(line) - 1
                if gaps == 0:
                    res.append(line[0].ljust(maxWidth))
                else:
                    space, extra = divmod(maxWidth - length, gaps)
                    for i in range(extra):
                        line[i] += " "
                    res.append((" " * space).join(line))
                line, length = [], 0

            line.append(w)
            length += len(w)

        res.append(" ".join(line).ljust(maxWidth))
        return res