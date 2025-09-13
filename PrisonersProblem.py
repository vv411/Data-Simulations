# Simulate the 100 Prisoners problem

import random

def simulate_once():
    # Create a shuffled list of numbers 1 through 100
    boxes = list(range(100))
    random.shuffle(boxes)

    # Each prisoner uses the "loop strategy"
    for prisoner in range(100):
        found = False
        current_box = prisoner
        for attempt in range(50):
            if boxes[current_box] == prisoner:
                found = True
                break
            else:
                current_box = boxes[current_box]
        if not found:
            return False  # One prisoner failed, so the whole group fails
    return True  # All prisoners succeeded

def simulate_n_times(n):
    success_count = 0
    for _ in range(n):
        if simulate_once():
            success_count += 1
    print(f"Success rate over {n} simulations: {success_count / n:.4f} ({success_count} successes)")

# Run the simulation 10,000 times
simulate_n_times(10000)