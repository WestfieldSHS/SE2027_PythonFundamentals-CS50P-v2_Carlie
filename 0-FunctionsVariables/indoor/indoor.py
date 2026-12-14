# SOLUTION 1 - STANDARD
# raw_input = input("Enter a word or sentence: ")
# input_lowercase = raw_input.lower()
# print(input_lowercase)


# SOLUTION 2 - PASSING AN ARGUMENT TO A FUNCTION


# Takes an input, converts this to lowercase, then returns a string
def make_lowercase(raw_input):
    return raw_input.lower()


# Gets user input, calls a function to convert to input lowercase, then prints the returned value
def main():
    user_raw_input = input("Enter a word or sentence: ")
    input_lowercase = make_lowercase(user_raw_input)
    print(input_lowercase)


if __name__ == "__main__":
    main()
