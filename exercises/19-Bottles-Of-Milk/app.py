
def number_of_bottles():
    num_bottles, num = 99, -1
    songStr = ""

    for i in range(num_bottles, num, -1):
        if (i == 0):
            songStr += ("No more bottles of milk on the wall, no more bottles of milk. Go to the store and buy some more, 99 bottles of milk on the wall.\n")

        elif (i == 1):
            songStr += ("1 bottle of milk on the wall, 1 bottle of milk. Take one down and pass it around, no more bottles of milk on the wall.\n")

        elif (i == 2):
            songStr += ("2 bottles of milk on the wall, 2 bottles of milk. Take one down and pass it around, 1 bottle of milk on the wall.\n")

        else:
            songStr += (str(i) + " bottles of milk on the wall, " + str(i) + " bottles of milk. Take one down and pass it around, " + str(i-1) + " bottles of milk on the wall.\n")

    print(songStr)


number_of_bottles()
