def count_vowels (text):
    vowels = "aeiou"
    count = 0
    for letter in text :
     if letter.lower()in vowels:
        count += 1
        
        return count
print(count_vowels("Bahawalpur")) 