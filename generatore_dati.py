
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!#
# !!!!!!!!!!!!!!! GENERATORE DATI SINTETICI !!!!!!!!!!!!!!! #
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!#



#--------------------------------
# STEP 1 : IMPORTO LE LIBRERIE
#--------------------------------

import pandas as pd   # Pandas serve a creare tabelle come quella di excel nella memoria del pc
import random         # Random serve a fare scelte casuali 

# Definiamo quante recensioni vogliamo creare 
NUMERO_RECENSIONI = 500


# INTRO ED OUTRO DELLE FRASI PER FARE SEMBRARE CHE SIANO SCRITTE DA UMANI
intro_pos = ["Devo dire che", "Sinceramente", "Per fortuna", "In generale", "Siamo rimasti colpiti perché", "Wow,", 
"Che dire,", "Senza dubbio", "Tutto sommato", "Una piacevole scoperta,", "Devo ammettere che", "Finalmente",
"Appena arrivati abbiamo notato che", "Volevo complimentarmi per", "Soggiorno indimenticabile,", "Esperienza fantastica,",
"Tornati da poco e già nostalgici,", "Consiglio vivamente perché", "Non vedo l'ora di raccontare che", "Tutto perfetto,"
]

intro_neg = ["Purtroppo", "Mi dispiace dirlo ma", "Onestamente", "Siamo rimasti delusi perché", "Ahimè", "Che peccato,", 
"Devo segnalare che", "Non mi aspettavo che", "Sfortunatamente", "Francamente", "A malincuore devo dire che",
"Sono rimasto scioccato da", "Non ci siamo proprio,", "Esperienza da dimenticare,", "Sconsiglio vivamente perché",
"Mai più in questo posto,", "Disorganizzazione totale,", "Un vero incubo,", "State alla larga,"
]


outro_pos = ["torneremo sicuramente!", "davvero consigliato.", "una bella sorpresa.", "bravi, continuate così!", "ci siamo sentiti a casa.",
"consiglierò questo hotel a tutti.", "alla prossima!", "soldi ben spesi.", "esperienza indimenticabile.", "vacanza da sogno.",
"una garanzia.", "voto 10.", "impeccabile sotto ogni aspetto.", "grazie di cuore a tutti.", "la migliore scelta possibile.",
"top assoluto.", "non vediamo l'ora di ritornare.", "complimenti allo staff."
]

outro_neg = ["non torneremo più.", "speravo meglio.", "davvero un peccato.", "da evitare.", "sono rimasto scontento.",
"non vale il prezzo pagato.", "sconsigliatissimo.", "pessimo rapporto qualità prezzo.", "mai più.", "una vera delusione.",
"una truffa.", "rovinata la vacanza.", "ho chiesto il rimborso.", "pessima gestione.", "non vale nemmeno una stella.",
"vergognoso.", "soldi buttati.", "statene alla larga.", "imbarazzante."
]


#----------------------------------
# STEP 2 : DEFINISCO IL VOCABOLARIO 
#----------------------------------
# Inserisco tutte le parole che il pc userà per comporre le frasi delle recensioni


# ----REPARTO HOUSEKEEPING----

