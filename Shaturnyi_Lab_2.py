import csv
import random
import xml.etree.ElementTree as ET


### Task 1
### Code for the first task full like we did in class
def FindTitlesLonger30 (Books):    

    Books.seek(0)
    reader = csv.DictReader(Books, delimiter=';')
    booksNames = []
    numberOfBooks = 0

    for row in reader:
        bookTitle = row['Book-Title']
        booksNames.append(bookTitle)

    for title in booksNames:
        if len(title) > 30:
            numberOfBooks += 1
            ### print (title, end = '   ')           ### Printing the title
            ### print (len(title))                   ### Printing the number of symbols, was used for checking

    print (f"The number of records where the Title field string is longer than 30 characters is: {numberOfBooks}") 

### Shorter code with no additional massive and with using one sycle
def FindTitlesLonger30Short (Books):

    Books.seek(0)
    reader = csv.DictReader(Books, delimiter=';')
    numberOfBooks = 0

    for row in reader:
        bookTitle = row['Book-Title']
        if len(bookTitle) > 30:
            numberOfBooks += 1
            ### print (bookTitle, end = '   ')      ### Printing the title
            ### print (len(bookTitle))              ### Printing the number of symbols, was used for checking

    print (f"The number of records where the Title field string is longer than 30 characters is: {numberOfBooks}")
    print ()  


### Task 2
def FindTheBookByAuthor (Books):
    
    Books.seek(0)
    reader = csv.DictReader(Books, delimiter=';')
    bookYear = 0

    print ("Write the Author to find the books (after 2000 year only!): ", end = '')
    authorName = input()

    for row in reader:
            bookYear = int(row['Year-Of-Publication'])
            if (bookYear > 2000) and (authorName == row['Book-Author']):
                print(row['Year-Of-Publication'], '|', row['Book-Title'])  


### Task 3
def CheckPresenceInList(ListReferences, rowForImport):
    return rowForImport in ListReferences

def GenerateBibliographicReferences(Books):
    Books.seek(0)
    reader = csv.reader(Books, delimiter=';')

    maxNumberOfBooks = 20
    filledPositions = 0
    ListReferences = []

    all_rows = list(reader)[1:]
    numberOfLines = len(all_rows)

    while filledPositions < maxNumberOfBooks and filledPositions < numberOfLines:
        rowNumberForImport = random.randint(0, numberOfLines - 1)
        rowForImport = all_rows[rowNumberForImport]

        if not CheckPresenceInList(ListReferences, rowForImport):
            ListReferences.append(rowForImport)
            filledPositions += 1

    return ListReferences

def CreateTxtFile(ListReferences, filename="references.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for index, row in enumerate(ListReferences, start=1):
            author = row[2].strip()
            title = row[1].strip()
            year = row[3].strip()
            f.write(f"{index}. {author}. {title} - {year}\n")


### Task 4
def ParseAndExtractXMLFile(fileName="currency.xml"):
    xmlTree = ET.parse(fileName)
    xmlRoot = xmlTree.getroot()

    currencyDictionary = {}

    for valuteNode in xmlRoot.findall("Valute"):
        currencyName = valuteNode.find("Name").text.strip()
        currencyCharCode = valuteNode.find("CharCode").text.strip()
        currencyDictionary[currencyName] = currencyCharCode

    for currencyName, currencyCharCode in currencyDictionary.items():
        print(f"{currencyName} - {currencyCharCode}")

    return currencyDictionary


### Task 5
def OutputListOfUniquePublishers(Books):
    Books.seek(0)
    csvReader = csv.DictReader(Books, delimiter=';')
    
    listOfAllPublishers = []
    for row in csvReader:
        listOfAllPublishers.append(row['Publisher'])

    uniquePublishers = set(listOfAllPublishers)

    print("List of unique publishers:")
    for publisher in uniquePublishers:
        print(publisher)
    
    return uniquePublishers


### Task 6
def OutputTop20MostPopularBooks(Books):
    Books.seek(0)
    csvReader = csv.DictReader(Books, delimiter=';')
    
    listOfBooksWithDownloads = []
    for row in csvReader:
        bookTitle = row['Book-Title']
        downloads = int(row['Downloads'])
        listOfBooksWithDownloads.append((bookTitle, downloads))

    listOfBooksWithDownloads.sort(key=lambda x: x[1], reverse=True)

    print("Top 20 most popular books (by downloads):")
    topCount = min(20, len(listOfBooksWithDownloads))
    for rank in range(topCount):
        bookTitle, totalDownloads = listOfBooksWithDownloads[rank]
        print(f"{rank+1}. {bookTitle} - {totalDownloads} downloads")



### Main body of program
with open('books-en.csv') as Books:

    ### Task 1
    FindTitlesLonger30(Books)
    FindTitlesLonger30Short(Books)

    ### Task 2
    FindTheBookByAuthor(Books)

    ### Task 3
    CreateTxtFile(GenerateBibliographicReferences(Books))

    ### Task 5
    OutputListOfUniquePublishers(Books)

    ### Task 6
    OutputTop20MostPopularBooks(Books)


    ### Task 4
    ParseAndExtractXMLFile("currency.xml")