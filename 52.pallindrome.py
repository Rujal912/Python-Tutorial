# define is_pallindrome function that take wordd in string as input
# and return True if it is palindrome else return false

# pallindrome - word that reads same backwards as forwards
# ex. "madam"
# ex. "naman"


# word = input("Enter your word: ")


def is_pallindrome(word):
    reversed_word = word[::-1]
    if word == reversed_word:
        return True
    return False

print(is_pallindrome("madam"))
print(is_pallindrome("horse"))


# OR  My logic

def is_pallindrome(word):
    if word == word[::-1]:
        return True
    return False

# print(is_pallindrome(word))
print(is_pallindrome("madam"))
print(is_pallindrome("horse"))

# OR

def is_pallindrome(word):
    return word == word[::-1]

print(is_pallindrome("madam"))
print(is_pallindrome("horse"))