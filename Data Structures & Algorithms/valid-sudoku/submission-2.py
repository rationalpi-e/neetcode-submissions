class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        myset = []

        if not board or not board[0]:
            return False

        for i in range(len(board)):
            for  j in range(len(board[0])):
                val = board[i][j]
                if val != '.':
                    if (i,val) in myset or (val, j) in myset or (i//3, j//3 , val) in myset:
                        return  False

                    myset.append((i, val))
                    myset.append((val, j))
                    myset.append((i//3, j//3, val))

        return True
