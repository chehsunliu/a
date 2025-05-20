class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i1 = m - 1
        i2 = n - 1

        for i in range(m + n - 1, -1, -1):
            if i1 >= 0 and i2 >= 0:
                if nums1[i1] > nums2[i2]:
                    nums1[i] = nums1[i1]
                    i1 -= 1
                else:
                    nums1[i] = nums2[i2]
                    i2 -= 1
                continue

            if i1 >= 0:
                nums1[i] = nums1[i1]
                i1 -= 1
                continue

            if i2 >= 0:
                nums1[i] = nums2[i2]
                i2 -= 1
                continue

            assert True


# 4 5 6 0 0 0
# 1 2 3