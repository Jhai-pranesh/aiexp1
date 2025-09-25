# Map coloring for travel offers (Python backtracking)

# Step 1: Define colors (offers)
colors = ["Red (No Offer)", "Blue (10% Discount)", "Green (20% Discount)"]

# Step 2: Define regions
regions = ["India", "Nepal", "Bhutan", "China"]

# Step 3: Define adjacency
adjacency = {
    "India": ["Nepal", "Bhutan", "China"],
    "Nepal": ["India", "China"],
    "Bhutan": ["India", "China"],
    "China": ["India", "Nepal", "Bhutan"]
}

# Step 4: Backtracking function
def is_valid(region, color, assignment):
    for neighbor in adjacency[region]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def assign_colors(assignment, regions):
    if len(assignment) == len(regions):
        return assignment
    
    region = [r for r in regions if r not in assignment][0]
    
    for color in colors:
        if is_valid(region, color, assignment):
            assignment[region] = color
            result = assign_colors(assignment, regions)
            if result:
                return result
            del assignment[region]
    return None

# Step 5: Solve
solution = assign_colors({}, regions)

# Display result
print("Promotional offers for regions:")
for region, color in solution.items():
    print(f"{region}: {color}")
