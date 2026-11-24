
class Artlist:

    def __init__(self, name, type):

        self.name = name
        self.type = type

        self.art = []

        print(f"Artlist '{self.name}' {self.type} is ready!")


    def add_art(self, art):

        if art == "":
            print("Art name cannot be empty")

        else:
            self.art.append(art)
            print(f"'{art}' added to {self.name}")


    def remove_art(self, art):

        if art in self.art:

            self.art.remove(art)

            print(f"'{art}' removed.")

        else:

            print(f"'{art}' is not in the artlist")


    def display(self):

        print(f"----- {self.name} ({self.type}), Arts: {len(self.art)} -----")

        number = 1

        for art in self.art:

            print(f"{number}. {art}")

            number = number + 1


    def __del__(self):

        print(f"Artlist '{self.name}' deleted. Goodbye!")


my_artplaylist = Artlist("Museum Mix", "abstract")


while True:

    print("\n1. Add   2. Remove   3. View   4. Delete and quit")

    choice = input("Choice: ").strip()

    if choice == "1":

        my_artplaylist.add_art(input("Art Name: ").strip())


    elif choice == "2":

        my_artplaylist.remove_art(input("Art to remove: ").strip())


    elif choice == "3":

        my_artplaylist.display()


    elif choice == "4":

        del my_artplaylist

        break


    else:

        print("Please type 1, 2, 3 or 4")


print("Program Finished")





