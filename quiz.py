questions = {
    "What is 2+2?": "4",
    "Capital of France?": "Paris",
    "Python is a programming ____?": "language"
}

score = 0
for q, ans in questions.items():
    user = input(q + " ")
    if user.lower() == ans.lower():
        print("✅ Correct")
        score += 1
    else:
        print("❌ Wrong, answer is", ans)

print("Final Score:", score)