# SOGGETTI HOUSEKEEPING 
soggetti_hk = [
    "Il bagno", "I bagni",
    "La camera", "Le camere",
    "Il lenzuolo", "Le lenzuola",
    "L'asciugamano", "Gli asciugamani",
    "Il pavimento", "I pavimenti",
    "La doccia", "Le docce",
    "Il water", "I water",
    "La moquette", "Le moquette",
    "Il cuscino", "I cuscini",
    "Lo specchio", "Gli specchi",
    "La pulizia generale",
    "L'ordine della stanza",
    "Il cestino", "I cestini",
    "La tenda", "Le tende",
    "Il balcone", "I balconi",
    "Sotto il letto", "Sotto i letti",
    "Il vetro della finestra", "I vetri delle finestre",
    "Il letto", "I letti",
    "La presa", "Le prese",
    "Il materasso", "I materassi",
    "L'aria condizionata",
    "Il telecomando", "I telecomandi",
    "L'armadio", "Gli armadi",
    "La scrivania", "Le scrivanie",
    "Il lavandino", "I lavandini",
    "La cassaforte", "Le cassaforti",
    "Il frigobar", "I frigobar",
    "Il capello", "I capelli",
    "La parete", "Le pareti",
    "L'insonorizzazione",
    "Il piumone", "I piumoni",
    "L'interruttore", "Gli interruttori",
    "Il set di cortesia", "I set di cortesia",
    "La pressione dell'acqua",
    "Il bidet", "I bidet",
    "La carta igienica",
    "L'angolo del soffitto", "Gli angoli del soffitto",
    "La poltrona", "Le poltrone",
    "Il tappeto", "I tappeti",
    "La federa", "Le federe",
    "Il copriletto", "I copriletti",
    "La maniglia della porta", "Le maniglie delle porte",
    "L'odore nella stanza", "Gli odori nella stanza",
    "Il cassetto", "I cassetti",
    "La finestra del bagno", "Le finestre del bagno",
    "Il kit bagno", "I kit bagno",
    "L'asciugacapelli", "Gli asciugacapelli"
]

# AGGETTIVI POSITIVI
agg_hk_pos = [
    "era pulitissimo", "era pulitissima", "erano pulitissimi", "erano pulitissime",
    "profumava di fresco", "profumavano di fresco",
    "era immacolato", "era immacolata", "erano immacolati", "erano immacolate",
    "brillava", "brillavano",
    "era perfetto", "era perfetta", "erano perfetti", "erano perfette",
    "molto ordinato", "molto ordinata", "molto ordinati", "molto ordinate",
    "igienizzato a dovere", "igienizzata a dovere", "igienizzati a dovere", "igienizzate a dovere",
    "splendente", "splendenti",
    "morbido e pulito", "morbida e pulita", "morbidi e puliti", "morbide e pulite",
    "impeccabile", "impeccabili",
    "sembrava nuovo", "sembrava nuova", "sembravano nuovi", "sembravano nuove",
    "curato nei dettagli", "curata nei dettagli", "curati nei dettagli", "curate nei dettagli",
    "comodissimo", "comodissima", "comodissimi", "comodissime",
    "spazioso e luminoso", "spaziosa e luminosa", "spaziosi e luminosi", "spaziose e luminose",
    "funzionava benissimo", "funzionavano benissimo",
    "moderno e funzionale", "moderna e funzionale", "moderni e funzionali", "moderne e funzionali",
    "accogliente", "accoglienti",
    "ben fornito", "ben fornita", "ben forniti", "ben fornite",
    "silenzioso", "silenziosa", "silenziosi", "silenziose",
    "sanificato perfettamente", "sanificata perfettamente", "sanificati perfettamente", "sanificate perfettamente",
    "lucido", "lucida", "lucidi", "lucide",
    "privo di polvere", "priva di polvere", "privi di polvere", "prive di polvere",
    "rigenerante", "rigeneranti",
    "ampio e confortevole", "ampia e confortevole", "ampi e confortevoli", "ampie e confortevoli",
    "sterilizzato", "sterilizzata", "sterilizzati", "sterilizzate",
    "organizzato bene", "organizzata bene", "organizzati bene", "organizzate bene",
    "fresco e arieggiato", "fresca e arieggiata", "freschi e arieggiati", "fresche e arieggiate",
    "di design",
    "nuovissimo", "nuovissima", "nuovissimi", "nuovissime"
]

