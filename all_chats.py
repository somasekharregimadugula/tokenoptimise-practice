all_chats = [
    {"topic": "Refund", "tokens": 2000, "status": "open"},
    {"topic": "Invoice", "tokens": 1500, "status": "closed"},
    {"topic": "Login", "tokens": 800, "status": "open"},
    {"topic": "Delay", "tokens": 1200, "status": "open"},
    {"topic": "Address", "tokens": 500, "status": "closed"},
]

all_chats.append({"topic": "Offer", "tokens": 900, "status": "open"})

for chat in all_chats:
    print(chat["topic"], chat["tokens"])