#Part 1
def file_exists(fn: str) -> bool:
    try:
        myFile = open(fn, "r")
        myFile.close
        return True
    except FileNotFoundError:
        return False

def isInvalid(line):
    for i in range(len(line)):
            try:
                line[i] = int(line[i])
            except ValueError:
                return True
    return False

def printCol(row, col, num):
            try:
                num = int(num)
                return num
            except ValueError:
                print("Row ", row, end="")
                print(",", "Col ", col, " was invalid")



def load_data(fn: str) -> tuple[int, list[list[int]]]:
    totalList = []
    fileCheck = file_exists(fn)
    numCount = 0
    if fileCheck == True:
        myFile = open(fn, "r")
        line = myFile.readline()
        row = 0
        while line != "":
            line = line.replace("\n", "")
            line = line.split(",")
            line = list(line)
            lineCheck = isInvalid(line)
            if lineCheck == True:
                newLine = []
                for i in range(len(line)):
                    decide = printCol(row, i, line[i])
                    if isinstance(decide, int):
                        newLine += [decide]
                totalList += [newLine]
                numCount += len(newLine)
            else:
                totalList += [line]
                numCount += len(line)
            line = myFile.readline()
            row += 1
        myFile.close()
        return numCount, totalList
    else:
        return -1, totalList
def save_data(fn: str, data: list[tuple[float, float, tuple[int, ...]]]) -> None:
    myFile = open(fn, "w")
    for i in range(len(data)):
        line = data[i]
        if len(line[2]) == 1:
            lst = []
            lst += [str(line[0])]
            lst += [str(line[1])]
            lst.append(str(line[2][0]))
            line = ",".join(lst)
            pass
        else:
            line = str(line)
            line = line.replace("(", "")
            line = line.replace(")", "")
        line = line.replace(" ", "")
        myFile.write(line)
        myFile.write("\n")
    myFile.close()

#Part 2
def round(startNum):
    num = startNum * 10
    if (num % 1) >= 0.5:
        num += 1
        num //= 1
        num /= 10
    else:
        num //= 1
        num /= 10
    return num
    
def find_mean(lst: list[int]) -> float:
    assert len(lst) != 0, "List needs at least on input"
    total = 0
    for i in range(len(lst)):
        total += lst[i]
    mean = total / len(lst)
    mean = round(mean)
    return mean

def minimum(lst):
    statement = 1 #True
    for i in range(len(lst) - 1):
       if lst[i] > lst[i + 1]:
           statement = 0 #False
           return statement
    return statement

def bubble_sort(lst):
        if len(lst) == 0:
            return lst
        statement = minimum(lst)
        original = 0

        for i in range(len(lst) - 1):
            if lst[i] > lst[i + 1]:
                original = lst[i + 1]
                lst[i + 1] = lst[i]
                lst[i] = original
        if statement == 1:
            return lst
        return bubble_sort(lst)

def find_median(lst: list[int]) -> float:
    lst = bubble_sort(lst)
    assert len(lst) != 0, "List needs at least on input"
    if len(lst) % 2 == 0:
        biggerIndex = len(lst) // 2
        smallerIndex = (len(lst) // 2) - 1
        median = (lst[biggerIndex] + lst[smallerIndex]) / 2
        median = round(median)
        return median
    else:
        index = len(lst) // 2
        median = round(lst[index])
        return median

def find_mode(lst: list[int]) -> tuple:
    assert len(lst) != 0, "List needs at least on input"
    total = []
    singleList = []
    for i in range(len(lst)):
        num = lst[i]
        check = False
        for a in range(len(total)):
            if num == total[a][1]:
                check = True
        if (len(total) == 0) or check == False:
            count = 1
            for a in range(i + 1, len(lst)):
                if num == lst[a]:
                    count += 1
            singleList += [count]
            singleList += [lst[i]]
            if len(total) == 0:
                total += [singleList]
                singleList = []
            else:
                if total[0][0] > singleList[0]:
                    singleList = []
                elif total[0][0] == singleList[0]:
                    total += [singleList]
                    singleList = []
                else:
                    total = []
                    total += [singleList]
                    singleList = []
    justNum = []
    for i in range(len(total)):
        justNum += [total[i][1]]
    tup = tuple(justNum)
    return tup

#Part 3
def analysis(fn_in: str, fn_out: str) -> None:
    tup = load_data(fn_in)
    lst = tup[1]
    totalLst = []
    for i in range(len(lst)):
        mean = find_mean(lst[i])
        median = find_median(lst[i])
        mode = find_mode(lst[i])
        addTup = (mean, median, mode)
        totalLst += [addTup]
    print(tup[0], "integers were loaded")
    save_data(fn_out, totalLst)

def main():
    analysis("TripleM/dataset_2.csv", "TripleM/outTest.csv")
    pass


if __name__ == "__main__":
    main()