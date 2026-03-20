#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# !!!!!!!!!!!  DASHBOARD ULTIMATE  !!!!!!!!!!!!!!!
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# Questo è il codice che fa girare il sito web e gestisce l'Intelligenza Artificiale.

# Importo gli strumenti (librerie) che mi servono per costruire il sito.
import streamlit as st                        # Streamlit è il "costruttore" del sito web.
import pandas as pd                           # Pandas mi serve per leggere i file CSV (tabelle).
import pickle                                 # Pickle è lo strumento che legge i file .pkl (i "cervelli" dell'AI).
import os                                     # OS mi serve per trovare i percorsi dei file nel computer.
import string                                 # String mi serve per pulire il testo (togliere la punteggiatura).
import time                                   # Time mi serve per creare finte attese (effetti scenici).
from datetime import datetime                 # Datetime serve per scrivere l'orario nel report finale.
import streamlit.components.v1 as components  # Serve per inserire codice HTML/Javascript (le faccine).


#-------------------------------
# STEP 1 : IMPOSTO LA PAGINA WEB
#-------------------------------

# Qui decido il titolo che appare nella linguetta del browser e l'icona.
st.set_page_config(
    page_title="CASELLA AI MANAGER",
    page_icon="🤖",
    layout="centered",                 # Tengo tutto al centro della pagina.
    initial_sidebar_state="collapsed"  # Nascondo la barra laterale per un look più pulito.
)


#-----------------------------
# STEP 2 : IL MIO DESIGN (CSS)
#-----------------------------

# Qui scrivo le regole di stile per rendere il sito bello (colori, forme arrotondate, posizioni).
# Uso il linguaggio CSS dentro il comando st.markdown.

st.markdown("""
<style>
    /* Decido il colore dello sfondo (blu scuro elegante) */
    .stApp {
        background-color: #0f172a;
        color: white;
    }
    
    /* Creo lo stile per il Titolo Principale con effetto sfumato (Gradiente) */
    .gradient-text {
        background: linear-gradient(to right, #4ade80, #3b82f6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3em;
        text-align: center;
        margin-bottom: 0px;
    }
    
    /* Stile per il sottotitolo (grigio chiaro) */
    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 1.2em;
        margin-bottom: 40px;
    }

    /* --- STILE DELLA BARRA DOVE SCRIVO LA RECENSIONE --- */
    /* Arrotondo molto gli angoli e metto il testo al centro */
    .stTextInput input {
        border-radius: 50px !important;
        padding: 10px 25px !important;
        border: 2px solid #3b82f6 !important;
        background-color: #1e293b !important;
        color: white !important;
        text-align: center;
    }
    /* Nascondo l'etichetta piccola sopra la barra perché non mi piace */
    .stTextInput label { display: none; }

    /* --- STILE DEL BOTTONE "ANALIZZA" --- */
    /* Uso un gradiente blu-viola e lo rendo ovale */
    div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(to right, #3b82f6, #8b5cf6);
        color: white;
        border: none;
        padding: 15px 40px;
        font-size: 16px;
        font-weight: bold;
        border-radius: 50px !important;
        width: 100%;
        transition: transform 0.2s;
        
        /* Centro perfettamente la scritta dentro il bottone */
        display: flex;
        justify_content: center;
        align-items: center;
    }
    
    /* Effetto "zoom" quando passo il mouse sopra il bottone */
    div[data-testid="stFormSubmitButton"] > button:hover {
        transform: scale(1.05);
        color: white !important;
    }
    
    /* Rendo invisibili i bordi del modulo (Form) per estetica */
    div[data-testid="stForm"] {
        border: none;
        padding: 0;
    }

    /* --- STILE DELLE CARD DEI RISULTATI --- */
    /* Creo dei riquadri semitrasparenti per mostrare Reparto e Sentiment */
    .result-card {
        background: rgba(30, 41, 59, 0.8);
        border: 1px solid #334155;
        border-radius: 20px;
        padding: 20px;
        margin-top: 20px;
        /* Uso Flexbox per centrare tutto il contenuto (testo e icone) perfettamente */
        display: flex;
        flex-direction: column;
        align-items: center;   
        justify_content: center;
        text-align: center;     
    }
</style>
""", unsafe_allow_html=True)

