import sys

if len(sys.argv) != 2:
    print("none")
else:
    count = 0

    for character in sys.argv[1]:
        if character == "z":
            print("z", end="")
            count += 1

    if count == 0:
        print("none")
    else:
        print()