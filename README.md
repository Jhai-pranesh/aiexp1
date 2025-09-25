Simple Algorithm

Define regions → List the destinations on the map.

Define colors → Assign available offers (red/blue/green).

Define adjacency → Store which regions are neighbors.

Recursive coloring → Try to assign a color to each region:

Pick a region.

Assign a color that is not used by its neighbors.

Move to the next region.

If no color works, backtrack.

Stop when all regions are colored → Output final assignments.