# --- FUNZIONE PER L'EFFETTO PIOGGIA DI EMOJI ---
# Questa funzione usa Javascript per far cadere le faccine dall'alto.
def pioggia_di_emoji(tipo):
    # Se il sentiment è positivo, faccio piovere stelle e sorrisi.
    if tipo == "Positivo":
        emojis = ["😃", "✨"]
    # Se è negativo, faccine tristi e cuori spezzati.
    else:
        emojis = ["☹️", "💔"]
    
    # Qui inserisco il codice Javascript che anima le faccine
    js_code = f"""
    <script>
        const emojis = {emojis};
        function createEmoji() {{
            // Cerco di agganciarmi alla finestra principale del browser
            let targetDoc = document;
            try {{
                if (window.parent && window.parent.document) {{
                    targetDoc = window.parent.document;
                }}
            }} catch(e) {{}}

            // Creo l'elemento emoji
            const emoji = targetDoc.createElement('div');
            emoji.innerText = emojis[Math.floor(Math.random() * emojis.length)];
            emoji.style.position = 'fixed';
            emoji.style.left = Math.random() * 100 + 'vw'; // Posizione orizzontale casuale
            emoji.style.top = '-100px'; // Partono fuori dallo schermo in alto
            emoji.style.fontSize = Math.random() * 30 + 20 + 'px'; // Grandezza casuale
            emoji.style.zIndex = '999999'; // Stanno sopra a tutto
            emoji.style.pointerEvents = 'none'; // Non si possono cliccare
            
            // Decido quanto tempo ci mettono a cadere
            let duration = Math.random() * 2 + 2;
            emoji.style.animation = 'fall ' + duration + 's linear forwards';
            
            // Definisco l'animazione di caduta
            if (!targetDoc.getElementById('emoji-style')) {{
                const style = targetDoc.createElement('style');
                style.id = 'emoji-style';
                style.innerHTML = `@keyframes fall {{ 0% {{ top: -100px; opacity: 1; }} 100% {{ top: 100vh; opacity: 0; }} }}`;
                targetDoc.head.appendChild(style);
            }}
            targetDoc.body.appendChild(emoji);
            
            // Elimino l'emoji quando ha finito di cadere per non appesantire il pc
            setTimeout(() => {{ emoji.remove(); }}, duration * 1000);
        }}
        // Ne lancio 30 in sequenza veloce
        let count = 0;
        const interval = setInterval(() => {{
            createEmoji();
            count++;
            if (count > 30) clearInterval(interval);
        }}, 100);
    </script>
    """
    # Inietto il codice Javascript nella pagina
    components.html(js_code, height=0, width=0)


#------------------------------------------
# STEP 3 : CARICO I MODELLI AI (I CERVELLI)
#------------------------------------------

# Uso i "Percorsi Relativi" invece dei "Percorsi Assoluti"
# In questo modo, quando il codice verrà caricato su GitHub e sul Cloud, 
# cercherà i file .pkl direttamente nella cartella corrente del server, senza andare in crash

path_vec = "vettorizzatore.pkl"          # Il traduttore (Testo -> Numeri)
path_mod_rep = "modello_reparto.pkl"     # Il cervello che capisce il Reparto
path_mod_sent = "modello_sentiment.pkl"  # Il cervello che capisce il Sentiment

# Uso @st.cache_resource per dire al sito di caricarli una volta sola all'inizio e basta (così è veloce).
@st.cache_resource
def carica_modelli():
    try:
        # Apro i file e li carico nella memoria
        with open(path_vec, "rb") as f: vec = pickle.load(f)
        with open(path_mod_rep, "rb") as f: mod_rep = pickle.load(f)
        with open(path_mod_sent, "rb") as f: mod_sent = pickle.load(f)
        return vec, mod_rep, mod_sent
    except FileNotFoundError:
        # Se non trovo i file, blocco tutto e mostro un errore rosso.
        st.error("❌ ERRORE: File .pkl non trovati.")
        st.stop()

# Eseguo la funzione e metto i modelli nelle variabili pronte all'uso.
vectorizer, model_reparto, model_sentiment = carica_modelli()

# Funzione per pulire il testo (toglie punteggiatura e mette tutto minuscolo)
def pulisci_testo(testo):
    if isinstance(testo, str):
        testo = testo.lower() # Trasformo in minuscolo
        testo = testo.translate(str.maketrans('', '', string.punctuation)) # Tolgo virgole e punti
        return testo
    return ""

#--------------------------------------------------------
# STEP 4 : INTERFACCIA GRAFICA (Quello che vede l'utente)
#--------------------------------------------------------

