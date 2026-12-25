question_tokens = 1800
answer_tokens = 500

RATE = 0.35

cost = (question_tokens + answer_tokens) / 1000 * RATE
print("Cost of one chat:", cost)