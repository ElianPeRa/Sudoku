import matplotlib.pyplot as plt
import copy

class Sudoku:
    def __init__(self, A):
        self.S = A

    def draw(self, title='', show_rc_nums=False, show_valid_vals=False):
        # Draw lines
        fig, self.ax = plt.subplots(figsize=(8,8))
        for i in range(0,10,3):
            self.ax.plot([i,i],[0,9],linewidth=2,color='k')
            self.ax.plot([0,9],[i,i],linewidth=2,color='k')
        for i in range(1,9):
            self.ax.plot([i,i],[0,9],linewidth=1,color='k')
            self.ax.plot([0,9],[i,i],linewidth=1,color='k')

        # Print row and column numbers if desired
        if show_rc_nums:
            for i in range(9):
                self.ax.text((-.5),(i+.5), str(i), size=12,color = 'r',
                    ha="center", va="center")
                self.ax.text((i+.5),(-.5), str(i), size=12,color = 'r',
                    ha="center", va="center")

        # Print known values
        for i in range(9):
            for j in range(9):
                if self.S[i][j] != 0:
                    self.ax.text((j+.5),(i+.5), str(self.S[i][j]), size=18,
                        ha="center", va="center")

        # Print valid values using small green numbers, if desired
        if show_valid_vals and hasattr(self,'V'):
            for i in range(9):
                for j in range(9):
                    if self.S[i][j] == 0:
                        for n in self.V.get((i,j), []):
                            n1 = n-1
                            self.ax.text((j+.5+(n1%3-1)*.25),(i+.5+(n1//3-1)*.25), str(n), size=10,
                                         color = 'g', ha="center", va="center")

        self.ax.axis('off')
        self.ax.set_title(title, y=-.05,size = 18)
        self.ax.set_aspect(1.0)
        self.ax.invert_yaxis()
        plt.show()
    def find_neighbors(self):
        self.N = {}
        
        for x in range(9):
            for y in range(9):
                #starts to create every key using the cell positions
                coo=(x,y)
                self.N[coo]=set()
                #adds into the dictionary the entire column and row of the cell
                for z in range(9):
                    self.N[coo].add((x,z))
                    self.N[coo].add((z,y))
                #depending in which grid the cell is at, the entire grid is added into the cell's set, at the end
                #the reference cell is deleted from the set
                if (x>=0) and (x<=2)and(y>=0)and(y<=2):
                    for r in range(0,3):
                        for c in range(0,3):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
                if (x>=3)and(x<=5)and(y>=0)and(y<=2):
                    for r in range(3,6):
                        for c in range(0,3):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
                if (x>=6)and(x<=8)and(y>=0)and(y<=2):
                    for r in range(6,9):
                        for c in range(0,3):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
                if (x>=0)and(x<=2)and(y>=3)and(y<=5):
                    for r in range(0,3):
                        for c in range(3,6):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
                if (x>=3)and(x<=5)and(y>=3)and(y<=5):
                    for r in range(3,6):
                        for c in range(3,6):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
                if (x>=6)and(x<=8)and(y>=3)and(y<=5):
                    for r in range(6,9):
                        for c in range(3,6):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
                if (x>=0)and(x<=2)and(y>=6)and(y<=8):
                    for r in range(0,3):
                        for c in range(6,9):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
                if (x>=3)and(x<=5)and(y>=6)and(y<=8):
                    for r in range(3,6):
                        for c in range(6,9):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
                if (x>=6)and(x<=8)and(y>=6)and(y<=8):
                    for r in range(6,9):
                        for c in range(6,9):
                            self.N[coo].add((r,c))
                    self.N[coo].remove(coo)
        #returns dictionary
        return self.N
        
    def init_valid(self):
        self.V={}
        #adds to every cell a set with values from 1 to 9
        for x in range(9):
            for y in range(9):
                self.V[(x,y)]=set(range(1,10))
        #nested for loops that traverse the entire list
        for z in range(9):
            for zz in range(9):
                #checks if a cell has a 0 value
                if self.S[z][zz]!=0:
                    for zzz in range(20):
                        #checks if the cell has neighbors
                        if len(self.N[(z,zz)])!=0:
                            #erases every value in the set from the reference cell that is present in the neighboring cells
                            temp=self.N[(z,zz)].pop()
                            self.V[temp].discard(self.S[z][zz])
        #returns dictionary      
        return self.V
    #function to check if the sudoku can be solved or not
    def isSolved(self):
        for x in range(9):
            for y in range(9):
                #if the cell has no value and there is only one possible value for it then return 2 to keep going
                if (self.S[x][y]==0)and(len(self.V[(x,y)])==1):
                    return 2
        for x in range(9):
            for y in range(9):
                #if the cell has no value but there is no possible values then the puzzle has no solution
                if (self.S[x][y]==0)and(len(self.V[(x,y)])==0):
                    #print("there is no solution")
                    return -1
        for x in range(9):
            for y in range(9):
                #if the cell has no value but it has more than one possible value then it may be solvable
                if (self.S[x][y]==0)and(len(self.V[(x,y)])>0):
                    #print("it may have a solution")
                    return 0
        #if it is solvable then return 1
        return 1

    def solve(self):
        #starts the while loop with a 2 only once
        result=2
        #if it does not have a solution or has a possible solution or it is solved, then the loop stops
        while (result!=1) and (result!=-1) and (result!=0):
            #set to hold the information of future values in cells
            known=set()
            for x in range(9):
                for y in range(9):
                    #if there is a cell with only one possible number then add that information to the known set
                    if len(self.V[(x,y)])==1:
                        known.add((self.V[x,y].pop(),x,y))
            #if there are more than 0 known correct values then insert those values in the sudoku
            while len(known)!=0:
                (val,r,c)=known.pop()
                self.S[r][c]=val
                #empty the values of the new filled cell
                self.V[(r,c)]=set()
                #update sudoku
                self.N=Sudoku.find_neighbors(self)
                self.V=Sudoku.init_valid(self)
                #check if the sudoku is solved
            Sudoku.draw(self,show_valid_vals=True)
            result=Sudoku.isSolved(self)
        #return the result 
        return result
    
    def checknumber(self,num,row,column):
        for x in range(9):
            if num==self.S[x][column]:
                return False
        for y in range(9):
            if num==self.S[row][y]:
                return False
        if (row>=0) and (row<=2)and(column>=0)and(column<=2):
            for r in range(0,3):
                for c in range(0,3):
                    if self.S[r][c]==num:
                        return False
        
        if (row>=3)and(row<=5)and(column>=0)and(column<=2):
            for r in range(3,6):
                for c in range(0,3):
                    if self.S[r][c]==num:
                        return False
            
        if (row>=6)and(row<=8)and(column>=0)and(column<=2):
            for r in range(6,9):
                for c in range(0,3):
                    if self.S[r][c]==num:
                        return False
            
        if (row>=0)and(row<=2)and(column>=3)and(column<=5):
            for r in range(0,3):
                for c in range(3,6):
                    if self.S[r][c]==num:
                        return False
            
        if (row>=3)and(row<=5)and(column>=3)and(column<=5):
            for r in range(3,6):
                for c in range(3,6):
                    if self.S[r][c]==num:
                        return False
            
        if (row>=6)and(row<=8)and(column>=3)and(column<=5):
            for r in range(6,9):
                for c in range(3,6):
                    if self.S[r][c]==num:
                        return False
            
        if (row>=0)and(row<=2)and(column>=6)and(column<=8):
            for r in range(0,3):
                for c in range(6,9):
                    if self.S[r][c]==num:
                        return False
            
        if (row>=3)and(row<=5)and(column>=6)and(column<=8):
            for r in range(3,6):
                for c in range(6,9):
                    if self.S[r][c]==num:
                        return False
            
        if (row>=6)and(row<=8)and(column>=6)and(column<=8):
            for r in range(6,9):
                for c in range(6,9):
                    if self.S[r][c]==num:
                        return False
        return True
    
        
    #def empty(self):
        
    def solve_backtrack(self):

        if 1==self.isSolved():
            return 1
        for x in range(9):
            for y in range(9):
                if self.S[x][y]==0:
                    cell=(x,y)
        #cell=self.empty()

        for value in self.V[cell[0],cell[1]]:
            if self.checknumber(value,cell[0],cell[1]):  
                self.S[cell[0]][cell[1]]=value
                #udoku.draw(self,show_valid_vals=True)
                if 1==self.solve_backtrack():
                    return 1
                self.S[cell[0]][cell[1]]=0
        return -1
                    
    def aux(self):
        self.find_neighbors()
        self.init_valid()
        return self.solve_backtrack()

    
    
def convert_to_board(s):
    board = []
    counter = 0
    row = []
    for c in s:
     if counter == 9:
       board.append(row)
       row = []
       counter = 0
     if c != '.':
        row.append(int(c))
     else:
      row.append(0)
     counter += 1
    if row:
     board.append(row)
    return board
f = open("easy21.txt", "r")
count = [0,0,0]
ss = [s for s in f.read().split('\n')]
for s in ss:
  board = convert_to_board(s)
  sudoku = Sudoku(board)
  #sudoku.draw()
  sudoku.find_neighbors()
  sudoku.init_valid()
  sol = sudoku.solve_backtrack()
  #sudoku.draw(show_valid_vals=True)
  print(sol)
  count[sol]+=1

print('solved puzzles:',count[1])
print('unsolved puzzles:',count[0])
print('unsolvable puzzles:',count[-1])
import time
f = open("hard1000.txt", "r")
count = [0,0,0]
ss = [s for s in f.read().split('\n')]
print(len(ss), 'strings read')
start = time.time()
for s in ss[:10]: # Pick the first few files for your initial experiments. Later you can try solving all of them
  board = convert_to_board(s)
  sudoku = Sudoku(board)
  sudoku.draw()
  sudoku.find_neighbors()
  sudoku.init_valid()
  sol = sudoku.solve_backtrack()
  sudoku.draw()
  print('solve_backtrack(s) result:\n',sol)
  if sol!=None:
    count[1]+=1
  else:
    count[-1]+=1
elapsed_time2 = time.time() - start
print('elapsed time using set', elapsed_time2,'secs')

print('solved puzzles:',count[1])
print('unsolved puzzles:',count[0])
print('unsolvable puzzles:',count[-1])
'''



f = open("easy21.txt", "r")
count = [0,0,0]
ss = [s for s in f.read().split('\n')]
for s in ss:
  board = convert_to_board(s)
  sudoku = Sudoku(board)
  #sudoku.draw()
  sudoku.find_neighbors()
  sudoku.init_valid()
  sol = sudoku.solve_backtrack()
  #sudoku.draw(show_valid_vals=True)
  print(sol)
  count[sol]+=1

print('solved puzzles:',count[1])
print('unsolved puzzles:',count[0])
print('unsolvable puzzles:',count[-1])
s='3..2........1.7...7.6.3.5...7...9.8.9...2...4.1.8...5...9.4.3.1...7.2........8..6'
board = convert_to_board(s)
#using a dictionary with many values inside, each value is a whole new sudoku object
S = Sudoku(board)
S.find_neighbors()
S.init_valid()
S.draw(show_valid_vals=True)
sol = S.aux()
S.draw(show_valid_vals=True)
//////////////
ex=[[1,2],[3,4]]
exx=tuple(ex)
ex=list(exx)
print(ex)
f = open("easy21.txt", "r")
count = [0,0,0]
ss = [s for s in f.read().split('\n')]
print(len(ss), 'strings read')




for s in ss:
 board = convert_to_board(s)
 S = Sudoku(board)
 S.draw()
 S.find_neighbors()
 S.init_valid()
 sol = S.solve()
 S.draw()
 print(sol)
 print()
 count[sol]+=1

print('solved puzzles:',count[1])
print('unsolved puzzles:',count[0])
print('unsolvable puzzles:',count[-1])
'''


#sol=S.solve_backtrack()
#print(sol)
#S.draw()
#print("asasasasasas",S.V[(3,7)])
#S.draw(show_rc_nums=True, show_valid_vals=True)

# Fill out the dictionary self.N such that for each cell (r, c),
        # self.N[(r, c)] contains a set of coordinate tuples (i, j) of all cells
        # that are in the same roself.N, column, or 3x3 subgrid as the cell (r, c), excluding (r, c) itself.
        # For example, for cell (0, 0), self.N[(0, 0)] should include all cells in roself.N 0,
        # all cells in column 0, and all cells in the top-left 3x3 subgrid, except for (0, 0).
        # This dictionary self.Nill be used to quickly access neighboring cells self.Nhen checking for constraints.
            #self.N = {}

            
        # Using the neighbor dictionary self.N from find_neighbors(), fill out the dictionary self.V.
        # For each cell (r, c), self.V[(r, c)] should contain the set of valid numbers (1-9) that can be placed in that cell
        # self.Nithout violating Sudoku rules (i.e., no duplicates in the same roself.N, column, or 3x3 subgrid).
        # If a number is already placed in cell (r, c) in self.S (i.e., self.S[r][c] != 0),
        # then self.V[(r, c)] should be an empty set since the cell's value is fixed.
        # For empty cells, compute the set by excluding numbers that appear in any of its neighboring cells in self.N[(r, c)].