# AGGETTIVI NEGATIVI
agg_hk_neg = [
    "era sporco", "era sporca", "erano sporchi", "erano sporche",
    "puzzava di fumo", "puzzavano di fumo",
    "era macchiato", "era macchiata", "erano macchiati", "erano macchiate",
    "pieno di polvere", "piena di polvere", "pieni di polvere", "piene di polvere",
    "pieno di capelli", "piena di capelli", "pieni di capelli", "piene di capelli",
    "non era stato rifatto", "non era stata rifatta", "non erano stati rifatti", "non erano state rifatte",
    "era unto", "era unta", "erano unti", "erano unte",
    "puzzava di muffa", "puzzavano di muffa",
    "era incrostato", "era incrostata", "erano incrostati", "erano incrostate",
    "pieno di insetti", "piena di insetti", "pieni di insetti", "piene di insetti",
    "trascurato", "trascurata", "trascurati", "trascurate",
    "appiccicoso", "appiccicosa", "appiccicosi", "appiccicose",
    "pieno di calcare", "piena di calcare", "pieni di calcare", "piene di calcare",
    "grigio e vecchio", "grigia e vecchia", "grigi e vecchi", "grigie e vecchie",
    "non funzionava", "non funzionavano",
    "faceva un rumore tremendo", "facevano un rumore tremendo",
    "era rotto", "era rotta", "erano rotti", "erano rotte",
    "pieno di ditate", "piena di ditate", "pieni di ditate", "piene di ditate",
    "scomodissimo", "scomodissima", "scomodissimi", "scomodissime",
    "troppo piccolo", "troppo piccola", "troppo piccoli", "troppo piccole",
    "consumato", "consumata", "consumati", "consumate",
    "pieno di ragnatele", "piena di ragnatele", "pieni di ragnatele", "piene di ragnatele",
    "perdeva acqua", "perdevano acqua",
    "maleodorante", "maleodoranti",
    "arrugginito", "arrugginita", "arrugginiti", "arrugginite",
    "pieno di peli", "piena di peli", "pieni di peli", "piene di peli",
    "umido", "umida", "umidi", "umide",
    "macchiato di sangue", "macchiata di sangue", "macchiati di sangue", "macchiate di sangue",
    "chiuso e viziato", "chiusa e viziata", "chiusi e viziati", "chiuse e viziate",
    "polveroso", "polverosa", "polverosi", "polverose",
    "scrostato", "scrostata", "scrostati", "scrostate",
    "pieno di formiche", "piena di formiche", "pieni di formiche", "piene di formiche",
    "intasato", "intasata", "intasati", "intasate"
]



# ----REPARTO FOOD&BEVERAGE----

# SOGGETTI F&B
soggetti_fb = [ 
   "La colazione", "Le colazioni",
    "Il caffè", "I caffè",
    "La cena", "Le cene",
    "Il buffet", "I buffet",
    "L'uovo", "Le uova",
    "Il cappuccino", "I cappuccini",
    "Il cornetto", "I cornetti",
    "Il ristorante", "I ristoranti",
    "Il servizio al tavolo", "I servizi al tavolo",
    "La pizza", "Le pizze",
    "Il pesce", "I pesci",
    "La carne", "Le carni",
    "Il vino", "I vini",
    "Il succo di frutta", "I succhi di frutta",
    "Il dolce", "I dolci",
    "Il pane", "I pani",
    "La qualità degli ingredienti", "Le qualità degli ingredienti",
    "Il cibo", "I cibi",
    "Il drink", "I drink",
    "La frutta fresca", "Le frutte fresche",
    "Lo yogurt", "Gli yogurt",
    "Il cocktail", "I cocktail",
    "L'aperitivo", "Gli aperitivi",
    "Il menu", "I menu",
    "Il servizio in camera", "I servizi in camera",
    "La posata", "Le posate",
    "Il bicchiere", "I bicchieri",
    "La verdura", "Le verdure",
    "La carta dei vini", "Le carte dei vini",
    "Il pranzo", "I pranzi",
    "L'offerta gluten-free", "Le offerte gluten-free",
    "Il risotto", "I risotti",
    "La pasta", "Le paste",
    "Il bacon", "I bacon",
    "L'uovo strapazzato", "Le uova strapazzate",
    "La torta fatta in casa", "Le torte fatte in casa",
    "Il latte di soia", "I latti di soia",
    "L'opzione vegana", "Le opzioni vegane",
    "La temperatura dei piatti", "Le temperature dei piatti",
    "La presentazione del piatto", "Le presentazioni dei piatti",
    "Il cestino del pane", "I cestini del pane",
    "L'acqua", "Le acque",
    "Il dessert", "I dessert"
]

