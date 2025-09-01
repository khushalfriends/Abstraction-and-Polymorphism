class India:
    def capital(self):
        print("The capital of India is New Delhi")
    def language(self):
        print("The national language of India is hindi")

class Japan:
    def capital(self):
        print("The capital of India is Japan")
    def language(self):
        print("The national language of India is japanese")

ob1 = India()
ob2 = Japan()

for ob3 in ob1, ob2:
    ob3.capital()
    ob3.language()
