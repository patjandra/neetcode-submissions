class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # hashset for each row and col, associate 9 boxes with some integer somehow
        # initialize 9 row, 9 col, 9 box hashsets
        # iterate full board checking if current is duplicate, otherwise add it to sets
        # take (x//3) + (y//3)

        # (0,0) (0,1) (0,2)
        # (1,0) (1,1) (1,2)
        # (2,0) (2,1) (2,2)

        # (0,3) (0,4) (0,5)
        # (1,3) (1,4) (1,5)
        # (2,3) (2,4) (2,5)

        # (0,6) (0,7) (0,8)
        # (1,6) (1,7) (1,8)
        # (2,6) (2,7) (2,8)
        
        rows = defaultdict(set) # int : set(int)
        cols = defaultdict(set) # int : set(int)
        squares = defaultdict(set) # (x, y) : set(int)

        for r in range(9):
            for c in range(9):
                num = board[r][c]
                
                if num == '.':
                    continue

                if num in rows[r] or num in cols[c] or num in squares[(r//3, c//3)]:
                    print(rows)
                    print(cols)
                    print(squares)
                    return False

                rows[r].add(num)
                cols[c].add(num)
                squares[(r//3, c//3)].add(num)
        
        return True