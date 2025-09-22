word="Amazing World"
word=word[1:7:2]
print(word)

sentence="My hobby is reading books"
sentence=sentence[:7]
print(sentence)
word2="Elsa and Anna"
word2=word[-13:-2]
print(word2)

'''Think of slicing like this:
string[start:end:step]
Take the character at start.
Then add step to the index.
Repeat until you reach or pass end.
word = "Amazing World"
print(word[1:7:2])
Now:
Start = 1 → take "m"
Add step (1+2=3) → take "z"
Add step (3+2=5) → take "n"
Add step (5+2=7) → stop (because 7 is the end boundary, excluded).
Result = "mzn" '''