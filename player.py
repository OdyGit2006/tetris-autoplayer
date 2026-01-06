from board import Direction, Rotation, Action, Shape
from random import Random
import time
from constants import BOARD_HEIGHT,BOARD_WIDTH


class Player:
    def choose_action(self, board):
        raise NotImplementedError

class RoughAndHoles(Player):
    def __init__(self, seed=None):
        self.random = Random(seed)

    def print_board(self, board):
        print("--------")
        for y in range(24):
            s = ""
            for x in range(10):
                if (x,y) in board.cells:
                    s += "#"
                else:
                    s += "."
            print(s, y)

    def goTo(self,board,column,rotation):
        has_landed = False
        move_list = []
        while not has_landed and rotation > 0:
            has_landed = board.rotate(Rotation.Clockwise)
            move_list.append(Rotation.Clockwise)
            rotation -= 1
        while not has_landed and column < board.falling.left:
            has_landed = board.move(Direction.Left)
            move_list.append(Direction.Left)
        while not has_landed and column > board.falling.left:
            has_landed = board.move(Direction.Right)
            move_list.append(Direction.Right)
        if not has_landed:
            has_landed = board.move(Direction.Drop)
            move_list.append(Direction.Drop)

        return move_list

    def score_board(self,board,score_difference):
        w_holes = -2000
        w_rough = -5
        w_wells = -4
        w_avg = 0
        w_lines = 0
        w_height = -1
        w_triangle = -1

        if self.max_height(board) < 15:
            if self.lines_cleared(board,score_difference) == 1:
                w_lines = -5
            elif self.lines_cleared(board,score_difference) == 2:
                w_lines = -3
            elif self.lines_cleared(board,score_difference) == 3:
                w_lines = 1
            elif self.lines_cleared(board,score_difference) == 4:
                w_lines = 9999999999999
        else:
            print(self.lines_cleared(board, score_difference))
            if self.lines_cleared(board,score_difference) == 1:
                w_lines = 10
            elif self.lines_cleared(board,score_difference) == 2:
                w_lines = 50
            elif self.lines_cleared(board,score_difference) == 3:
                w_lines = 100
            elif self.lines_cleared(board,score_difference) == 4:
                w_lines = 9999999999

        return w_wells * self.wells(board) + w_rough * self.roughness(board) + w_holes * self.num_of_holes(board) + w_lines * (self.lines_cleared(board,score_difference)) * (self.wells(board)) + w_avg * self.avg_height(board) + w_triangle * self.triangle_score(board) + w_lines * self.lines_cleared(self,score_difference) + w_height * self.max_height(board)
        
    def choose_action(self,board):
        best_score = float('-inf')
        best_move = None
        if self.max_height(board) >= 4:
            columns = range(10)  
        else:
            columns = range(1, 10)  
        for column in columns:
            num = 4
            if (board.falling.shape == Shape.O):
                num = 1
            elif (board.falling.shape == Shape.I):
                num = 2
            for rotation in range (num):
                copy = board.clone() 
                score_before = copy.score     
                move_list = self.goTo(copy, column, rotation)
                score_after = copy.score
                score_difference = score_after - score_before
                score = self.score_board(copy, score_difference)
                if score > best_score:
                    best_score = score
                    best_move = move_list
        return best_move
              
    def lines_cleared(self,cloned_board,score_difference):
        if score_difference >= 1600:
            return 4
        elif score_difference >= 400:
            return 3
        elif score_difference >= 100:
            return 2
        elif score_difference >= 25:
            return 1
        else:
            return 0

    def max_height(self,cloned_board):
        if not cloned_board.cells:
            return 0
        max_height = 0
        max_cell = (0,24)
        for (x,y) in cloned_board.cells:
            if y < max_cell[1]:
                max_height = 24-y
                max_cell = (x,y)  
        print (max_height)     
        return max_height
               
    def avg_height(self,cloned_board):
        if not cloned_board.cells:
            return 0
        sum = 0
        for x in range (10):
            height = 0
            for y in range (24):
                if (x,y) in cloned_board.cells:
                    height += 1
            sum += height
        return height / 10

    def num_of_holes(self, cloned_board):
        holes = 0
        for x in range(cloned_board.width):  
            found_filled_cell = False  
            for y in range(cloned_board.height):  
                if (x, y) in cloned_board.cells:
                    found_filled_cell = True
                elif found_filled_cell:
                    if (x,y) not in cloned_board.cells:
                        holes += 1
                    
        return holes
    
    def roughness(self, cloned_board):
        column_heights = []
        for x in range(cloned_board.width):
            height = 0
            for y in range(cloned_board.height):
                if (x, y) in cloned_board.cells:
                    height = cloned_board.height - y  
                    break
            column_heights.append(height)
        total_diff = 0
        for i in range(1, len(column_heights)):
            total_diff += abs(column_heights[i] - column_heights[i - 1])
        if len(column_heights) > 1:
            average_diff = total_diff / (len(column_heights) - 1)
        else:
            average_diff = 0  
        return average_diff
 
    def wells(self, cloned_board):
        wells = 0
        for x in range (10):
            height = 0
            for y in range (24):
                if (x,y) not in cloned_board.cells:
                    if ((x == 0 and (x+1, y) in cloned_board.cells) or (x == 9  and (x-1,y) in cloned_board.cells) or ((x-1,y) in cloned_board.cells and (x+1,y) in cloned_board.cells)):
                        height += 1
                    else:
                        if height > 2:
                            wells += 1
                        height = 0
            if height > 2:
                wells += 1
        return wells

    def column_heights(self, cloned_board):
        height = []
        for column in range (10):
            current = 0
            for row in range(24):
                if (column,row) in cloned_board.cells:
                    current = 24 - row
                    break
            height.append(current)
        return height

    def triangle(self,cloned_board,height):
        diff = 0
        for column in range (9):
            if height[column] > height[column + 1]:
                diff += (height[column] - height[column + 1])**2
            else:
                diff += -1 + (height[column + 1] - height[column])
        return diff
    
    def triangle_score(self,cloned_board):
        height = self.column_heights(cloned_board)
        return self.triangle(cloned_board,height)
        
class RandomPlayer(Player):
    def __init__(self, seed=None):
        self.random = Random(seed)

    def print_board(self, board):
        print("--------")
        for y in range(24):
            s = ""
            for x in range(10):
                if (x,y) in board.cells:
                    s += "#"
                else:
                    s += "."
            print(s, y)
                     
    def choose_action(self, board):
        self.print_board(board)
        time.sleep(0.5)
        if self.random.random() > 0.97:
            # 3% chance we'll discard or drop a bomb
            return self.random.choice([
                Action.Discard,
                Action.Bomb,
            ])
        else:
            # 97% chance we'll make a normal move
            return self.random.choice([
                Direction.Left,
                Direction.Right,
                Direction.Down,
                Rotation.Anticlockwise,
                Rotation.Clockwise,
            ])

SelectedPlayer = RoughAndHoles #Heuristic based autoplayer
