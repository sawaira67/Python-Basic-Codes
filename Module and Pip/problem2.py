#install an external module and perform the operation of your interest.
from textblob import TextBlob
caption = TextBlob("His journal is absolutely beautiful")
caption = TextBlob("I hate youu")
print(caption.correct())  # Auto-corrects spelling
print(caption.sentiment)  # Returns polarity and subjectivity
