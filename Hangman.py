import random

def counter(word):      #Frequence counter
    d = {}
    for letter in word:
        if letter in d:
            d[letter] += 1
        else:
            d[letter] = 1
    return d

def remove_l(words, letter):        #Removes words with specific letter
    new_words = []
    for word in words:
        if letter in word:
            continue
        new_words.append(word)
    return new_words

def only_l(words, letter):      #Includes words with specific letter
    new_words = []
    for word in words:
        if letter in word:
            new_words.append(word)
    return new_words

def automate(words, visited):       #Selects the best letter based on frequency
    d = counter(''.join(words))
    d = dict(sorted(d.items(), key = lambda x:x[1], reverse=True))
    for i in d:
        if i not in visited:
            return i

def hangman(words):
    word = random.choice(words)
    letters = [i for i in word]
    user_guess = ["_"] * len(word)
    vis_char = set()
    tot_guess = 5
    guesses = tot_guess
    while guesses > 0:
        print(f"Word: {"".join(user_guess)}")
        cont = input("Enter to continue: ")
        user_inp = automate(words, vis_char)
        print(f"AI Guess: {user_inp}")
        if user_inp in letters:
            for i in range(len(letters)):
                if letters[i] == user_inp:
                    user_guess[i] = user_inp
            vis_char.add(user_inp)
            words = only_l(words, user_inp)
        else:
            guesses -= 1
            words = remove_l(words, user_inp)
        if user_guess == letters:
            print(f"Word: {word}")
            print("AI Wins")
            print("Guesses = ", tot_guess - guesses + 1)

            return
    print("AI Lost")
    print("Word: ", word)

words = [
    "apple", "banana", "cherry", "date", "elderberry",
    "fig", "grape", "honeydew", "kiwi", "lemon",
    "mango", "nectarine", "orange", "papaya", "quince",
    "raspberry", "strawberry", "tangerine", "ugli", "vanilla",
    "watermelon", "xigua", "yam", "zucchini", "apricot",
    "blackberry", "coconut", "dragonfruit", "eggplant", "feijoa",
    "guava", "hazelnut", "iceberg", "jackfruit", "kumquat",
    "lime", "mulberry", "nutmeg", "olive", "peach",
    "plum", "pear", "pineapple", "pomegranate", "radish",
    "spinach", "tomato", "turnip", "walnut", "yambean"
]
print("Automated Hangman Game")
hangman(words)