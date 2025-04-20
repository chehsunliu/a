class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l = bisect.bisect_left(arr, x)
        r = bisect.bisect_right(arr, x)

        while r - l < k:
            if l == 0:
                r += 1
                continue

            if r == len(arr):
                l -= 1
                continue

            if r == l:
                if x - arr[r - 1] < arr[r] - x:
                    l -= 1
                elif x - arr[r - 1] > arr[r] - x:
                    r += 1
                elif arr[r - 1] < arr[r]:
                    l -= 1
                else:
                    r += 1
                continue

            if x - arr[l - 1] < arr[r] - x:
                l -= 1
            elif x - arr[l - 1] > arr[r] - x:
                r += 1
            elif arr[l - 1] < arr[r]:
                l -= 1
            else:
                r += 1

        return arr[l:l + k]

#  1  1  1 10 10 10 | x = 9
#          ^