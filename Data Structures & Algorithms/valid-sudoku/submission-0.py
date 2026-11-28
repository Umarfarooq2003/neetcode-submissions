class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            seen=set()
            for j in range(9):
                value=board[i][j]
                if value==".":
                    continue
                elif value in seen:
                    return False
                else:
                    seen.add(value)
        for j in range(9):
            seen1 = set()
            for i in range(9):
                value = board[i][j]
                if value == ".":
                    continue
                elif value in seen1:
                    return False
                else:
                    seen1.add(value)
        for i in range(0,9,3):
            for j in range(0,9,3):
                seen=set()
                for a in range(i,i+3):
                    for b in range(j,j+3):
                        value=board[a][b]
                        if value==".":
                            continue
                        elif value in seen:
                            return False
                        else:
                            seen.add(value)
        return True