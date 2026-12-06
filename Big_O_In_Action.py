def first_middle_last(scores):
    """Read three scores: 3 operations, whatever n is."""
    if len(scores) == 0:
        return None, 0
    picks = [scores[0], scores[len(scores) // 2], scores[-1]]
    steps = 3
    return picks, steps


def sum_biggest_average(scores):
    """2 ste-up operations, 2 per score, 1 at the end: 2n + 3 operations."""
    if len(scores) == 0:
        return None, 0
    total = 0
    biggest = scores[0]
    steps = 2
    for score in scores:
        total = total + score
        if score > biggest:
            biggest = score
        steps = steps + 2 
    average = total / len(scores)
    steps = steps + 1
    return average, steps

def compare_with_earlier(scores):
    """Compare each score with itself and every score before it: n(n + 1)/2 operations."""
    not_bigger = 0
    steps = 0
    

    for i in range[10, 100, 1000, 2000]:
        scores = list(range(1, n +1))
        o1_steps = first_middle_last(scores)[1]
        on_steps = sum_biggest_average(scores)[1]
        on2_steps = compare_with_earlier(scores)[1]
        ratio_o1 = o1_steps / 1
        ratios_on = on_steps / n
        ratio_on2 = on2_steps / (n + n)
        print(f"{n:>6} | {o1_steps:>11} {ratio_o1:>4.0f}| {on_steps:>11} {ratio_on:>6.3f}| {on2_steps:>13} {ratio_on2:>8.4f}")
        print()