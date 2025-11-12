# Time Complexity: O(n log n)
# Space Complexity: O(n)

def fractional_knapsack(weights, values, capacity):
    items = sorted(zip(weights, values), key=lambda x: x[1]/x[0], reverse=True)
    total = 0

    for w, v in items:
        if capacity >= w:
            total += v
            capacity -= w
        else:
            total += v * (capacity / w)
            break
    return total

# Example
weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50

print("Max Value:", fractional_knapsack(weights, values, capacity))

#object=[1,2,3,4,5,6,7]
#profit=[5,10,15,7,8,9,4]
#weight=[1,3,5,4,1,3,2]