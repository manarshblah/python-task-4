def hello():
    print(f"Hi")

def bay():
    print(f"Goodbay")

def imfine():
    print("I'm fine, thanks.")



def main():
    start = 0
    while not start:
        message = input("enter you message..\n")
        if message.lower() == "hello":
            hello()
        elif message.lower() == "how are you":
            imfine()
        else:
            start = 1
            bay()

main()