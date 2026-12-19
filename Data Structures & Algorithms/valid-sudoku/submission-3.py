class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows
        for i in range(len(board)):
            curr = board[i]
            seen = set()
            for num in curr:
                if num == '.':
                    continue
                if int(num) in seen:
                    return False
                seen.add(int(num))

        # columns
        for i in range(len(board)):
            curr = [num[i] for num in board]
            seen = set()
            for num in curr:
                if num == ".":
                    continue
                if int(num) in seen:
                    return False
                seen.add(int(num))

        # squares
        # i = column
        for i in range(0, len(board), 3):
            # j = row
            for j in range(0, len(board), 3):
                curr = board[j][i:i+3] + board[j+1][i:i+3] + board[j+2][i:i+3]
                seen = set()
                for num in curr:
                    if num == ".":
                        continue
                    if int(num) in seen:
                        return False
                    seen.add(int(num))
        
        return True