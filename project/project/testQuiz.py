import csv

# Main program flow here
def main():

    data = loadCSV()
    printColumns(data)



# Function for loading CSV file
def loadCSV():
    try:
        with open("breaking_bad.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            # Converts Dict reader to list
            return list(reader)

    except FileNotFoundError:
        print("Cannot find file, make sure file is in program directory")

def printAll(data):


    for row in data:
        print(row)

def printColumns(data):
    
    for index, column in enumerate(data[0].keys()):
        print(f"{index}. {column}")


if __name__ == "__main__":
    main()