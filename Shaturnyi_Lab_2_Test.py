import csv
import statistics


def Print_Slice(start_position, end_position, Coffe_File):
    Coffe_File.seek(0)
    reader = csv.reader(Coffe_File, delimiter=',')
    for row in range(end_position):
        line = next(reader)
        if row >= start_position:
            print(line)
        

def Find_Pupular(Coffe_File):
    Coffe_File.seek(0)
    reader = csv.DictReader(Coffe_File, delimiter=',')
    drinks = []
    for row in reader:
        drink_name = row['coffee_name']
        drinks.append(drink_name)
    result = statistics.mode(drinks)
    print(result)
    counter = {drink_name: 0 for drink_name in drinks}

    for drink_name in drinks:
        counter[drink_name] += 1
    print(counter)
    print(max(counter, key=lambda k: counter[k]))


def month_incomes(Coffe_File):
    Coffe_File.seek(0)
    month = input('Enter the month: ')
    reader = csv.DictReader(Coffe_File, delimiter=',')
    income = 0
    for row in reader:
        if row['Monthsort'] == month:
            income += float(row['money'])
    print(income)


with open('Coffe_sales.csv') as Coffe_File:
    csv.reader(Coffe_File, delimiter=',')
    #Print_Slice(3, 9, Coffe_File)
    Find_Pupular(Coffe_File)
    month_incomes(Coffe_File)