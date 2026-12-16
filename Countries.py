class Australia():

    def capital(self):
        print("The capital of Australia is Canberra.")

    def favorite_food(self):
        print("The favorite food of Australia is Hungry Jacks.")

    def population(self):
        print("Australia has a population of 26 million.")

class India():

    def capital(self):
        print("The capital of India is New Delhi.")

    def favorite_food(self):
        print("The favorite food of India is curry.")

    def population(self):
        print("India has a population of 1.3 billion.")

aus = Australia()
ind = India()

for x in (aus, ind):
    x.favorite_food()
    x.population()
    x.capital()

