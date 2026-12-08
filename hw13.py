'''
Nicholas Cali
12/4/2019
I pledge my honor that I have abided by the Stevens Honor System
'''


class Board(object):
    ''' creates the board for the game'''

    def __init__(self, width = 7, height = 6):
        '''constructor for objects of type board'''
        self.width = width
        self.height = height
        self.board = createBoard(width, height)

    def __str__(self):
        '''returns a string representing the board object'''
        x = ""
        for i in self.board:
            for y in i:
                x += '|' + y
            x += "|\n"
        x += '-' * (self.width * 2 + 1)
        x += "\n"
        for w in range(self.width):
            x += " " + str(w)
        return x
        

        

    def allowsMove(self, col):
        '''returns true if board can move into column, returns false if there is no room in column'''
        # Only this column matters, and its top cell is free exactly when the
        # column has room. (The old loop returned True if ANY cell anywhere
        # was empty, and accepted col == width, one past the last column.)
        if col >= self.width or col < 0:
            return False
        return self.board[0][col] == ' '

    def addMove(self, col, ox):
        '''adds ox variable which holds a string in the column'''
        if self.allowsMove(col):
            for x in range(self.height-1, -1, -1):
                if self.board[x][col] == ' ':
                    self.board[x][col]=ox
                    break



    def setBoard(self, move_string):
        ''' takes in a string of columns and places
            alternating checkers in those columns,
            starting with 'X'

            For example, call b.setBoard('012345')
            to see 'X's and 'O's alternate on the
            bottom row, or b.setBoard('000000') to
            see them alternate in the left column.
            moveString must be a string of integers
        '''
        nextCh = 'X'
        for col_string in move_string:
            col = int(col_string)
            if 0 <= col < self.width:
                self.addMove(col, nextCh)
            if nextCh == 'X':
                nextCh = 'O'
            else:
                nextCh = 'X'


    def delMove(self, col):
        '''removes the top checker from the col, if empty it does nothing'''
        # (The bounds check was inverted, so this returned for every valid column.)
        if col >= self.width or col < 0:
            return False
        for i in range(self.height):
            if self.board[i][col] != ' ':
                self.board[i][col] = ' '
                break

    def isFull(self):
        '''returns True when no column has room left (the game is a tie)'''
        return not any(self.allowsMove(c) for c in range(self.width))

    def winsFor(self, ox):
        ''' calls game if someone wins by horizontally, diagonally, and vertically'''
        # Check every starting cell in each of the four directions: right,
        # down, down-right and down-left. (The old counters carried over from
        # one row or column to the next, so a "four" could wrap across rows,
        # and the diagonal check never actually returned True.)
        for row in range(self.height):
            for col in range(self.width):
                for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
                    count = 0
                    r, c = row, col
                    while 0 <= r < self.height and 0 <= c < self.width and \
                          self.board[r][c] == ox:
                        count += 1
                        if count == 4:
                            return True
                        r += dr
                        c += dc
        return False

    def hostName(self):
        print('Welcome to Connect 4')
        user = 'X'
        while True:
            try:
                c = int(input(user + "'s choice:" ))
            except ValueError:
                print('Select a column number')
                continue
            if self.allowsMove(c):
                self.addMove(c, user)
                print(self)
                if self.winsFor(user):
                    print("Congratulations,", user, "is the winner")
                    break
                if self.isFull():
                    print("The board is full: it's a tie")
                    break
                if user == "O":
                    user = "X"
                else:
                    user = "O"
            else:
                # Includes full columns: the move used to be silently
                # skipped while the turn still passed to the other player
                print('Select a column number')

def createBoard(w, h):
    '''creates a blank board with the given height and width'''
    x = []
    for height in range(h):
        y = []
        for width in range(w):
            y.append(' ')
        x.append(y)
    return x
            
        
        
        

# Play a game only when this file is run directly (not when imported).
# Board(width, height): the standard board is 7 wide and 6 tall.
if __name__ == "__main__":
    b = Board(7, 6)
    print(b)
    b.hostName()
