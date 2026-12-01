from collections import Counter

with open('day1.txt') as f:
    data = f.readlines()
    
    # Create a lookup
    seen = {}
    for x in data:
        cleaned = int(x.replace('\n',''))
        if cleaned in seen:
            seen[cleaned] += 1
        else:
            seen[cleaned] = 1

    top3 = Counter(seen).most_common(3)
    
    product = top3[0][0] * top3[1][0] * top3[2][0]

    print(f"Answer: {product}")
