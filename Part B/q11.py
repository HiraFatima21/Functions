def is_palindrome(word):
    word = word.lower()
    if word ==word[::-1]:
        return True
    else:
      return False
  
print(is_palindrome("Madam"), is_palindrome("Lahore")) 