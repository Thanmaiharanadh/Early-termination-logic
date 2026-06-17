from termination_logic import evaluate_termination

test_cases = [
    [8, 7, 8, 9, 8],      # Good candidate
    [2, 3, 2, 1, 2],      # Consistent failure
    [8, 8, 2, 8, 9],      # One bad answer
    [1, 1, 1, 1, 1],      # Very poor
    [3, 3, 3, 3, 3],      # Borderline
    [9, 8, 9],            # Below minimum threshold
]

for i, scores in enumerate(test_cases, start=1):
    result = evaluate_termination(scores)

    print(f"\nTest Case {i}")
    print("Scores:", scores)
    print("Result:", result)
    print("-" * 40)