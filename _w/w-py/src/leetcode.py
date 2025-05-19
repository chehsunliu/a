mapping = {"A": 0, "T": 1, "C": 2, "G": 3}


class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        bank_set = {convert(s) for s in bank}
        start_gene = convert(startGene)
        end_gene = convert(endGene)

        queue = deque()
        queue.append((0, start_gene))

        ds = {start_gene: 0}

        while queue:
            steps, gene = queue.popleft()

            tmp = gene
            for i in range(7, -1, -1):
                symbol = tmp % 4
                tmp //= 4
                for j in range(4):
                    new_gene = gene - (symbol - j) * pow(4, 8 - i - 1)
                    if new_gene not in bank_set:
                        continue
                    if new_gene in ds and ds[new_gene] <= steps + 1:
                        continue

                    ds[new_gene] = steps + 1
                    queue.append((ds[new_gene], new_gene))

        return ds[end_gene] if end_gene in ds else -1


def convert(s: str):
    result = 0
    for c in s:
        result = result * 4 + mapping[c]
    return result

# AACCGGTT
# AAACGGTA
#
# AACCGGTA
# AACCGCTA
# AAACGGTA
