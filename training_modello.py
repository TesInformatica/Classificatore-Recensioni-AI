#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# !!!!!!!!!!  TRAINING DEL MODELLO  !!!!!!!!!!!!!!!!!!
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


import pandas as pd
import string
import pickle  # Serve per salvare i modelli finali
import os      # Serve per i percorsi delle cartelle

# Importo gli strumenti di Intelligenza Artificiale (Scikit-learn)
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


#--------------------------
# STEP 1 : CARICAMENTO DATI
#--------------------------

percorso_csv = "recensioni_hotel_sintetiche.csv"

print(f"📂 Carico il file da: {percorso_csv}")

# Leggo il CSV
try:
    df = pd.read_csv(percorso_csv)
    print("✅ File caricato! Ecco le prime 3 righe:")
    print(df.head(3))
except FileNotFoundError:
    print("❌ ERRORE: Non trovo il file CSV! Hai eseguito lo Step 1?")
    exit() # Ferma il programma se non c'è il file


#--------------------------------
# STEP 2 : PREPROCESSING (PULIZIA)
#--------------------------------

# Definisco una funzione che pulisce il testo
def pulisci_testo(testo):
    # a. Converto in minuscolo ("CIAO" -> "ciao")
    testo = testo.lower()
    # b. Tolgo la punteggiatura ("ciao!" -> "ciao")
    # string.punctuation contiene tutti i simboli come ! ? . ,
    testo = testo.translate(str.maketrans('', '', string.punctuation))
    return testo

print("\n🧹 Sto pulendo le recensioni (minuscolo e niente punteggiatura)...")
# Applico la funzione a tutta la colonna 'testo'
df['testo_pulito'] = df['testo'].apply(pulisci_testo)

# Esempio di pulizia
print(f"PRIMA: {df['testo'].iloc[0]}")
print(f"DOPO:  {df['testo_pulito'].iloc[0]}")


#------------------------------
# STEP 3 : DIVISIONE TRAIN/TEST 
#------------------------------

# X sono le domande (il testo), y sono le risposte (reparto e sentiment)
X = df['testo_pulito']
y_reparto = df['reparto']
y_sentiment = df['sentiment']

# Divido: 80% per studiare (train), 20% per l'esame (test)
X_train, X_test, y_rep_train, y_rep_test, y_sent_train, y_sent_test = train_test_split(
    X, y_reparto, y_sentiment, test_size=0.20, random_state=42
)

print(f"\n📚 Dati divisi: {len(X_train)} per studiare, {len(X_test)} per l'esame.")


#-------------------------------------------------------
# STEP 4 : VETTORIZZAZIONE (TRADUZIONE PAROLE -> NUMERI)
#-------------------------------------------------------

print("🧮 Traduco le parole in numeri (Bag of Words)...")

# Creo il traduttore (CountVectorizer)
vectorizer = CountVectorizer()

# IMPARA il vocabolario solo dai dati di Train
X_train_vec = vectorizer.fit_transform(X_train)

# TRASFORMA i dati di Test usando lo stesso vocabolario (non imparara parole nuove)
X_test_vec = vectorizer.transform(X_test)


#------------------------------------------
# STEP 5 : ADDESTRAMENTO MODELLI (TRAINING)
# -----------------------------------------

print("\n🤖 Inizio addestramento dei modelli...")

# --- MODELLO 1 : REPARTO ---
model_reparto = LogisticRegression()
model_reparto.fit(X_train_vec, y_rep_train) # Studia!
print("✅ Modello Reparto addestrato.")

# --- MODELLO 2 : SENTIMENT ---
model_sentiment = LogisticRegression()
model_sentiment.fit(X_train_vec, y_sent_train) # Studia!
print("✅ Modello Sentiment addestrato.")


#-------------------------------
# STEP 6 : VALUTAZIONE (PAGELLA)
# ------------------------------

print("\n--- 📝 RISULTATI ESAME ---")

# Faccio le previsioni sull'esame (Test set)
predizioni_reparto = model_reparto.predict(X_test_vec)
predizioni_sentiment = model_sentiment.predict(X_test_vec)

# Calcolo l'Accuracy (Percentuale di risposte esatte)
acc_reparto = accuracy_score(y_rep_test, predizioni_reparto)
acc_sentiment = accuracy_score(y_sent_test, predizioni_sentiment)

print(f"🎯 Precisione Reparto: {acc_reparto*100:.2f}%")
print(f"🎯 Precisione Sentiment: {acc_sentiment*100:.2f}%")

print("\nMatrice di Confusione Reparto (Dove sbaglia?):")
print(confusion_matrix(y_rep_test, predizioni_reparto))


#------------------------------------------
# STEP 7 :  SALVATAGGIO (SALVO IL CERVELLO)
# -----------------------------------------

print("\n💾 Salvataggio dei modelli...")

path_vec = "vettorizzatore.pkl"
path_mod_rep = "modello_reparto.pkl"
path_mod_sent = "modello_sentiment.pkl"

with open(path_vec, "wb") as f:
    pickle.dump(vectorizer, f)

with open(path_mod_rep, "wb") as f:
    pickle.dump(model_reparto, f)

with open(path_mod_sent, "wb") as f:
    pickle.dump(model_sentiment, f)

print("✅ TUTTO COMPLETATO! I modelli sono pronti per la Dashboard.")