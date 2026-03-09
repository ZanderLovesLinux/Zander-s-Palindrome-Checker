import time

#intro
print("Palindrome checker")
word = input("Input your word here\n")

#checks the amount of characters in a string
ogchar = len(word)  #original characters
char = (ogchar / 2) #amount of characters in a line


#checks if word is odd or even
if isinstance(char, int) == False:
    char = (char-0.5)
    isodd = True
    char=int(char)
    ochar = char + 1    #only used if string number is odd
else:
    isodd = False

#protocol for finding different halves of the word
fhoword = word[0:char] #establishes first half of word
#checking second half
if isodd == True:
    showord = word[ochar:ogchar]  #showord is second half of word
    wordtest = True
else:
    showord = word[char:ogchar]
    wordtest = False
fshoword = showord[::-1]

#finally, checks if the word is a palindrome and prints
if fhoword == fshoword:
    print("This word...")
    time.sleep(0.5)
    print("IS A PALINDROME!!!!!!!")
    time.sleep(0.5)
    print ("Yay!")
    time.sleep(0.5)
    print("Program by Zander")
else:
    print("This word...")
    time.sleep(0.5)
    print("IS NOT A PALINDROME!!!!!!!")
    time.sleep(0.5)
    print ("BOOOOO!")
    time.sleep(0.5)
    print("Program by Zander")
