import random


rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

chance = [rock, paper, scissors]

print("welcome to the the game of SKQ")
print("the number of choose can you select :")
print("the rock is 1 ")
print("the paper is  2")
print("the scissors is 3\n")

while True:
    MY_CHANCE = int(input("what do you choose ? "))
    print("your choose is : " , MY_CHANCE )
    if MY_CHANCE ==1 :
        print(rock)
          # بازی تموم شد، از حلقه خارج میشه
    elif MY_CHANCE ==2 :
        print(paper)
          # بازی تموم شد، از حلقه خارج میشه
    elif MY_CHANCE ==3 :
        print(scissors)
          # بازی تموم شد، از حلقه خارج میشه
    else:
        print("plz enter number between 1 to 3:")

        # حلقه دوباره اجرا میشه و سوال رو میپرسه

# chance = [rock , scissors ,paper]

    BOT_CHANCE = random.randint(1,3)
    print("the bots choose is : ")
    if BOT_CHANCE == 1:
        print(rock)
    elif BOT_CHANCE == 2:
        print(paper)
    else:
        print(scissors)


    if MY_CHANCE == BOT_CHANCE:
        print("🤝 It's a draw! Let's play again...\n")


    elif ( MY_CHANCE == 2 and BOT_CHANCE == 3  ) or\
         ( MY_CHANCE ==1 and  BOT_CHANCE == 2  ) or \
         ( MY_CHANCE == 3 and  BOT_CHANCE ==1 ):
        print("you are looser")
        break

    else:
        print("you are winner")
        break