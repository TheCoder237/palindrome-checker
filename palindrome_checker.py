print("Palindrome Checker")
print("-" * 20) 

def is_palindrome(word):
    word = word.lower().replace(" ", "")

    if len(word) <= 1:
        return True
    if word[0] != word[-1]:
        return False
    return is_palindrome(word[1:-1])

while True:
    text = input("Enter a word or phrase: ").strip()
    if text:
        break
    print("Please enter a word or phrase\n")

if is_palindrome(text):
    print(f"{text} is a palindrome!")
else:
    print(f"{text} is NOT a palindrome!")
