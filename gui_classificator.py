import os
import re
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.metrics import accuracy_score
from sklearn.metrics.pairwise import cosine_similarity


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
    przypisania[fname] = model.predict(wektor)[0].lower()


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Topic Classifier")
        self.geometry("700x500")

        self.label = tk.Label(self, text="Choose option:")
        self.label.pack(pady=10)

        self.button_file = tk.Button(self, text="Check file", command=self.open_file)
        self.button_file.pack(pady=5)

        self.button_search = tk.Button(self, text="Search by topic", command=self.search_by_topic)
        self.button_search.pack(pady=5)

        self.button_stats = tk.Button(self, text="Model statistics", command=self.show_stats)
        self.button_stats.pack(pady=5)

        self.button_search_combined = tk.Button(self, text="Search by content and topic", command=self.search_by_content_and_topic)
        self.button_search_combined.pack(pady=5)



        self.result = tk.Text(self, wrap="word", height=20)
        self.result.pack(padx=10, pady=10, fill="both", expand=True)

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if not path:
            return

        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
        except Exception as e:
            messagebox.showerror("Error", f"Cannot open file: {e}")
            return

        clean = clean_text(content)
        vec = vectorizer.transform([clean])
        predicted = model.predict(vec)[0]

        fname = os.path.basename(path)

        self.result.delete("1.0", tk.END)
        self.result.insert(tk.END, f"File: {fname}\n")
        self.result.insert(tk.END, f"Predicted category: {predicted.upper()}\n\n")
        self.result.insert(tk.END, content[:2000] + ("..." if len(content) > 2000 else ""))

        existing_texts = []
        existing_names = []
        for f in przypisania.keys():
            with open(os.path.join(FOLDER, f), "r", encoding="utf-8") as doc:
                existing_texts.append(clean_text(doc.read()))
                existing_names.append(f)

        all_vecs = vectorizer.transform(existing_texts + [clean])
        sims = cosine_similarity(all_vecs[-1], all_vecs[:-1])[0]
        max_sim = max(sims) if sims.size > 0 else 0
        if max_sim > 0.85:
            dupe_index = sims.argmax()
            dupe_file = existing_names[dupe_index]
            cont = messagebox.askyesno("Similar file!", f"File is very similar to '{dupe_file}' (similarity={max_sim:.2f}). Do you want to add it anyway?")
            if not cont:
                return


        confirm = messagebox.askyesno("Confirmation", f"Do you want to assign file '{fname}' to category '{predicted}'?")
        if confirm:
            file_name = simpledialog.askstring("File name", "Enter new file name (or leave empty to use original):")
            if file_name:
                new_name = f"{predicted}_{file_name}.txt"
            else:
                new_name = f"{predicted}_{fname}.txt"

            new_path = os.path.join(FOLDER, new_name)
            try:
                shutil.copy(path, new_path)
                przypisania[new_name] = predicted
                messagebox.showinfo("Saved", f"File added as: {new_name}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {e}")


    def search_by_topic(self):
        topic = simpledialog.askstring("Topic", "Enter category (sport, technology, history, cinema, medicine):")
        if not topic:
            return
        results = [fname for fname, cat in przypisania.items() if cat == topic.lower()]

        self.result.delete("1.0", tk.END)
        if results:
            self.result.insert(tk.END, f"Articles in category '{topic}':\n\n")
            for f in results:
                self.result.insert(tk.END, f"– {f}\n")
        else:
            self.result.insert(tk.END, "❌ No articles found in this category.")

    def show_stats(self):
        X_test_vec = vectorizer.transform(X_test)
        y_pred = model.predict(X_test_vec)

        self.result.delete("1.0", tk.END)
        self.result.insert(tk.END, "Model statistics (on test set):\n\n")
        self.result.insert(tk.END, f"Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%\n\n")
        self.result.insert(tk.END, classification_report(y_test, y_pred))

    def search_by_content_and_topic(self):
        query = simpledialog.askstring("Search", "Enter word or phrase to search:")
        if not query:
            return

        topic = simpledialog.askstring("Category (optional)", "Enter category (e.g. sport, cinema) or leave empty:")
        topic = topic.lower().strip() if topic else None

        query_clean = clean_text(query)
        query_vec = vectorizer.transform([query_clean])

        results = []
        for fname in os.listdir(FOLDER):
            if not fname.endswith(".txt"):
                continue
            category = przypisania.get(fname, "").lower().strip()
            if topic and category != topic:
                continue
            try:
                with open(os.path.join(FOLDER, fname), "r", encoding="utf-8") as f:
                    doc_clean = clean_text(f.read())
                    doc_vec = vectorizer.transform([doc_clean])
                    sim = cosine_similarity(query_vec, doc_vec)[0][0]
                    if sim > 0.02:
                        results.append((sim, fname))
            except Exception as e:
                print(f"Error with file {fname}: {e}")

        results.sort(reverse=True)

        self.result.delete("1.0", tk.END)
        if results:
            self.result.insert(tk.END, f"Results for phrase: \"{query}\"" + (f" in category '{topic}'" if topic else "") + ":\n\n")
            for sim, fname in results[:10]:
                self.result.insert(tk.END, f"{fname} (similarity: {sim:.2f})\n")
        else:
            self.result.insert(tk.END, "No matching articles found.")



if __name__ == "__main__":
    app = App()
    app.mainloop()
