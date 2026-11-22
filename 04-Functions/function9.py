def count_vowels(text):
    count = 0
    for char in text:
      if char.lower() in 'aeiyou':
         count += 1
    return count

if __name__ == '__main__':
   print(count_vowels('Hello'))