# AGGETTIVI POSITIVI
agg_fb_pos = [
    "era delizioso", "era deliziosa", "erano deliziosi", "erano deliziose",
    "davvero ottimo", "davvero ottima", "davvero ottimi", "davvero ottime",
    "squisito", "squisita", "squisiti", "squisite",
    "molto vario e abbondante", "molto varia e abbondante", "molto vari e abbondanti", "molto varie e abbondanti",
    "cucinato alla perfezione", "cucinata alla perfezione", "cucinati alla perfezione", "cucinate alla perfezione",
    "fresco e gustoso", "fresca e gustosa", "freschi e gustosi", "fresche e gustose",
    "di alta qualità",
    "eccellente", "eccellenti",
    "il migliore mai mangiato", "la migliore mai mangiata", "i migliori mai mangiati", "le migliori mai mangiate",
    "servito caldo", "servita calda", "serviti caldi", "servite calde",
    "gourmet",
    "fatto in casa", "fatta in casa", "fatti in casa", "fatte in casa",
    "saporito", "saporita", "saporiti", "saporite",
    "freschissimo", "freschissima", "freschissimi", "freschissime",
    "ben impiattato", "ben impiattata", "ben impiattati", "ben impiattate",
    "ricco di scelta", "ricca di scelta", "ricchi di scelta", "ricche di scelta",
    "preparato al momento", "preparata al momento", "preparati al momento", "preparate al momento",
    "economico ma buono", "economica ma buona", "economici ma buoni", "economiche ma buone",
    "veloce e attento", "veloce e attenta", "veloci e attenti", "veloci e attente",
    "degno di uno chef", "degna di uno chef", "degni di uno chef", "degne di uno chef",
    "croccante al punto giusto", "croccanti al punto giusto",
    "da leccarsi i baffi",
    "stellato", "stellata", "stellati", "stellate",
    "raffinato", "raffinata", "raffinati", "raffinate",
    "materia prima eccellente", "materie prime eccellenti",
    "porzione abbondante", "porzioni abbondanti",
    "gusto equilibrato", "gusti equilibrati",
    "cotto a puntino", "cotta a puntino", "cotti a puntino", "cotte a puntino",
    "sorprendente", "sorprendenti"
]

# AGGETTIVI NEGATIVI
agg_fb_neg = [ 
  "era freddo", "era fredda", "erano freddi", "erano fredde",
    "immangiabile", "immangiabili",
    "sapeva di vecchio", "sapevano di vecchio",
    "crudo", "cruda", "crudi", "crude",
    "bruciato", "bruciata", "bruciati", "bruciate",
    "scadente", "scadenti",
    "troppo costoso per la qualità", "troppo costosa per la qualità", "troppo costosi per la qualità", "troppo costose per la qualità",
    "povero e scarso", "povera e scarsa", "poveri e scarsi", "povere e scarse",
    "arrivato dopo un'ora", "arrivata dopo un'ora", "arrivati dopo un'ora", "arrivate dopo un'ora",
    "stantio", "stantia", "stantii", "stantie",
    "senza sapore",
    "congelato", "congelata", "congelati", "congelate",
    "salatissimo", "salatissima", "salatissimi", "salatissime",
    "duro come una pietra", "dura come una pietra", "duri come una pietra", "dure come una pietra",
    "unto e pesante", "unta e pesante", "unti e pesanti", "unte e pesanti",
    "pieno di olio", "piena di olio", "pieni di olio", "piene di olio",
    "scotto", "scotta", "scotti", "scotte",
    "poca scelta",
    "finito subito", "finita subito", "finiti subito", "finite subito",
    "servito male", "servita male", "serviti male", "servite male",
    "sporco", "sporca", "sporchi", "sporche",
    "troppo piccante", "troppo piccanti",
    "acido", "acida", "acidi", "acide",
    "insapore", "insapori",
    "riscaldato al microonde", "riscaldata al microonde", "riscaldati al microonde", "riscaldate al microonde",
    "gommoso", "gommosa", "gommosi", "gommose",
    "porzione ridicola", "porzioni ridicole",
    "sciatto", "sciatta", "sciatti", "sciatte",
    "industriale", "industriali",
    "di bassa lega",
    "troppo dolce", "troppo dolci",
    "imbevibile", "imbevibili"
]


