question_tokens = 1500
answer_tokens = 500

RATE = 0.35

cost = (question_tokens + answer_tokens) / 1000 * RATE
print(cost)