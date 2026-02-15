class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        sum=0
        a=len(mat)
        for i in range(a):
            sum+=mat[i][i]
        for i in range(a):
            b=a-i-1
            sum+=mat[i][b]
        if a%2!=0:
            c=int((a-1)/2)
            print(c)
            sum-=mat[c][c]
        return sum

        