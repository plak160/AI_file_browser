import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, accuracy_score
from sklearn.model_selection import train_test_split

FOLDER = "artykuly_wiki" 

texts = []
labels = []

for fname in sorted(os.listdir(FOLDER)):
    if fname.endswith(".txt"):
        label = fname.split("_")[0] 
        with open(os.path.join(FOLDER, fname), "r", encoding="utf-8") as f:
            texts.append(f.read())
            labels.append(label)

def clean_text(text):
    return " ".join(re.findall(r"\b[a-ząćęłńóśźż]{3,}\b", text.lower()))

texts_clean = [clean_text(t) for t in texts]

X_train, X_test, y_train, y_test = train_test_split(
    texts_clean, labels, test_size=0.3, random_state=42, stratify=labels
)

vectorizer = TfidfVectorizer(max_features=1000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_vec, y_train)
y_pred = model.predict(X_test_vec)

print(f"\n Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%\n")
print("Report:")
print(classification_report(y_test, y_pred))


plik_lista = [fname for fname in sorted(os.listdir(FOLDER)) if fname.endswith(".txt")]
przypisania = {}
for fname, text in zip(plik_lista, texts_clean):
    wektor = vectorizer.transform([text])
    przypisania[fname] = model.predict(wektor)[0]

