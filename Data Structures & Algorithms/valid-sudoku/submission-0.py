class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = set()
        column = set()
        box = set()
        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if (val == '.'): continue
                val = int(val)

                boxNum = (i//3) * 3 + j//3
                r_key = i * 9 + val
                c_key = j * 9 + val
                b_key = boxNum * 9 + val
                if (r_key in row or c_key in column or b_key in box):
                    return False
                row.add(r_key)
                column.add(c_key)
                box.add(b_key)
        return True

