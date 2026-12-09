class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            row = [x for x in board[i] if x != "."]
            if len(row) != len(set(row)):
                return False
            
            arr = []
            for j in range(9):
                if board[j][i] != ".":
                    arr.append(board[j][i])
            if len(arr) != len(set(arr)):
                return False
        
        for k in range(3):
            arr1 = []
            arr2 = []
            arr3 = []
            for i in range(3):
                for j in range(3):
                    if board[3*k+i][j] != ".":
                        arr1.append(board[3*k+i][j])
                    if board[3*k+i][3+j] != ".":
                        arr2.append(board[3*k+i][3+j])
                    if board[3*k+i][6+j] != ".":
                        arr3.append(board[3*k+i][6+j])
            if (len(arr1) != len(set(arr1))) or (len(arr2) != len(set(arr2))) or (len(arr3) != len(set(arr3))):
                return False
        
        return True