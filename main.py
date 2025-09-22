from random import randint



hiddenbd=[[' ']*8 for x in range(8)]
guessbd = [[' ']*8 for i in range(8)]

lton={'a': 0,'b':1,'c':2,'d':3,'e':4,'f':5,'g':6, 'h':7}

def printboard(board):
    print('  a b c d e f g h')
    print('  ---------------')
    row=1
    for r in board:
        print("%d|%s|" % (row,'|'.join(r)))
        row+=1

def create_ship(board):
    for ship in range(5):
        shiprow,shipcol=randint(0,7),randint(0,7)
        while board[shiprow][shipcol]== 'X':
            shiprow, shipcol = randint(0, 7), randint(0, 7)
        board[shiprow][shipcol]= 'X'

def get_ship_loc():
    row = input("Enter a ship row 1-8 : ")
    while row not in '12345678':
        print("Please enter correct row")
        row=input("Enter a ship row 1-8 : ")
    col=input("Please enter a ship column A-H : ").lower()
    while col not in 'abcdefgh':
        print("Please enter a valid column")
        col=input("Please enter a ship column A-H : ").lower()
    return int(row)-1,lton[col]


def count_ship(board):
    count = 0
    for r1 in board:
        for c1 in r1:
            if c1 == 'X':
                count+=1
    return count

create_ship(hiddenbd)


turn=10


while turn>0:
    print("Welcome to scuffed Battleship")
    printboard(guessbd)
    row,col=get_ship_loc()
    if guessbd[row][col]=='-':
        print("you already guessed that")
    elif hiddenbd[row][col] == 'X':
        print("Successfully striked a battleship")
        guessbd[row][col] = 'X'
        turn-=1
    else:
        print("Strike Unsuccessful")
        guessbd[row][col]='-'
        turn-=1
    if count_ship(guessbd)==5:
        print("GG WP")
        break
    print("You have "+ str(turn) + "turns remaining")
    if turn==0:
        print("Game Over : Turns Over\nThis is Player 2's Board:")
        printboard(hiddenbd)
        break