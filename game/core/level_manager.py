from game.settings import BASE_PACMAN_SPEED, BASE_GHOST_SPEED, FRIGHTENED_DURATION


def pacman_speed_for_level(level):
    return min(BASE_PACMAN_SPEED + (level - 1) * 0.4, BASE_PACMAN_SPEED * 1.5)


def ghost_speed_for_level(level):
    return min(BASE_GHOST_SPEED + (level - 1) * 0.35, BASE_GHOST_SPEED * 1.45)


def frightened_duration_for_level(level):
    return max(FRIGHTENED_DURATION - (level - 1) * 0.8, 1.5)


def fruit_score_for_level(level):
    from game.core.scoring import FRUIT_SCORES

    return FRUIT_SCORES.get(level, FRUIT_SCORES[max(FRUIT_SCORES.keys())])