# ----REPARTO RECEPTION----

# SOGGETTI RECEPTION
soggetti_reception = [ 
  "Il receptionist", "I receptionist",
    "La receptionist", "Le receptionist",
    "Il personale",
    "Lo staff",
    "L'addetto alla reception", "Gli addetti alla reception",
    "L'addetta alla reception", "Le addette alla reception",
    "Il portiere", "I portieri",
    "Il direttore", "I direttori",
    "La direttrice", "Le direttrici",
    "Il responsabile", "I responsabili",
    "La responsabile", "Le responsabili",
    "Il concierge", "I concierge",
    "Il facchino", "I facchini",
    "Il check-in", "I check-in",
    "Il check-out", "I check-out",
    "L'early check-in", "Gli early check-in",
    "Il late check-out", "I late check-out",
    "L'accoglienza",
    "La prenotazione", "Le prenotazioni",
    "La registrazione", "Le registrazioni",
    "Il conto", "I conti",
    "Il pagamento", "I pagamenti",
    "La fattura", "Le fatture",
    "La ricevuta", "Le ricevute",
    "La tassa di soggiorno", "Le tasse di soggiorno",
    "Il prezzo", "I prezzi",
    "La tariffa", "Le tariffe",
    "L'upgrade della camera", "Gli upgrade della camera",
    "Il Wi-Fi", "I Wi-Fi",
    "La connessione internet", "Le connessioni internet",
    "Il parcheggio", "I parcheggi",
    "Il deposito bagagli", "I depositi bagagli",
    "La navetta", "Le navette",
    "Il transfer", "I transfer",
    "Il noleggio auto", "I noleggi auto",
    "Il noleggio bici", "I noleggi bici",
    "Il servizio sveglia", "I servizi sveglia",
    "La mappa della città", "Le mappe della città",
    "L'informazione ricevuta", "Le informazioni ricevute",
    "Il servizio clienti", "I servizi clienti",
    "L'assistenza",
    "Il bancone", "I banconi",
    "Il desk", "I desk",
    "La hall", "Le hall",
    "La lobby", "Le lobby",
    "L'ingresso", "Gli ingressi",
    "Il salottino", "I salottini",
    "L'ascensore", "Gli ascensori",
    "La fila", "Le file",
    "L'attesa", "Le attese",
    "La chiave della stanza", "Le chiavi della stanza",
    "La chiave magnetica", "Le chiavi magnetiche",
    "La tessera", "Le tessere",
    "Il badge", "I badge",
    "Il modulo", "I moduli",
    "Il centralino", "I centralini",
    "Il telefono", "I telefoni",
    "Il servizio", "I servizi",
    "La comunicazione", "Le comunicazioni",
    "La gestione dei reclami"
]

# AGGETTIVI POSITIVI 
agg_reception_pos = [
    "è stato velocissimo", "è stata velocissima", "sono stati velocissimi", "sono state velocissime",
    "gentilissimo e sorridente", "gentilissima e sorridente", "gentilissimi e sorridenti", "gentilissime e sorridenti",
    "molto professionale", "molto professionali",
    "davvero disponibile", "davvero disponibili",
    "caloroso", "calorosa", "calorosi", "calorose",
    "efficiente", "efficienti",
    "impeccabile", "impeccabili",
    "ci ha aiutato subito", "ci hanno aiutato subito",
    "molto chiaro", "molto chiara", "molto chiari", "molto chiare",
    "simpatico e cordiale", "simpatica e cordiale", "simpatici e cordiali", "simpatiche e cordiali",
    "preparato", "preparata", "preparati", "preparate",
    "attento alle esigenze", "attenta alle esigenze", "attenti alle esigenze", "attente alle esigenze",
    "facile da trovare", "facili da trovare",
    "comodo e sicuro", "comoda e sicura", "comodi e sicuri", "comode e sicure",
    "stabile e veloce", "stabili e veloci",
    "gratuito", "gratuita", "gratuiti", "gratuite",
    "risolutivo", "risolutiva", "risolutivi", "risolutive",
    "parlava bene la nostra lingua", "parlavano bene la nostra lingua",
    "flessibile", "flessibili",
    "organizzato bene", "organizzata bene", "organizzati bene", "organizzate bene",
    "empatico", "empatica", "empatici", "empatiche",
    "multilingue", "multilingui",
    "proattivo", "proattiva", "proattivi", "proattive",
    "discreto", "discreta", "discreti", "discrete",
    "accogliente", "accoglienti",
    "paziente", "pazienti",
    "esaustivo", "esaustiva", "esaustivi", "esaustive",
    "premuroso", "premurosa", "premurosi", "premurose",
    "sempre presente", "sempre presenti"
]

