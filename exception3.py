def vote(age):
    if(age>18):
        raise ValueError("Invalid voter")
        return "You give vote"
try:
    print(vote(19))
except ValueError as e:
    print(e)
