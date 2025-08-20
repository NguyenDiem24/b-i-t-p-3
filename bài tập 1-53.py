# 1. Write a Python program to calculate the length of a string.
def c1(string):
    return len(string)
print(c1("google.com"))

# 2. Write a Python program to count the number of characters (character frequency) in a string.
# Sample String : google.com'
# Expected Result : {'g': 2, 'o': 3, 'l': 1, 'e': 1, '.': 1, 'c': 1, 'm': 1}
def c2(string):
    frequency = {i: string.count(i) for i in string}
    return frequency
print(c2("google.com"))

# 3. Write a Python program to get a string made of the first 2 and last 2 characters of a given
# string. If the string length is less than 2, return the empty string instead.
# Sample String : 'w3resource'
# Expected Result : 'w3ce'
# Sample String : 'w3'
# Expected Result : 'w3w3'
# Sample String : ' w'
# Expected Result : Empty String
def c3(string):
    try:
        new_string = string[0]+string[1]+string[-2]+string[-1]
        return new_string
    except:
        return "empty string"
print(c3("w3resource"), c3("w3"), c3(" w"))

# 4. Write a Python program to get a string from a given string where all occurrences of its first
# char have been changed to '$', except the first char itself.
# Sample String : 'restart'
# Expected Result : 'resta$t'
def c4(string):
    first = string[0]
    new_string = first
    for i in string[1::]:
        if i == first:
            i = "$"
        new_string += i
    return new_string
print(c4("restart"))

# 5. Write a Python program to get a single string from two given strings, separated by a space and
# swap the first two characters of each string.
# Sample String : 'abc', 'xyz'
# Expected Result : 'xyc abz'
def c5(string_1, string_2):
    return string_2 + " " + string_1
print(c5("abc", "xyz"))

# 6. Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If
# the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is
# less than 3, leave it unchanged.
# Sample String : 'abc'
# Expected Result : 'abcing'
# Sample String : 'string'
# Expected Result : 'stringly'
def c6(string):
    if len(string) < 3:
        return string
    elif string[-3:] == "ing":
        return string + "ly"
    return string + "ing"
print(c6("abc"), c6("string"))

# 7. Write a Python program to find the first appearance of the substrings 'not' and 'poor' in a given
# string. If 'not' follows 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the
# resulting string.
# Sample String : 'The lyrics is not that poor!'
# 'The lyrics is poor!'
# Expected Result : 'The lyrics is good!'
# 'The lyrics is poor!'
def c7(string):
    try:
        if string.index("not") < string.index("poor"):
            return string[:string.index("not")] + "good" + string[string.index("poor")+4:]
    except:
        return string
print(c7("The lyrics is not that poor!"), c7("The lyrics is poor!"))

# 8. Write a Python function that takes a list of words and return the longest word and the length
# of the longest one.
# Sample Output:
# Longest word: Exercises
# Length of the longest word: 9
def c8(list):
    longest_word = list[0]
    for i in list[1::]:
        if len(i) > len(longest_word):
            longest_word = i
    return "longest_word: " + longest_word + " length: " + str(len(longest_word))
print(c8(["Exercises", "Python", "Code"]))

# 9. Write a Python program to remove the nth index character from a nonempty string.
def c9(string,n):
    return string.replace(string[n],"")
print(c9("w3resource", 2))

# 10. Write a Python program to change a given string to a newly string where the first and last chars have been exchanged.
def c10(string):
    return string[-1] + string[1:-1] + string[0]
print(c10("w3resource"))

# 11. Write a Python program to remove characters that have odd index values in a given string.
def c11(string):
    new_string = ""
    for i in range(len(string)):
        if i % 2 == 0:
            new_string += string[i]
    return new_string
print(c11("w3resource"))

# 12. Write a Python program to count the occurrences of each word in a given sentence.
def c12(string):
    frequency = {i: string.count(i) for i in string}
    return frequency
print(c12("the quick brown"))

# 13. Write a Python script that takes input from the user and displays that input back in upper and lower cases.
def c13(string):
    return "Upper: " + string.upper() + "lower: " + string.lower()
print(c13("Python"))

# 14. Write a Python program that accepts a comma-separated sequence of words as input and
# prints the distinct words in sorted form (alphanumerically).
# Sample Words : red, white, black, red, green, black
# Expected Result : black, green, red, white,red
def c14(string):
    list = string.split(",")
    list.sort()
    return list
print(c14("red, white, black, red, green, black"))

# 15. Write a Python function to create an HTML string with tags around the word(s).
# Sample function and result :
# add_tags('i', 'Python') -> '<i>Python</i>'
# add_tags('b', 'Python Tutorial') -> '<b>Python Tutorial </b>'
def c15(a,b):
  return f'<{a}>{b}</{a}>'
print(c15("i", "Python"), c15("b", "Python Tutorial"))


