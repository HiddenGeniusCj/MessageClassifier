positivewords = ["good", "amazing", "happy", "fantastic", "excellent"]
negativewords  = ["bad", "angry", "awful", "mean", "rude"]

Usermessage = input("Enter a Message").lower()

Postivewordcount = 0
Negativewordcount = 0

for word in Usermessage.split():
    if word in positivewords:
        Postivewordcount+=1
    elif word in negativewords:
        Negativewordcount+=1

if Postivewordcount >= Negativewordcount:
    print("This is a Positive Message")
elif Postivewordcount <= Negativewordcount:
    print("This is a Negative Message")
else:
    print("This is a Neutral Message")