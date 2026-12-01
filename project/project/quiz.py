import csv, random


# Main program flow here
def main():

    data = loadCSV()

    generateQuestion(data)

    runQuiz(data)


# Function for loading CSV file
def loadCSV():
    # Try block checks if file exists
    try:
        # File in directory so using relative addressing. 
        with open("breaking_bad.csv", "r", newline="",  encoding="cp1252") as file:
            # Converts csv file into a dictionary reader object
            reader = csv.DictReader(file)

            # Converts Dict reader to list
            return list(reader)

    except FileNotFoundError:
        print("Cannot find file, make sure file is in program directory")

def generateQuestion(data):
    episode = random.choice(data)

    # randomises question type
    questionType = random.choice(["title", "director","writer"])

    if questionType == "title":
        question = f"What is the episode title of Season {episode['Season']}, Episode {episode['Episode']}"

        answer = episode["Title"]

        # List of unique episode titles
        options = loadOptions(data, "Title", answer)

    elif questionType == "director":
         question = f"Who directed '{episode['Title']}'"

         answer = episode["Directed by"]

         # Get a List of unique directors
         options = loadOptions(data, "Directed by", answer)
         



    elif questionType == "writer":
        question = f"Who wrote '{episode['Title']}'"

        answer = episode["Written by"]

        # list of unique writers
        options = loadOptions(data, "Written by", answer)
   
    return question, options, answer
        

def loadOptions(data, column, answer):

    # Get unique values from column
    values = list(set(row[column] for row in data))

    # Remove the right answer
    values.remove(answer)

    # Select three incorrect answers
    options = random.sample(values, 3)

    # Add correct answer
    options.append(answer)

    # Randomise answers
    random.shuffle(options)

    return options

"""Function that runs the quiz
keeps track of score and validates user input"""
def runQuiz(data):
    score = 0 
    totalQuestions = 5

    for questionNumber in range(totalQuestions):
        question, options, answer = generateQuestion(data)
        print(f"\nQuestion {questionNumber + 1}")
        print(question)

        for index, option in enumerate(options):
            print(f"{index + 1}. {option}")

        try:
            choice = int(input("\nYour answer: "))
            if choice < 1 or choice > 4:
                print("Invalid choice")
                continue
            if options[choice - 1] == answer:
                print("Correct!!")
                score += 1
            else: 
                print(f"Wrong answer! The correct answer is: {answer}")
        except ValueError:
            print("Please enter a number")

    # End of the quiz display
    print("\nQuiz has been completed!")
    print(f"Your score: {score}/{totalQuestions}")


if __name__ == "__main__":
    main()