# AGGETTIVI NEGATIVI 
agg_reception_neg = [
   "è stato un incubo", "è stata un incubo", "sono stati un incubo", "sono state un incubo",
    "maleducato e arrogante", "maleducata e arrogante", "maleducati e arroganti", "maleducate e arroganti",
    "interminabile", "interminabili",
    "non sapeva nulla", "non sapevano nulla",
    "scortese", "scortesi",
    "incompetente", "incompetenti",
    "ha sbagliato tutto", "hanno sbagliato tutto",
    "assente", "assenti",
    "non ci ha degnato di uno sguardo", "non ci hanno degnato di uno sguardo",
    "freddo e sgarbato", "fredda e sgarbata", "freddi e sgarbati", "fredde e sgarbate",
    "lento e disorganizzato", "lenta e disorganizzata", "lenti e disorganizzati", "lente e disorganizzate",
    "impreparato", "impreparata", "impreparati", "impreparate",
    "troppo caro", "troppo cara", "troppo cari", "troppo care",
    "non funzionava mai", "non funzionavano mai",
    "lento e instabile", "lenta e instabile", "lenti e instabili", "lente e instabili",
    "pieno", "piena", "pieni", "piene",
    "sbagliato", "sbagliata", "sbagliati", "sbagliate",
    "confuso", "confusa", "confusi", "confuse",
    "sbrigativo", "sbrigativa", "sbrigativi", "sbrigative",
    "non pervenuto", "non pervenuta", "non pervenuti", "non pervenute",
    "inutile", "inutili",
    "svogliato", "svogliata", "svogliati", "svogliate",
    "non parlava inglese", "non parlavano inglese",
    "scocciato", "scocciata", "scocciati", "scocciate",
    "dava informazioni false", "davano informazioni false",
    "inesistente", "inesistenti",
    "nervoso", "nervosa", "nervosi", "nervose",
    "caotico", "caotica", "caotici", "caotiche",
    "poco trasparente", "poco trasparenti"
]


# ----- TITOLI (Per rendere le recensioni ancora più realistiche) -----

titoli_pos = ["Fantastico!", "Ottima esperienza", "Consigliato", "Tutto bene", "Sorpresa piacevole", "Bravi!", "Vacanza top", "Eccellente",
"Meraviglioso", "Eccezionale", "Un sogno", "Perfetto", "Da ritornare", "Soggiorno indimenticabile", "Voto 10", 
"Super", "Grazie di tutto", "Relax totale", "Il top", "Una garanzia", "Piacevolissima sorpresa", "Hotel stupendo",
"Come a casa", "Qualità eccellente", "Servizio impeccabile", "Complimenti", "Torneremo presto", "Benissimo", 
"Vacanza perfetta", "Oltre le aspettative", "Consigliatissimo", "Splendido weekend", "Tutto ok"
]

