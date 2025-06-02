class Solution:
    def findLonelyPixel(self, picture: List[List[str]]) -> int:
        blacks_at_rows = [[] for _ in range(len(picture))]
        for i in range(len(picture)):
            for j in range(len(picture[0])):
                if picture[i][j] == "B":
                    blacks_at_rows[i].append(j)

        blacks_at_cols = [[] for _ in range(len(picture[0]))]
        for j in range(len(picture[0])):
            for i in range(len(picture)):
                if picture[i][j] == "B":
                    blacks_at_cols[j].append(i)

        count = 0
        for i in range(len(picture)):
            for j in range(len(picture[0])):
                if picture[i][j] == "W":
                    continue

                count += len(blacks_at_rows[i]) == 1 and len(blacks_at_cols[j]) == 1

        return count
