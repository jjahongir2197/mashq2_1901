class Candidate:
    def __init__(self, name):
        self.name = name
        self.votes = 0


class Election:
    def __init__(self):
        self.candidates = []
        self.voted_users = set()

    def add_candidate(self, candidate):
        self.candidates.append(candidate)

    def vote(self, user, index):
        if user in self.voted_users:
            print("Siz allaqachon ovoz bergansiz")
            return
        self.candidates[index].votes += 1
        self.voted_users.add(user)
        print("Ovoz qabul qilindi")

    def result(self):
        for c in self.candidates:
            print(c.name, "-", c.votes)


election = Election()
election.add_candidate(Candidate("Ali"))
election.add_candidate(Candidate("Vali"))

while True:
    print("\n1. Ovoz berish")
    print("2. Natija")
    print("0. Chiqish")

    c = input("Tanlang: ")
    if c == "1":
        user = input("Ismingiz: ")
        election.result()
        i = int(input("Tanlov: "))
        election.vote(user, i - 1)
    elif c == "2":
        election.result()
    elif c == "0":
        break
