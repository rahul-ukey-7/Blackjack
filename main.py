import random
import art


def calculate_score(your_handed):
    sum1 = sum(your_handed)
    ace_count = your_handed.count(11)

    while sum1>21 and ace_count>0:
        sum1-=10
        ace_count-=1

    return sum1

decision2 = "y"
decision = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")

flag = 1

while decision == "y":

    print(art.logo)

    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    your_hand = []
    computer_hand = []

    your1 = random.choice(cards)
    your2 = random.choice(cards)

    your_hand.append(your1)
    your_hand.append(your2)

    computer1 = random.choice(cards)
    computer2 = random.choice(cards)

    computer_hand.append(computer1)
    computer_hand.append(computer2)


    print(f"Your cards: {your_hand}, current score: {calculate_score(your_hand)}")
    print(f"Computer's first card: {computer1}")

    if your1 + your2 == 21 and computer1 + computer2 == 21:
        print(f"Your final hand: {your_hand}, final score: 0")
        print(f"Computer's final hand: {computer_hand}, final score: 0")
        print("Draw 🙃")
        decision2="n"
        flag = 0


    elif your1 + your2 == 21:
        print(f"Your final hand: {your_hand}, final score: 0")
        print(f"Computer's final hand: {computer_hand}, final score: {calculate_score(computer_hand)}")
        print("Win with a Blackjack 😎")
        decision2="n"
        flag = 0

    elif computer1 + computer2 == 21:
        print(f"Your final hand: {your_hand}, final score: {calculate_score(your_hand)}")
        print(f"Computer's final hand: {computer_hand}, final score: 0")
        print("Lose, opponent has Blackjack 😱")
        decision2="n"
        flag = 0


    if decision2=="y":
        decision2 = input("Type 'y' to get another card, type 'n' to pass: ")



    while decision2 == "y":
        y = random.choice(cards)
        your_hand.append(y)

        if calculate_score(your_hand) <21:
            print(f"Your cards: {your_hand}, current score: {calculate_score(your_hand)}")
            print(f"Computer's first card: {computer1}")
            decision2 = input("Type 'y' to get another card, type 'n' to pass: ")

        elif calculate_score(your_hand)>21:
            print(f"Your final hand: {your_hand}, final score: {calculate_score(your_hand)}")
            print(f"Computer's final hand: {computer_hand}, final score: {calculate_score(computer_hand)}")
            print("You went over. You lose 😭")
            decision2 = "n"
            flag = 0

        else:
            decision2 = "n"

    if decision2 == "n" and flag == 1:

        while calculate_score(computer_hand)<17:
            x = random.choice(cards)
            computer_hand.append(x)

        if calculate_score(computer_hand)>21 and calculate_score(your_hand)<=21 :
            print(f"Your final hand: {your_hand}, final score: {calculate_score(your_hand)}")
            print(f"Computer's final hand: {computer_hand}, final score: {calculate_score(computer_hand)}")
            print("Opponent went over. You win 😁")

        elif calculate_score(your_hand)>calculate_score(computer_hand) and calculate_score(your_hand)<=21:
            print(f"Your final hand: {your_hand}, final score: {calculate_score(your_hand)}")
            print(f"Computer's final hand: {computer_hand}, final score: {calculate_score(computer_hand)}")
            print("You win 😃")

        elif calculate_score(your_hand)<calculate_score(computer_hand) and calculate_score(your_hand)<=21 :
            print(f"Your final hand: {your_hand}, final score: {calculate_score(your_hand)}")
            print(f"Computer's final hand: {computer_hand}, final score: {calculate_score(computer_hand)}")
            print("You lose 😤")

        elif calculate_score(your_hand)==calculate_score(computer_hand) and calculate_score(your_hand)<=21 :
            print(f"Your final hand: {your_hand}, final score: {calculate_score(your_hand)}")
            print(f"Computer's final hand: {computer_hand}, final score: {calculate_score(computer_hand)}")
            print("Draw 🙃")

    flag = 1
    decision2="y"
    decision = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
    print("\n"*20)