# 16. Write a Python function to insert a string in the middle of a string.
# Sample function and result :
# insert_sting_middle('[[]]<<>>', ' Python') -> [[Python]]
# insert_sting_middle('{{}}', 'PHP') -> {{PHP}}
def c16(a,b):
  return a[:len(a)//2] + b + a[len(a)//2:]
print(c16("[[]]<<>>", "Python"), c16("{{}}", "PHP"))


# 17. Write a Python function to get a string made of 4 copies of the last two characters of a
# specified string (length must be at least 2).
# Sample function and result :
# insert_end('Python') -> onononon
# insert_end('Exercises') -> eseseses
def c17(string):
    return string[-2:] + string[-2:] +string[:-2] +string[-2:]
print(c17("python"), c17("exercises"))

# 18. Write a Python function to get a string made of the first three characters of a specified string.
# If the length of the string is less than 3, return the original string.
# Sample function and result :
# first_three('ipy') -> ipy
# first_three(' python') -> pyt
def c18(string):
  try:
    return string[:3]
  except:
    return string
print(c18("ipy"), c18("python"))

# 19. Write a Python program to get the last part of a string before a specified character.
# https://www.w3resource.com/python-exercises
# https://www.w3resource.com/python
def c19(string,k):
  return string[:string.index(k)]
print(c19("https://www.w3resource.com/python", "/"))


# 20. Write a Python function to reverse a string if its length is a multiple of 4.
def c20(string):
  if len(string) % 4 == 0:
    return string[::-1]
  return string
print(c20("abcd"), c20("abc"))

# 21. Write a Python function to convert a given string to all uppercase if it contains at least uppercase characters in the first 4 characters.
def c21(string):
  count = sum(1 if i.isupper() else 0 for i in string[:4])
  if count >= 2:
    return string.upper()
  return string
print(c21("PYthOn"))


# 22.Write a Python program to sort a string lexicographically.
def c22(string):
  if len(string)<=1:
    return string
  p = string[0]
  l = ''.join([i for i in string[1:] if i.lower() <= p.lower()])
  r = ''.join([i for i in string[1:] if i.lower() > p.lower()])
  return c22(l) + p + c22(r)
print(c22("w3resource"))


# 23. Write a Python program to remove a newline in Python.
def c23(text):
    return text.replace("\n", " ")
print(c23("Hello\nWorld"))

# 24. Write a Python program to check whether a string starts with specified characters.
def c24(string,list_characters):
  if string[0] in list_characters:
    return True
  return False
print(c24("Python", ['P', 'J']))


# 25. Write a Python program to create a Caesar encryption.
# Note : In cryptography, a Caesar cipher, also known as Caesar's cipher, the shift cipher, Caesar's
# code or Caesar shift, is one of the simplest and most widely known encryption techniques. It is a
# type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed
# number of positions down the alphabet. For example, with a left shift of 3, D would be replaced
# by A, E would become B, and so on. The method is named after Julius Caesar, who used it in his
# private correspondence.
def c25(string, k):
    alphabet_lower = 'abcdefghijklmnopqrstuvwxyz'
    result = ''
    for i in string.lower():
        if i in alphabet_lower:
            new_index = (alphabet_lower.index(i) + k) % 26
            result += alphabet_lower[new_index]
        else:
            result += i
    return result
print(c25("Python", 3))


# 26. Write a Python program to display formatted text (width=50) as output.
def c26(text):
    text = c23(text)
    k = 50
    u = 0
    while u + k < len(text):
        cut = u + k
        while cut > u and text[cut] != ' ':
            cut -= 1
        if cut == u:
            cut = u + k
        print(text[u:cut].strip())
        u = cut + 1
    print(text[u:])
    return
print(c26("The quick brown fox jumps over the lazy dog"))

# 27. Write a Python program to remove existing indentation from all of the lines in a given text.
def c27(text):
  lines = text.splitlines()
  lst = [i.lstrip() for i in lines]
  return '\n'.join(lst)
print(c27("    Hello\n        World"))

# 28. Write a Python program to add prefix text to all of the lines in a string.
def c28(text, prefix_text):
  lines = text.splitlines()
  lst = [prefix_text + i for i in lines]
  return '\n'.join(lst)
print(c28("Hello\nWorld", ">> "))

# 29. Write a Python program to set the indentation of the first line.
def c29(text, indent):
    lines = text.splitlines()
    if lines:
        lines[0] = ' ' * indent + lines[0].lstrip()
    return '\n'.join(lines)
print(c29("Hello\nWorld", 4))


# 30. Write a Python program to print the following numbers up to 2 decimal places.
def c30(numbers):
  return [f'{n:.2f}' for n in numbers]
print(c30([3.14159, 2.71828]))


# 31. Write a Python program to print the following numbers up to 2 decimal places with a sign.
def c31(numbers):
  return [f'{n:+.2f}' for n in numbers]
print(c31([3.14159, -2.71828]))

# 32. Write a Python program to print the following positive and negative numbers with no decimal places.
def c32(numbers):
  return [f'{int(n): d}' for n in numbers]
print(c32([3.14159, -2.71828]))

# 33. Write a Python program to print the following integers with zeros to the left of the specified width.
def c33(number, width):
    return f"{number:0{width}d}"
print(c33(42, 5))

# 34. Write a Python program to print the following integers with '*' to the right of the specified width.
def c34(number, width):
    return f"{number:*<{width}}"
print(c34(42, 5))



# 35. Write a Python program to display a number with a comma separator.
def c35(number):
    return f"{number:,}"
print(c35(1234567))


# 36. Write a Python program to format a number with a percentage.
def c36(number):
    return f"{number:.2%}"
print(c36(0.75))

# 37. Write a Python program to display a number in left, right, and center aligned with a width of 10.
def c37(number):
    print(f"{number:<10}")
    print(f"{number:>10}")
    print(f"{number:^10}")
print(c37(42))


# 38. Write a Python program to count occurrences of a substring in a string.
def c38(string, sub):
    return string.count(sub)
print(c38("hello hello", "hello"))


# 39. Write a Python program to reverse a string.
def c39(string):
    return string[::-1]
print(c39("Python"))



# 40. Write a Python program to reverse words in a string.
def c40(string):
    return ' '.join(reversed(string.split()))
print(c40("The quick brown"))



# 41. Write a Python program to strip a set of characters from a string.
def c41(string, chars):
    return ''.join(c for c in string if c not in chars)
print(c41("Python", "yt"))


# 42. Write a Python program to count repeated characters in a string.
# Sample string: 'thequickbrownfoxjumpsoverthelazydog'
# Expected output :
# o 4
# e 3
# u 2
# h 2
# r 2
# t 2
def c42(string):
    freq = {}
    for c in string:
        freq[c] = freq.get(c, 0) + 1
    repeated = {k: v for k, v in freq.items() if v > 1}
    return repeated
print(c42("thequickbrownfoxjumpsoverthelazydog"))

# 43. Write a Python program to print the square and cube symbols in the area of a rectangle and
# the volume of a cylinder.
# Sample output:
# The area of the rectangle is 1256.66cm2
# The volume of the cylinder is 1254.725cm3
def c43(area, volume):
    print(f"The area of the rectangle is {area}cm\u00b2")
    print(f"The volume of the cylinder is {volume}cm\u00b3")
print(c43(1256.66, 1254.725))

# 44. Write a Python program to print the index of a character in a string.
# Sample string: w3resource
# Expected output:
# Current character w position at 0
# Current character 3 position at 1
# Current character r position at 2
# - - - - - - - - - - - - - - - - - - - - - - - - -
# Current character c position at 8
# Current character e position at 9
def c44(string):
    for i, c in enumerate(string):
        print(f"Current character {c} position at {i}")
print(c44("w3resource"))


# 45. Write a Python program to check whether a string contains all letters of the alphabet.
def c45(string):
    return set(string.lower()) >= set('abcdefghijklmnopqrstuvwxyz')
print(c45("abcdefghijklmnopqrstuvwxyz"))

# 46. Write a Python program to convert a given string into a list of words.
# Sample Output:
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
def c46(string):
    return string.split()
print(c46("The quick brown fox"))

# 47. Write a Python program to lowercase the first n characters in a string.
def c47(string, n):
    return string[:n].lower() + string[n:]
print(c47("Python", 2))

# 48. Write a Python program to swap commas and dots in a string.
# Sample string: "32.054,23"
# Expected Output: "32,054.23"
def c48(string):
    string = string.replace(',', '@').replace('.', ',').replace('@', '.')
    return string
print(c48("32.054,23"))

# 49. Write a Python program to count and display vowels in text.
def c49(text):
    vowels = 'aeiouAEIOU'
    count = sum(1 for c in text if c in vowels)
    print(count)
    for v in vowels:
        if text.count(v) > 0:
            print(v, text.count(v))
print(c49("hello"))

# 50. Write a Python program to split a string on the last occurrence of the delimiter.
def c50(string, delim):
    return string.rsplit(delim, 1)
print(c50("a,b,c", ","))

# 51. Write a Python program to find the first non-repeating character in a given string.
def c51(string):
    seen = {}
    for c in string:
        seen[c] = seen.get(c, 0) + 1
    for c in string:
        if seen[c] == 1:
            return c
    return None
print(c51("abcba"))


# 52. Write a Python program to print all permutations with a given repetition number of characters of a given string.
def c52(string, rep):
    from itertools import product
    return [''.join(p) for p in product(string, repeat=rep)]
print(c52("ab", 2))

# 53. Write a Python program to find the first repeated character in a given string.
def c53(string):
    seen = set()
    for c in string:
        if c in seen:
            return c
        seen.add(c)
    return None
print(c53("abcba"))



