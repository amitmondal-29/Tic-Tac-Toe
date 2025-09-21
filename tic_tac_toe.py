theBoard={'top-L':' ','top-M':' ','top-R':' ','mid-L':' ','mid-M':' ','mid-R':' ','low-L':' ','low-M':' ','low-R':' '}
def printBoard(board):
    print(board['top-L']+'|'+board['top-M']+'|'+board['top-R'])
    print('-+-+-')
    print(board['mid-L']+'|'+board['mid-M']+'|'+board['mid-R'])
    print('-+-+-')
    print(board['low-L']+'|'+board['low-M']+'|'+board['low-R'])
turn='X'
i=0
j=0
while(i==0):
    printBoard(theBoard)
    print('Turn for ' +turn+ '.Move on which space?')
    move=input()
    if theBoard[move]!=' ':
        print("The Space Is Already Filled.Try Again")
        continue
    theBoard[move]=turn
    if turn =='X':
        turn='0'
    else:
        turn='X'
    print(theBoard)
    j+=1
    if(j>4):
        if ((theBoard['top-L']=='X'and theBoard['top-M']=='X'and theBoard['top-R']=='X')or
        (theBoard['mid-L']=='X'and theBoard['mid-M']=='X'and theBoard['mid-R']=='X')or
        (theBoard['low-L']=='X'and theBoard['low-M']=='X'and theBoard['low-R']=='X')or
        (theBoard['top-L']=='X'and theBoard['mid-L']=='X'and theBoard['low-L']=='X')or
        (theBoard['top-M']=='X'and theBoard['mid-M']=='X'and theBoard['low-M']=='X')or
        (theBoard['top-R']=='X'and theBoard['mid-R']=='X'and theBoard['low-R']=='X')or
        (theBoard['top-L']=='X'and theBoard['mid-M']=='X'and theBoard['low-R']=='X')or
        (theBoard['top-R']=='X'and theBoard['mid-M']=='X'and theBoard['low-L']=='X')):
           print('Player X Win')
           i=1
           break
        elif ((theBoard['top-L']=='0'and theBoard['top-M']=='0'and theBoard['top-R']=='0')or
        (theBoard['mid-L']=='0'and theBoard['mid-M']=='0'and theBoard['mid-R']=='0')or
        (theBoard['low-L']=='0'and theBoard['low-M']=='0'and theBoard['low-R']=='0')or
        (theBoard['top-L']=='0'and theBoard['mid-L']=='0'and theBoard['low-L']=='0')or
        (theBoard['top-M']=='0'and theBoard['mid-M']=='0'and theBoard['low-M']=='0')or
        (theBoard['top-R']=='0'and theBoard['mid-R']=='0'and theBoard['low-R']=='0')or
        (theBoard['top-L']=='0'and theBoard['mid-M']=='0'and theBoard['low-R']=='0')or
        (theBoard['top-R']=='0'and theBoard['mid-M']=='0'and theBoard['low-L']=='0')):
           print('Player 0 Win')
           i=1
           break
        else:
            for k in theBoard:
                if(theBoard[k]!=' '):
                    i=1
                    print("GAME DRAW")
                    break
printBoard(theBoard)

    
