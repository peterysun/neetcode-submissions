class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(0,9):
            nums = set()
            for j in range(0,9):
                if board[i][j] in nums:
                    return False
                elif board[i][j] == ".":
                    continue
                else:
                    nums.add(board[i][j])
    

        for i in range(0, 9):
            nums = set()
            for j in range(0, 9):
                if board[j][i] in nums:
                    return False
                elif board[j][i] == ".":
                    continue
                else:
                    nums.add(board[j][i])


                
        for box_row in range(0, 9, 3):       # 0, 3, 6
            for box_col in range(0, 9, 3):   # 0, 3, 6
                nums = set()                  # resets automatically each box
                for i in range(box_row, box_row + 3):
                    for j in range(box_col, box_col + 3):
                        if board[i][j] in nums:
                            return False
                        elif board[i][j] == ".":
                            continue
                        else:
                            nums.add(board[i][j])

        return True


