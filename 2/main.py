"""
take startingh point to always be R

so we bascially need a map showing the distance of each point to the next
"""

from collections import Counter

dist_map = {
    "r":1,
    "o":2,
    "y":3,
    "g":4,
    "b":5,
    "v":6
}


def distance_to_next_point(cur,nex):
    
    
    n = dist_map[nex] 
    c = dist_map[cur]
    
    if n >= c:
        dist = n - c
    else:
        dist = 6 + n - c
        
    if dist == 0:
        dist = 6
        
    return dist


def get_next_best(cur,av):
    # count all occurences
    # 
    
    best = ''
    d = 0 
    for x in list(set(av)):
        
        dis = distance_to_next_point(cur,x) 
        if dis > d: 
            d = dis
            best = x
    d = distance_to_next_point(cur,best)
    return best,d
    



with open('./2/inp1.txt','r') as f:
    inp = f.readline()
    cur = 'r'
    s = 0
    for i in inp:
        dist = distance_to_next_point(cur,i)
        cur = i
        s += dist
        
    print("part 1", s)
    
    total = 0
    counts = Counter(inp)
    while True:
    # print(f"i: {i} cur: {cur} av: {inp[i:]}")
        b,distance = get_next_best(cur,counts.keys())
        cur= b
        counts[b] -= 1
        total += distance
        if counts[b] == 0:
            counts.pop(b)
        if len(counts.keys()) == 0:
            break

    print("Part 2", total)

