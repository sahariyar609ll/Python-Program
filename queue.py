from collections import deque
bank = deque(["Prince","Sadib","Nadib"])
bank.popleft()
bank.popleft()
# bank.popleft()
if not bank:
    print("Not person left")
print(bank)