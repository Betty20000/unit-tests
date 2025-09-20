from squarecalculator import calc_square


# test with assertion and exceptions

def main():
    square_test()

def square_test():
    try:
        assert calc_square(2) == 4
    except AssertionError:
        print("2 * 2 is not 4")
    '''else:
        print("2 * 2 is 4")'''

    try:
        assert calc_square(3) == 9
    except AssertionError:
        print("3 * 3 is not 9")


if __name__ == "__main__":
    main()

