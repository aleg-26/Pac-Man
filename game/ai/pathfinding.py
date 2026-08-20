def choose_direction(col, row, valid_directions, target_col, target_row):
    """Classic Pac-Man ghost decision rule: among the valid neighbor directions,
    pick the one whose resulting tile is closest (straight-line) to the target tile."""
    best_direction = None
    best_distance = None
    for direction in valid_directions:
        dx, dy = direction
        nc, nr = col + dx, row + dy
        distance = (nc - target_col) ** 2 + (nr - target_row) ** 2
        if best_distance is None or distance < best_distance:
            best_distance = distance
            best_direction = direction
    return best_direction
