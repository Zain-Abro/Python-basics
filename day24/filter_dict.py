scores = {"Ali": 75, "Sara": 92, "Hamza": 88, "Amna": 60}
passed = {name: score for name, score in scores.items() if score >= 80}
print(passed)
