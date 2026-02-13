from morse_data import morse_dict

print('This is Text to Morse converter!')
print("Enter some text and it'll be converted to the Morse code.\n")

users_decision_to_continue = True
while users_decision_to_continue:
    users_input = input('Enter your text: ')
    final_morse_string = ''

    for letter in users_input:
        if letter == ' ':
            final_morse_string += '       '
        elif letter.upper() in morse_dict:
            final_morse_string += morse_dict[letter.upper()]
            if users_input.index(letter) != len(users_input) - 1:
                final_morse_string += '   '
        else:
            print(f'Unknown letter: {letter}')

    print('Your Morse Code is:')
    print(final_morse_string)

    users_answer = input("Do you want to continue? Y/N: ")
    if users_answer.lower() == 'n':
        users_decision_to_continue = False
