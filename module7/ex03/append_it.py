import sys

if len(sys.argv) == 1:
    print("none")
else:
    for parameter in sys.argv[1:]:
        if parameter.find("ism") != len(parameter) - 3:
            print(parameter + "ism")