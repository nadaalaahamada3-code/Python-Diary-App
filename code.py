def writeDiary():
    diary = input("Write Your Diary:")
    file = open("diary.txt", "a")
    file.write(diary + "\n")
    file.close()
    print("Saved Successfully")
writeDiary()


def readDiary():
    file = open("diary.txt", "r")
    diary = file.read()
    file.close()
    print(diary)
readDiary()

choice = ""
while choice != "3":
    print("My Daily Diary")
    print("1- Write a New Diary")
    print("2- Read a Diary")
    print("3- Exit")
    choice = input("Your Choice: ")
    if choice == "1":
        writeDiary()
    elif choice == "2":
        readDiary()
    elif choice == "3":
        print("Exiting The Program")
    else:
        print("Invalid Choice")


