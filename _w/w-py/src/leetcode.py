class Solution:
    def minOperations(self, nums: List[int]) -> int:
        all_indices = {}
        for i in range(len(nums)):
            if nums[i] not in all_indices:
                all_indices[nums[i]] = deque()
            all_indices[nums[i]].append(i)

        value_to_indices = deque(sorted([(k, v) for k, v in all_indices.items()]))

        queue = [(0, len(nums) - 1)]
        count = 0

        while value_to_indices:
            if len(value_to_indices[0][1]) == 0:
                value_to_indices.popleft()
                continue

            next_queue = []
            indices = value_to_indices[0][1]

            for l, r in queue:
                good_indices = []
                while indices:
                    if indices[0] < l or r < indices[0]:
                        break
                    good_indices.append(indices.popleft())

                if len(good_indices) == 0:
                    next_queue.append((l, r))
                    continue

                i1 = l
                for i2 in good_indices:
                    if i1 <= i2 - 1:
                        next_queue.append((i1, i2 - 1))
                    i1 = i2 + 1
                if i1 <= r:
                    next_queue.append((i1, r))

                if value_to_indices[0][0] != 0:
                    count += 1

            queue = next_queue

        return count

# 0 2 3 4 0 2 3 5
# 0 1 2 3 4 5 6 7 1 1 2 0 8 9 8 1 7 6 5 4 3 2 1 0
# ^                     ^                       ^