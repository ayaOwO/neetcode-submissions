class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if len(matrix) == 0:
            return False
        w = len(matrix[0])
        l, r = 0, len(matrix) * w - 1
        while l < r:
            m = l + (r - l) // 2
            i, j = m // w, m % w
            value = matrix[i][j]
            if target > value:
                l = m + 1
            else:
                r = m
        i, j = l // w, l % w
        value = matrix[i][j]
        return target == value
