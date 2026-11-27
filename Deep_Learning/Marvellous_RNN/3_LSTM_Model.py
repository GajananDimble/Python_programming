#################################
# Step 1 : Import required libraaries
#################################

from tensorflow.keras.datasets import imdb
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense
from tensorflow.keras.preprocessing.sequence import pad_sequences

#################################
# Step 2 : Configuration of Values
#################################

VOCAB_SIZE = 10000 # Consider most frequent 10000 unique words
MAX_LENGTH = 200   # Consider maximum 200 words in review

#################################
# Step 3 : Load the IMDB dataset
#################################
border = "-"*40

print(border)
print("Movie Review Sentiment Analysis using LSTM")
print(border)

print("Loading the dataset..")

(X_train,Y_train),(X_text,Y_test) = imdb.load_data(num_words = VOCAB_SIZE)

print("IMDB dataset loaded succesfully")

print("Number of training reviews :",len(X_train))
print("Number of testing reviews :",len(X_text))

#################################
# X_train :  Reviews used for training
# Y_train :  Actual sentiments of training
# X_test :   
# Y_test :

# Sentiments :
# 0 -> Negatiive Sentiment
# 1 -> Positive Sentimennt
#################################

#################################
# Step 4 : Load the word dictionary
#################################

word_index = imdb.get_word_index()

# Dictionary contains mapping of word and its corrrsponding number
# drishyam is good movie        -> (20 56 78 43)
# 20 -> drishyam
# 56 -> is
# 78 -> good
# 43 -> movie

#################################
# Step 5 : Create reverse dictionary
#################################

reverse_word_index = {}

for word,index in word_index.items():
    reverse_word_index[index+3] = word

#################################
# Step 6 : Function to decode the review (number to word)
#################################

def DecodeReview(encoded_review):
    words = []

    for number in encoded_review:
        if number >= 3: # ignore first 3
            word = reverse_word_index.get(number,"?")
            words.append(word)

    return " ".join(words) # join the list of words   

#################################
# Step 7 : Display Sample review
#################################

print(border)
print("---------Sample Reviews---------")
print(border)      

for i in range (3,7):
    review = DecodeReview(X_train[i])

    print(border)
    print("Review number :",i+1)
    print("Review :")
    print(review)
    print(border)

    if Y_train[i] == 1:
        print("Sentiment : POSITIVE")
    else :
        print("Sentiment : Negative")    

#################################
# Step 8 : Padding
#################################

X_train_padded = pad_sequences(
    X_train,
    maxlen = MAX_LENGTH,

)

X_test_padded = pad_sequences(
    X_text,
    maxlen = MAX_LENGTH
)

print("Training data shape :",X_train_padded.shape)
print("Testing data shape :",X_test_padded.shape)

#################################
# Step 9 : Create LSTM model
#################################

model = Sequential()

model.add(
    Embedding(
        input_dim=VOCAB_SIZE,
        output_dim=32,  # Each word is represented in 32 values
    )
)
model.add(
    LSTM(
        units = 64 # Size of LSTM hidden state
    )
)
model.add(
    Dense(
        units = 1,     # One Output
        activation="sigmoid"   # Used to produce probability
    )
)
# Project Architecture
# Review -> Embedding -> LSTM -> Dense -> Sigmoid -> POsitive\Negative

#################################
# Step 10 : Compile the model
#################################

model.compile(
    optimizer = "adam",              # Algorithm to update weights
    loss = "binary_crossentropy",    # Loss Function
    metrics = ["accuracy"]           # measure Classification
)
print("Model Compile Succesfully")
#################################
# Step 11 : Train the model
#################################
print("Model Training")

model.fit(
    X_train_padded,             # Input training reviews
    Y_train,                    # Actual Sentiment labels
    epochs = 3,                 # Complete dataset gets processes 3 times
    batch_size = 64,            # Process 64 reviews in one batch
    validation_split = 0.2      # use 20% training for validation
)
print("Model training gets completed")
#################################
# Step 12 : Evaluate the model
#################################

accuracy = model.evaluate(
    X_test_padded,      # Testing reviews
    Y_test,             # Actual testing labels
    verbose = 0         # Don't display the process bar
)
print("Testing accuracy :",accuracy)

#################################
# Step 13 : Predict the Review
#################################
TEST_REVIEW_NUMBER = 0

original_review = X_text[TEST_REVIEW_NUMBER]
decoded_review = DecodeReview(original_review)

print("Review given to the model :")
print(decoded_review)

#################################
# Step 14 : Get the Actual Sentiment
#################################

actual_value = Y_test[TEST_REVIEW_NUMBER]

if actual_value == 1:
    actual_sentiment = "POSITIVE"
else:
    actual_sentiment = "NEGATIVE"

print("Actual Sntiment :",actual_sentiment)

#################################
# Step 15 : Predict the sentiment
#################################        

review_for_prediction = X_test_padded[TEST_REVIEW_NUMBER:TEST_REVIEW_NUMBER + 1]

prediction = model.predict(
    review_for_prediction,
    verbose = 0
)

probabiity = prediction[0][0]

if probabiity >=0.5:
    predicted_sentiment = "POSITIVE"
else:
    predicted_sentiment = "NEGATIVE"    

print(border)
print("Final Result")    
print(border)

print("Prediction Proability :",probabiity)
print("Actual Sentiment :",actual_sentiment)
print("Predicted Sentiment :",predicted_sentiment)

print(border)