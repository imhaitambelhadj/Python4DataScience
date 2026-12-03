import sys
def whatis():
    nbr = int(sys.argv[1])
    if nbr % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")
