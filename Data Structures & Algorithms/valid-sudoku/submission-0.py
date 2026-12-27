class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        def isValid(unit):
            stripped_unit = [i for i in unit if i != "."]
            return len(stripped_unit) == len(set(stripped_unit))

        for i in range(9):
            if not isValid(board[i]):
                return False

            col = [row[i] for row in board]
            if not isValid(col):
                return False

            sub_box = []
            sub_row = (i//3) * 3
            sub_col = (i%3) * 3

            for j in range(3):
                for k in range(3):
                    sub_box.append(board[sub_row + k][sub_col + j])

            if not isValid(sub_box):
                return False

        return True