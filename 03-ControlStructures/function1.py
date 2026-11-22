def letter_check(text):
    count = 0
    for char in text:
        if char == 'e':
            count+= 1
    return count


if __name__ == '__main__':
    print(letter_check('You never get a second chance to make a first impression'))