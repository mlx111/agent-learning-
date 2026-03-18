def spiralOrder(matrix):
    ans = []
    m = len(matrix)
    if m == 0:
        return ans
    n = len(matrix[0])
    # 上下左右边界
    u = 0
    d = m - 1
    l = 0
    r = n - 1
    while True:
        for i in range(l, r + 1):
            ans.append(matrix[u][i])
        u += 1
        if u > d:
            break
        for i in range(u, d + 1):
            ans.append(matrix[i][r])
        r -= 1
        if r < l:
            break
        for i in range(r, l - 1, -1):
            ans.append(matrix[d][i])
        d += 1
        if d < u:
            break
        for i in range(d, u - 1, -1):
            ans.append(matrix[i][l])
        l += 1
        if l > r:
            break

    return ans

if __name__ == "__main__":
    s = [[1,2,3],[4,5,6],[7,8,9]]
    print(spiralOrder(s))
