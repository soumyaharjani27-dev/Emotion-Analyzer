from module.processing import cleantext
from module.score import analyzewords
from module.result import saveresult
def menu():
    print("Emotion Analyzer started")
    print("Choose from the options below:")
    print("1. Analyze a message")
    print("2.Exit")
def main():
    while True:
        menu()
        choice=input("Go ahead with options (1,2):")
        if choice=="1":
            msg=input("Enter your message")
            words=cleantext(msg)
            score,match=analyzewords(words)
            print("Here is your result")
            print("Clean words:",words)
            print("Matched words:",match)
            print("Your Emotional score:",score)
            saveresult(msg,score)
            print("Result saved to alldata/result.csv")
        elif choice=="2":
            print("Thank you for using our program")
            break
        else:
            print("Invalid options..Try again")
if __name__=="__main__":
    main()



    