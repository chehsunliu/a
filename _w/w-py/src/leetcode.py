class Solution:
    def maximumProduct(self, nums: List[int], m: int) -> int:
        m_p, m_p2 = None, None
        m_n, m_n2 = None, None
        ans = None
        for i in range(len(nums) - m, -1, -1):
            v1 = nums[i]
            v2 = nums[i + m - 1]
            if v2 >= 0:
                if m_p is None:
                    m_p = v2
                    m_p2 = v2
                else:
                    m_p = max(m_p, v2)
                    m_p2 = min(m_p2, v2)
            else:
                if m_n is None:
                    m_n = v2
                    m_n2 = v2
                else:
                    m_n = min(m_n, v2)
                    m_n2 = max(m_n2, v2)

            if m_p is not None:
                if ans is None:
                    ans = v1 * m_p
                else:
                    ans = max(ans, v1 * m_p)
            if m_p2 is not None:
                if ans is None:
                    ans = v1 * m_p2
                else:
                    ans = max(ans, v1 * m_p2)
            if m_n is not None:
                if ans is None:
                    ans = v1 * m_n
                else:
                    ans = max(ans, v1 * m_n)
            if m_n2 is not None:
                if ans is None:
                    ans = v1 * m_n2
                else:
                    ans = max(ans, v1 * m_n2)

        return ans

"""
 0  1   2  3  4   5 
 1  3  -5  5  6  -4
 6  6   6  x  x   x
-5 -4  -4 -4  x   x
"""