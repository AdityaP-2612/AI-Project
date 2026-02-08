from training_data import texts, labels
from data_augmentation import augment_sentence

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC

# -----------------------------------
# DATA AUGMENTATION (TRAINING ONLY)
# -----------------------------------

aug_texts = []
aug_labels = []

for text, label in zip(texts, labels):
    aug_texts.append(text)
    aug_labels.append(label)

    augmented_text = augment_sentence(text)
    aug_texts.append(augmented_text)
    aug_labels.append(label)

# -----------------------------------
# TRAIN MODEL
# -----------------------------------

vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
X = vectorizer.fit_transform(aug_texts)

model = LinearSVC()
model.fit(X, aug_labels)

print("Fake News Detection System")
print("Model trained successfully.\n")

# -----------------------------------
# USER INPUT
# -----------------------------------

while True:
    sentence = input("Enter a news sentence (or type exit to stop): ")

    if sentence.lower() == "exit":
        print("Program stopped.")
        break

    sentence_vector = vectorizer.transform([sentence])
    prediction = model.predict(sentence_vector)

    print("Prediction:", prediction[0])
    print()
