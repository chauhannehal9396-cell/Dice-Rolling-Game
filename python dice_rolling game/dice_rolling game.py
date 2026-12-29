import random

# Function to roll the dice
def roll_dice(number):
    frequency = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
    rolls = []

    for i in range(number):
        dice = random.randint(1, 6)
        rolls.append(dice)
        frequency[dice] += 1

    return rolls, frequency


# Function to display results
def show_results(rolls, frequency):

    total = sum(rolls)
    average = total / len(rolls)

    print("\n----- DICE ROLLING RESULTS -----")

    print("Rolls:", rolls)

    print("\nFrequency:")
    for face in range(1, 7):
        print(face, ":", frequency[face], end=" | ")

    print("\nTotal:", total)
    print("Average: {:.2f}".format(average))

    maximum = max(frequency.values())

    most_frequent = []

    for face in range(1, 7):
        if frequency[face] == maximum:
            most_frequent.append(face)

    if maximum == 0:
        print("No rolls available")
    elif len(most_frequent) == 1:
        print("Most frequent:", most_frequent[0],
              "(", maximum, "times )")
    else:
        print("Most frequent:", " and ".join(
            map(str, most_frequent)),
            "(", maximum, "times each )")


# Main function
def main():

    print("================================")
    print("       DICE ROLLING GAME")
    print("================================")

    while True:

        # Input validation
        while True:
            try:
                number = int(input("\nEnter number of rolls (1-1000): "))

                if 1 <= number <= 1000:
                    break
                else:
                    print("Invalid input. Enter a whole number from 1 to 1000.")

            except ValueError:
                print("Invalid input. Enter a whole number from 1 to 1000.")

        # Roll the dice
        rolls, frequency = roll_dice(number)

        # Display results
        show_results(rolls, frequency)

        # Play again
        choice = input("\nPlay again? (y/n): ").lower()

        if choice != 'y':
            print("\nThanks for playing!")
            break


# Start the program
if __name__ == "__main__":
    main()