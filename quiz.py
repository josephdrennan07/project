import csv, random


# Main program flow here
def main():

    data = loadCSV()



# Function for loading CSV file
def loadCSV():
    try:
        with open("breaking_bad.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            # Converts Dict reader to list
            return list(reader)

    except FileNotFoundError:
        print("Cannot find file, make sure file is in program directory")