# Scrivo il Titolo e il Sottotitolo usando l'HTML personalizzato
st.markdown('<div class="gradient-text">CASELLA AI MANAGER</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smistamento automatico recensioni</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True) # Aggiungo uno spazio vuoto

# --- IL FORM (MODULO DI INSERIMENTO) ---
# Uso st.form perché è l'unico modo per far funzionare il tasto INVIO della tastiera senza ricaricare la pagina a vuoto.
with st.form(key='modulo_analisi', clear_on_submit=False):
    
    # 1. LA BARRA DOVE SCRIVO (Dentro il form)
    user_input = st.text_input("Input", placeholder="Scrivi qui la recensione e premi INVIO...")
    
    st.markdown("<br>", unsafe_allow_html=True) # Spazio
    
    # 2. IL BOTTONE (Dentro il form)
    # Uso le colonne per centrare il bottone perfettamente al centro.
    c1, c2, c3 = st.columns([1, 1, 1])
    with c2:
        # st.form_submit_button è il bottone speciale che attiva l'invio.
        submit_button = st.form_submit_button(label="ANALIZZA RECENSIONE")


#---------------------------------
# STEP 5 : LOGICA DI FUNZIONAMENTO 
#---------------------------------

# Se premo INVIO sulla tastiera O clicco il bottone col mouse, submit_button diventa "True".
if submit_button:
    # Controllo se l'utente ha scritto qualcosa
    if user_input and user_input.strip() != "":
        # Faccio apparire una rotellina di caricamento per bellezza
        with st.spinner("Wait..."):
            time.sleep(0.3)
            
            # --- FASE DI ANALISI AI ---
            # 1. Pulisco il testo grezzo
            testo_clean = pulisci_testo(user_input)
            # 2. Trasformo il testo in numeri (vettorizzazione)
            vec_input = vectorizer.transform([testo_clean])
            
            # 3. Chiedo ai modelli di fare la previsione
            pred_rep = model_reparto.predict(vec_input)[0]      # Predico il Reparto
            pred_sent = model_sentiment.predict(vec_input)[0]   # Predico il Sentiment
            # Calcolo quanto il modello è sicuro (probabilità)
            prob_rep = model_reparto.predict_proba(vec_input).max() * 100
        
        # Faccio partire l'effetto pioggia in base al sentiment
        pioggia_di_emoji(pred_sent)
        
        # --- MOSTRO I RISULTATI A SCHERMO ---
        # Creo due colonne per mettere i risultati affiancati
        col_res1, col_res2 = st.columns(2)
        
        # Scelgo l'icona giusta in base al reparto predetto
        icona = "🛏️" if pred_rep == "Housekeeping" else "🍽️" if pred_rep == "F&B" else "🛎️"

        # Scelgo il colore (verde o rosso) e la faccina in base al sentiment
        colore = "#22c55e" if pred_sent == "Positivo" else "#ef4444"
        faccina = "😃" if pred_sent == "Positivo" else "☹️"
        
        # Disegno la Card del Reparto (Sinistra)
        with col_res1:
            st.markdown(f"""
            <div class="result-card">
                <h3 style="color:#94a3b8; margin:0; font-size:14px; width:100%;">REPARTO</h3>
                <div style="font-size: 50px; margin: 5px 0;">{icona}</div>
                <h2 style="color:white; margin:0; width:100%;">{pred_rep}</h2>
                <p style="color:#64748b; font-size:0.8em; margin-top:5px; width:100%;">Sicurezza: {prob_rep:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
            
        # Disegno la Card del Sentiment (Destra)
        with col_res2:
            st.markdown(f"""
            <div class="result-card" style="border: 2px solid {colore};">
                <h3 style="color:#94a3b8; margin:0; font-size:14px; width:100%;">SENTIMENT</h3>
                <div style="font-size: 50px; margin: 5px 0;">{faccina}</div>
                <h2 style="color:{colore}; margin:0; width:100%;">{pred_sent}</h2>
                <p style="color:#64748b; font-size:0.8em; margin-top:5px; width:100%;">Analisi del tono</p>
            </div>
            """, unsafe_allow_html=True)
            
    else:
        # Se l'utente non ha scritto nulla, mostro un avviso giallo.
        st.warning("⚠️ Scrivi qualcosa prima!")


#------------------------------------------------
# STEP 6 : SEZIONE CARICAMENTO MASSIVO (FILE CSV)
#------------------------------------------------

st.markdown("<br><br><br>", unsafe_allow_html=True) # Spazio vuoto in basso
# Creo un menu a tendina che si può aprire/chiudere
with st.expander("📂 AREA UPLOAD MASSIVO (CSV)"):
    # Creo il box per trascinare il file
    uploaded_file = st.file_uploader("Carica CSV", type=["csv"])
    
    # Se carico un file, eseguo l'analisi su tutte le righe
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        if 'testo' in df.columns:
            # Analizzo tutto il file in un colpo solo
            df['testo_pulito'] = df['testo'].apply(pulisci_testo)
            X_batch = vectorizer.transform(df['testo_pulito'])
            
            df['Reparto'] = model_reparto.predict(X_batch)
            df['Sentiment'] = model_sentiment.predict(X_batch)
            df['Data_Analisi'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            
            # Mostro l'anteprima della tabella
            st.dataframe(df.head())
            
            # Creo il bottone per scaricare il file con i risultati
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("📥 Scarica CSV", csv, "report_ai.csv", "text/csv")