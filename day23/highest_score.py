scores = {"Ali": 75, "Sara": 92, "Hamza": 88}
name = max(scores, key=scores.get)
print(f"Highest score: {name} - {scores[name]}")
