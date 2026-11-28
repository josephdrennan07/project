import csv, random


# Main program flow here
def main():

    data = loadCSV()

    generateQuestion(data)


# Function for loading CSV file
def loadCSV():
    try:
        with open("breaking_bad.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            # Converts Dict reader to list
            return list(reader)

    except FileNotFoundError:
        print("Cannot find file, make sure file is in program directory")

def generateQuestion(data):
    episode = random.choice(data)

    #questionType = random.choice(["title", "director","writer"])
    questionType = "title" # for testing [remove this line and uncomment above when finished]
    if questionType == "title":
        question = f"What is the episode title of Season {episode['Season']}, Episode {episode['Episode']}"

        answer = episode["Title"]

        titles = list(set(row["Title"] for row in data))

        titles.remove(answer)

        options = random.sample(titles, 3)

        options.append(answer)

        random.shuffle(options)

    elif questionType == "Director":
         question = f"Who directed '{episode['Title']}"

         answer = episode["Directed by"]
         


    elif questionType == "Writer":


if __name__ == "__main__":
    main()