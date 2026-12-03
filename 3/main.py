from pprint import pprint as print
grid = []


def get_hor_neighbour(point,row,prefered=0):
    # point is the x of the point
    nes = []
    for i in range(len(row[point:])):
        dx = i+point+1
        if dx >= len(row):
            break
        if prefered == 0:
            if row[dx] == "#":
                nes.append(dx)
        if prefered > 0 and dx == prefered and row[dx] == "#":
            # print("found prefered")
            nes.append(dx)
        
    return nes 

def get_ver_neighbour(point_y,point_x,grid,prefered=0):
    # point is the y of the point
    
    for row in range(len(grid[point_y:])): # the remain rows
        dy = row+point_y+1
        if dy >= len(grid):
            break
        if prefered == 0:
            if grid[dy][point_x] == "#":
                return dy
            if prefered > 0 and dy == prefered and  grid[dy][point_x] == "#":
                print("found prefered")
                return dy
    
    return point_y 

with open("./3/input.txt",'r') as f:
    
    # prepare grid
    for line in f.readlines():
        x = list(line)
        if '\n' in x:
            x.remove('\n')
        grid.append(x)   
    
    found = 0

    for py in range(len(grid)):
        row = grid[py]
        # print("#"*8)
        for px in range(len(row)):
            if row[px] == "#" and px != len(row)-1:
                nes = get_hor_neighbour(px,row)
                for ne in nes:
                    # print(f"{px},{py}s neighbor is at  {ne}")
                    pref = ne - px
                    pref_y = py+pref
                    # print(f"prefered distance is {pref}  look_y {pref_y}")
                    if pref_y < len(grid):
                        bottom_left = grid[pref_y][px]
                        # print(f"bottom left is {bottom_left} and at {px},{pref_y}") 
                        
                        if bottom_left == "#":
                            br_pos = ne #get_hor_neighbour(px,grid[pref_y],pref)
                            bottom_right = grid[pref_y][br_pos]  
                            if bottom_right == "#" and br_pos != px:
                                # print(f"bottom right is {bottom_right} and at {br_pos},{pref_y}") 
                                found += 1
                            # else:
                            #     print(f"could not find {bottom_right} {pref_y} {br_pos} {px}")
                            
                         
    print(found)
                    