titoli_neg = ["Terribile", "Mai più", "Sconsigliato", "Pessima esperienza", "Delusione", "Disastro", "Da evitare", "Orribile",
"Vergogna", "Una truffa", "Incubo", "Sporco e rumoroso", "Pessimo", "Non andateci", "Soldi buttati", 
"Inaccettabile", "Che peccato", "Rovinata la vacanza", "Statene alla larga", "Gestione imbarazzante", "Mai più qui",
"Deludente", "Sotto le aspettative", "Scortesia unica", "Camera orribile", "Cibo pessimo", "Tutto sbagliato",
"Non vale una stella", "Esperienza negativa", "Disorganizzazione totale", "Freddo e sporco", "Sconsigliatissimo", "Pessimo rapporto qualità prezzo"
]

#-----------------------
# STEP 3 : IL GENERATORE
#-----------------------

# creo una lista vuota dove andrò a mettre le recensioni man mano che le creo
dataset = []

print("Inizio generazione delle recensioni...⏳")

# il ciclo for si ripeterà per 500 volte 
for i in range (1, NUMERO_RECENSIONI + 1):
    
    # Sceglie a caso uno dei reparti 
    reparto = random.choice(["Housekeeping", "F&B", "Reception"])
    
    # Sceglie a caso il sentiment
    sentiment = random.choice(["Positivo", "Negativo"])

    # random.random() > 0.3 significa che nel 70% dei casi metterà l'intro
    usa_intro = random.random() > 0.3 

    # Seleziono Intro, Outro e Titolo in base al sentiment
    if sentiment == "Positivo":
        intro = random.choice(intro_pos) if usa_intro else ""
        outro = random.choice(outro_pos)
        titolo = random.choice(titoli_pos)
    else:
        intro = random.choice(intro_neg) if usa_intro else ""
        outro = random.choice(outro_neg)
        titolo = random.choice(titoli_neg)

    #  Scelta del "Cuore" della frase (Soggetto + Aggettivo)
    if reparto == "Housekeeping":
        soggetto = random.choice(soggetti_hk)
        if sentiment == "Positivo":
            aggettivo = random.choice(agg_hk_pos)
        else:
            aggettivo = random.choice(agg_hk_neg)
            
    elif reparto == "F&B":
        soggetto = random.choice(soggetti_fb)
        if sentiment == "Positivo":
            aggettivo = random.choice(agg_fb_pos)
        else:
            aggettivo = random.choice(agg_fb_neg)
            
    elif reparto == "Reception":
        soggetto = random.choice(soggetti_reception)
        if sentiment == "Positivo":
            aggettivo = random.choice(agg_reception_pos)
        else:
            aggettivo = random.choice(agg_reception_neg)


    #---------------------------
    # STEP 4: ASSEMBLAGGIO UMANO
    #---------------------------
    # INTRO + SOGGETTO + AGGETTIVO + VIRGOLA + OUTRO
    
    # .strip() serve a togliere gli spazi vuoti se l'intro non c'è.
    testo_grezzo = f"{intro} {soggetto} {aggettivo}, {outro}".strip()
    
    # .capitalize() serve a mettere la maiuscola alla prima lettera automaticamente.
    testo_finale = testo_grezzo.capitalize()
    
    # Aggiungiamo alla lista finale
    dataset.append({
        "id": i,
        "titolo": titolo,
        "testo": testo_finale,
        "reparto": reparto,
        "sentiment": sentiment
    })


#-----------------------------------------------------------------
# STEP 5 : ESPORTAZIONE (CON SALVATAGGIO NELLA CARTELLA DESIDERATA)
#-----------------------------------------------------------------

import os # Serve per gestire i percorsi del computer

df = pd.DataFrame(dataset)
nome_file = "recensioni_hotel_sintetiche.csv"


# Provo a salvare
try:
    # Salva il file nella cartella corrente, qualunque essa sia!
    df.to_csv(nome_file, index=False)
    print(f"✅ Fatto! Ho generato {NUMERO_RECENSIONI} recensioni realistiche.")
    print(f"📂 File salvato correttamente come: {nome_file}")
except Exception as e:
    print(f"❌ ERRORE durante il salvataggio: {e}")

print("\n--- ESEMPI DI FRASI GENERATE ---")
for index, row in df.head(5).iterrows():
    print(f"- {row['testo']}")



    