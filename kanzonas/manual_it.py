"""KanzonasPDF's user manual in Italian (Help > User manual when the interface is in
Italian): the translation of manual.MANUAL, with the same chapters (the same <h2 id>s),
tables, lists and links, and the menu commands named as the Italian interface names them
(manual.missing_from_manual checks it). A change to the English manual is made here too.
"""

MANUAL = """
<h1>Manuale utente di KanzonasPDF</h1>
<p>Un lettore ed editor PDF gratuito. Scegli un capitolo qui sotto, o nel sommario a sinistra (gli argomenti di ogni capitolo sono sotto di esso). Oppure cerca: scrivi nella casella in alto; i punti trovati sono elencati a sinistra, Invio (o F3) va al successivo e Shift+Invio (Shift+F3) al precedente. Le parole tra virgolette vengono cercate solo come parole intere: «arco» trova Arco ma non arcobaleno né marco. Le frecce in alto, o Alt+Sinistra e Alt+Destra, tornano indietro e avanti tra i punti che hai aperto. Con uno strumento scelto, F1 apre il suo argomento. A&minus; e A+ (Ctrl+Meno, Ctrl+Più) cambiano la dimensione del testo. L'ultimo capitolo, <b>Tutti i comandi</b>, elenca ogni comando con la sua scorciatoia e ciò che fa.</p>

<h2 id="start">Primi passi</h2>
<p class="intro">Apri, crea e salva i PDF, e orientati nella finestra: la barra multifunzione in
alto, i pannelli ai lati e la barra in basso.</p>
<h3 id="start-0">Aprire un PDF</h3>
<p class="shortcut">Ctrl+O</p>
<p class="where">File &gt; Apri...; File &gt; Apri recenti</p>
<ol>
<li>Scegli <b>File &gt; Apri...</b>, oppure trascina un file sulla finestra.</li>
<li>Scegli il PDF.</li>
</ol>
<p>Ogni file si apre in una propria scheda, alla pagina e con lo zoom in cui l'avevi lasciato. La
scheda in primo piano ha una linea blu in alto; i nomi delle altre sono un po' più tenui.</p>
<p>Tutte le schede hanno la stessa larghezza: un nome lungo è accorciato nel mezzo (la fine
resta), e puntando una scheda vedi il nome intero e la cartella.</p>
<p>Una scheda mostra il nome del file senza l'estensione .pdf, così ne sta di più; la barra del
titolo mostra il nome intero.</p>
<p>Se sono aperte più schede di quante ne stiano a quella larghezza, si restringono tutte insieme
per stare nella finestra. Solo quando non possono restringersi di più compaiono accanto a loro due
piccole frecce, per scorrere le schede.</p>
<p><b>Ctrl+Tab</b> passa alla scheda
successiva e <b>Ctrl+Shift+Tab</b> alla precedente, dall'ultima di nuovo alla prima, come nei
browser web. La freccia all'estremità destra delle schede elenca tutti i documenti aperti:
scegline uno per mostrarlo, per quanti ce ne siano.</p>
<p>Se KanzonasPDF è già aperto, un PDF aperto da Esplora file, da un'e-mail o da un browser si
apre in una nuova scheda al suo interno e la finestra passa in primo piano (ripristinata se era
ridotta a icona). Se apri un file già aperto passi alla sua scheda; se il file è cambiato sul
disco da quando è stato aperto, la scheda lo mostra com'è adesso (chiedendo prima se la scheda ha
modifiche non salvate).</p>
<h3 id="start-1">Creare un nuovo PDF</h3>
<p class="shortcut">Ctrl+N</p>
<p class="where">File &gt; Nuovo PDF...; scheda Pagine</p>
<ol>
<li>Scegli <b>File &gt; Nuovo PDF...</b>.</li>
<li>Scegli il formato della pagina (Lettera, Legale, Tabloid, da ANSI C a E, da ARCH A a E, da
A4 ad A0) e l'orientamento verticale o orizzontale, oppure digita <b>Larghezza</b> e
<b>Altezza</b> (in pollici, millimetri o punti: il formato diventa <b>Personalizzato</b>).</li>
</ol>
<p>Si apre una scheda chiamata Senza titolo 1 con una pagina vuota. Aggiungi pagine con
<b>Pagine &gt; Inserisci pagina vuota dopo la corrente</b> o <b>Pagine &gt; Inserisci pagine da
file...</b> (PDF e immagini), e disegna, scrivi o firma come su qualsiasi PDF. Non viene salvato
da nessuna parte finché non lo salvi: Salva chiede dove, come Salva con nome, e se lo chiudi dopo
averlo modificato ti chiede se salvarlo.</p>
<p class="tip">Spunta <b>Non chiedere più</b> per usare sempre il formato che hai scelto. Per
cambiarlo, o per tornare a ricevere la domanda, vai in Preferenze &gt; Pagine e visualizzazione
&gt; Formato pagina del nuovo PDF.</p>
<p>Senza documenti aperti, Inserisci pagina vuota crea un nuovo PDF allo stesso modo, e
Inserisci pagine da file crea un nuovo PDF non salvato a partire dai file che scegli. Quando tra i
file ci sono immagini, Inserisci pagine da file offre <b>Rendi le immagini ricercabili
(riconoscimento del testo, OCR)</b>, come Crea PDF da immagini (la stessa scelta, ricordata):
sulle pagine create dalle immagini il testo viene riconosciuto una volta inserite.</p>
<h3 id="start-2">Salva</h3>
<p class="shortcut">Ctrl+S</p>
<p class="where">File &gt; Salva; File &gt; Salva con nome...</p>
<p><b>Salva con nome...</b> (Ctrl+Shift+S) salva con un altro nome o in un'altra cartella. Salva è in grigio quando non c'è niente da salvare (nessuna modifica dall'ultimo salvataggio).
Per una copia d'archivio, vedi <b>Salva come PDF/A</b> in <a href="#document">Strumenti per i
documenti</a>.</p>
<p>Un file aperto in una scheda non viene mai sovrascritto: Salva con nome, Salva come PDF/A,
Estrai pagine, Combina file, le copie salvate da Comprimi, Marca temporale e firma digitale, e un
allegato salvato avvisano che il file è aperto e non scrivono nulla. Chiudi prima la sua scheda o
salva con un altro nome. (Salva con nome con il nome del documento stesso lo salva e basta.)</p>
<h3 id="start-undo">Annulla e ripeti</h3>
<p class="shortcut">Ctrl+Z</p>
<p class="where">Modifica &gt; Annulla; Modifica &gt; Ripeti; le frecce a sinistra delle schede
della barra multifunzione</p>
<p><b>Ripeti</b> è Ctrl+Y o Ctrl+Shift+Z. Ciò che era selezionato resta selezionato dopo Annulla o Ripeti (a meno che il passo non lo
tolga). Vengono conservati fino a 100 passaggi. Ogni passaggio conserva solo ciò che la modifica
ha cambiato, quindi annullare e ripetere è rapido e tutti i 100 passaggi entrano anche in PDF
molto grandi. La cronologia resta comunque entro un limite di memoria (256 MB per documento, 512 MB
per tutti i documenti aperti insieme; i passaggi più vecchi vengono eliminati per primi).</p>
<p>Annullando o ripristinando fino a dove hai salvato il documento l'ultima volta (o l'hai
aperto), l'* sulla sua scheda sparisce: non c'è niente da salvare. Un passaggio in più in un
senso o nell'altro lo rimette.</p>
<p class="tip">Se Annulla diventa grigio prima di tornare al punto di partenza, i passaggi
precedenti sono oltre i 100 conservati (o il limite di memoria) e non si possono annullare. Il
file com'era all'apertura resta sul disco finché non lo salvi sopra.</p>
<h3 id="start-5">Chiudere KanzonasPDF</h3>
<p class="shortcut">Alt+F4</p>
<p class="where">File &gt; Esci</p>
<p>Con un solo documento aperto, ti viene chiesto di salvarlo se ha modifiche non salvate. Con
più documenti aperti ricevi una sola domanda: elenca quelli con modifiche non salvate e propone
<b>Salva tutto</b>, <b>Non salvare</b> o <b>Annulla</b> (Annulla lascia tutto aperto). Se nessuno
ha modifiche non salvate chiede "Chiuderli tutti e uscire?"; puoi disattivare questa domanda in
Preferenze &gt; Avvio e apertura &gt; <b>Chiedi prima di chiudere KanzonasPDF con più documenti
aperti</b>. Chiudere una scheda (<b>File &gt; Chiudi scheda</b>, Ctrl+W) chiede conferma solo per
quel documento.</p>
<h3 id="start-6">Barra multifunzione</h3>
<p>I comandi sono raggruppati in schede: Home, Annotazioni, Disegno, Misure, Disponi, Revisione,
Proteggi, Moduli, Pagine, Stampa, Visualizza, Lettura e CAD. Apri, salva, stampa, annulla,
ripeti, Indietro e Avanti si trovano a sinistra delle schede, e la casella Trova (con il numero di
corrispondenze e le frecce su e giù) si trova alla loro destra.</p>
<p align="center"><img src="kz:ribbon/Home/Tools"><br><span class="cap">Il gruppo Strumenti della
scheda Home</span></p>
<p>La scheda <b>Annotazioni</b> contiene solo annotazioni: commenti, note, caselle di testo,
richiami, timbri, legende, forme e icone di file allegati. Le annotazioni restano modificabili in
qualsiasi visualizzatore PDF (Adobe Reader, browser) finché non le appiattisci. Tutto il resto che
aggiungi (immagini, testo scritto con Modifica testo, firme, sigle, date) viene scritto nella
pagina stessa, quindi in un visualizzatore appare e si comporta come appiattito; Modifica testo e
Modifica oggetti (scheda Home) possono comunque modificarlo qui, come fanno Acrobat e
PDF-XChange.</p>
<p>La barra multifunzione è compatta: due righe di pulsanti, e ogni scheda entra in uno schermo
largo 1366 pixel, in inglese, spagnolo e italiano. I comandi usati meno spesso condividono un
pulsante con una freccia accanto: fai clic sul pulsante per il comando che mostra, o sulla freccia
per gli altri (il pulsante mostra poi l'ultimo usato).</p>
<ul>
<li>Scheda Home: la freccia di Evidenzia contiene Evidenzia area, Sottolinea e Barrato; quella di
Commento contiene Nota; quella di Casella di testo contiene Richiamo; quella di Firma contiene
Sigla. Riduci e Ingrandisci sono icone sotto Dimensioni reali.</li>
<li>Scheda Annotazioni: la freccia di Evidenzia contiene Evidenzia area; quella di Commento
contiene Nota; quella di Richiamo contiene Casella di testo.</li>
<li>Scheda Pagine: la freccia di Intestazione e piè di pagina contiene Filigrana e Sfondo; quella
di Estrai contiene Sostituisci.</li>
</ul>
<p>Altri comandi sono elencati sotto la freccia stretta all'estremità destra di un gruppo:
Impostazioni griglia accanto agli interruttori di aggancio, Sposta su e Sposta giù nel gruppo
Organizza della scheda Pagine, Allegati e Richiami tavole nel suo gruppo Documento, Comprimi e
Nomi gruppi nel gruppo Barra multifunzione della scheda Visualizza, Allinea nel gruppo Modifica
della scheda CAD. Se la finestra è troppo stretta per una scheda, scorrila lateralmente con la
rotellina del mouse o con la barra sottile sotto di essa.</p>
<p><b>Cambiare la barra multifunzione</b> (menu Visualizza):</p>
<ul>
<li><b>Visualizza &gt; Mostra i nomi dei gruppi sulla barra multifunzione</b> aggiunge un nome
sotto ogni gruppo di pulsanti (la barra diventa un po' più alta, come in Microsoft Office).</li>
<li><b>Visualizza &gt; Mostra barra dei menu</b> (Ctrl+Shift+M) nasconde o mostra la barra dei
menu File, Modifica, Visualizza... Quando è nascosta, il pulsante &#9776; a destra delle schede
della barra multifunzione contiene tutti i menu, e tutte le scorciatoie da tastiera continuano a
funzionare.</li>
<li><b>Visualizza &gt; Comprimi barra multifunzione</b> (Ctrl+F1, o doppio clic su una scheda)
mostra solo i nomi delle schede. Fai clic su una scheda per aprirla per un momento: si richiude
quando usi un comando, fai clic altrove nella finestra o premi Esc (quel clic non fa
altro). Fai doppio clic su una scheda per lasciare aperta la barra.</li>
<li>Togli la spunta da <b>Visualizza &gt; Barra multifunzione (al posto delle barre degli
strumenti)</b> per le classiche barre degli strumenti compatte (zoom, numero di pagina e Trova
tornano allora nella barra degli strumenti superiore).</li>
</ul>
<p>I menu contengono sempre tutti i comandi. Il menu <b>Strumenti</b> contiene tutti gli
strumenti: prima Seleziona, Mano, Modifica testo e Modifica oggetti, poi gli altri in sottomenu
per tipo: Annotazioni, Forme, Misure, Firma, Campi modulo, Strumenti pagina e Disegno.</p>
<h3 id="start-statusbar">Barra inferiore</h3>
<p>In basso a destra: la navigazione tra le pagine (prima, precedente, numero di pagina,
successiva, ultima pagina), Adatta alla pagina, Adatta alla larghezza, Dimensioni reali, un
cursore dello zoom e la casella dello zoom con riduci e ingrandisci, come in PDF-XChange Editor.
L'elenco della casella dello zoom ha, dopo le percentuali, Adatta alla larghezza, Adatta al
contenuto, Adatta alla pagina e Adatta alla pagina e annotazioni. Poi le dimensioni della pagina e la posizione del puntatore ("8.50 &times; 11.00
in&nbsp;&nbsp;(1.25, 3.40)": dall'angolo in alto a sinistra della pagina come viene mostrata,
nelle unità dei righelli), <b>Riusa</b> e la scala di disegno della pagina corrente (in grigio,
"non impostata", se non ne ha una; fai clic per impostarla).</p>
<p>In una finestra stretta (agganciata a metà schermo, per esempio) la barra tiene la navigazione
tra le pagine e la casella dello zoom e nasconde il resto finché ci sta: prima la posizione del
puntatore, poi il cursore dello zoom, i tre pulsanti dello zoom, Riusa e la scala. Tornano
quando la finestra è di nuovo abbastanza larga.</p>
<p>Con <b>Riusa</b> attivo (il predefinito), dopo aver disegnato un'annotazione il suo strumento
resta scelto per la successiva. Disattivo: si torna allo strumento della modalità mouse
(Seleziona, Mano o Modifica oggetti), come fa il pulsante Reuse di Bluebeam. In entrambi i casi
ciò che hai disegnato resta selezionato, così Proprietà lo modifica.</p>
<p class="tip">Un messaggio della barra inferiore troppo lungo per lo spazio a sinistra dei
controlli di pagina termina con "...": passaci sopra con il mouse per leggerlo per intero.</p>
<h3 id="start-3">Pannelli</h3>
<p class="where">Menu Visualizza; la barra dei pannelli sul bordo sinistro</p>
<p>Tasti: F4 Pagine, F9 Segnalibri, F6 Proprietà, F8 Cassetta degli attrezzi, F7 Elenco annotazioni, F10 Vista divisa.</p>
<p>Pagine, Segnalibri, Livelli, Oggetti e Raccolte partono a sinistra, Proprietà e la Cassetta
degli attrezzi a destra, l'Elenco annotazioni in basso. <b>Visualizza &gt; Pannello Livelli</b>,
<b>Pannello Oggetti</b> e <b>Pannello Raccolte</b> aprono e chiudono gli altri tre (Visualizza
&gt; Scorciatoie da tastiera... può assegnare loro dei tasti). Ogni tasto, comando di menu e icona
della barra dei pannelli apre il suo pannello, o lo chiude quando è visibile.</p>
<p><b>Più pannelli insieme:</b> i pannelli aperti sullo stesso lato sono impilati uno sopra
l'altro. Trascina la maniglia tra due di essi per dare più altezza a uno, e la maniglia tra i
pannelli e la pagina per allargare quel lato.</p>
<p><b>Spostare un pannello:</b> trascinalo per il titolo sull'altro lato o in un altro punto del
suo (sopra o sotto i pannelli che ci sono), oppure su un altro pannello per farne due schede dello
stesso pannello. Oppure fai clic con il tasto destro sul titolo &gt; <b>Sposta sul lato
sinistro</b> o <b>Sposta sul lato destro</b>; il resto di quel menu elenca i pannelli e le barre
degli strumenti da mostrare o nascondere.</p>
<p>I pannelli che avevi aperti quando hai chiuso KanzonasPDF (i loro lati, le loro dimensioni e
quale è in primo piano dove i pannelli sono schede) ricompaiono al successivo avvio. Una finestra
in cui si estrae una scheda parte con i pannelli della finestra da cui proviene. La Vista divisa
all'avvio è sempre chiusa.</p>
<h3 id="start-7">Barra dei pannelli</h3>
<p class="where">Le icone sul bordo sinistro</p>
<p>Aprono i pannelli Pagine, Segnalibri, Livelli, Oggetti, Raccolte, Proprietà, Cassetta degli
attrezzi ed Elenco annotazioni, quanti ne vuoi insieme; un'icona illuminata è un pannello
visibile. Fai di nuovo clic su un'icona illuminata per chiudere il suo pannello e avere più spazio
per la pagina (un pannello che è una scheda dietro un altro passa prima in primo piano). C'è
anche l'icona Allegati.</p>
<p class="tip"><b>Visualizza &gt; Mostra barra dei pannelli (bordo sinistro)</b> nasconde la
barra; il menu Visualizza e il pulsante di chiusura di ogni pannello continuano ad aprire e
chiudere i pannelli.</p>
<h3 id="start-4">Un documento in una finestra a sé</h3>
<p class="shortcut">Ctrl+Shift+N</p>
<p class="where">Visualizza &gt; Sposta scheda in una nuova finestra; clic destro su una scheda
&gt; Sposta in una nuova finestra</p>
<p>Per un secondo monitor: trascina una scheda verso l'alto o verso il basso fuori dalla barra
delle schede e rilasciala, oppure usa uno dei comandi qui sopra. Il documento non viene riaperto:
le modifiche non salvate e la cronologia degli annullamenti lo seguono. Rilascia una scheda sulle
schede di un'altra finestra di KanzonasPDF (oppure fai clic destro su di essa &gt; <b>Sposta nella
finestra</b>) per spostarla lì.</p>
<p>Ogni finestra ha i propri pannelli, strumenti e casella Trova, con le stesse impostazioni. Le
opzioni di visualizzazione (griglia, aggancio, caselle dei commenti, evidenziazione dei campi
modulo, visualizzazione delle annotazioni, controllo ortografico, tema, modalità del mouse) sono
le stesse in tutte le finestre: se ne cambi una, il menu di ogni finestra si adegua.</p>
<p>Chiudere l'ultima scheda di una finestra separata chiude quella finestra. Chiudere la finestra
principale (la prima) le chiude tutte, e la riapertura degli ultimi file all'avvio riporta i
documenti di tutte le finestre nella finestra principale. Chiudere una finestra separata con più
documenti chiede conferma solo per i documenti di quella finestra.</p>
<h3 id="start-8">Tavolozza dei comandi</h3>
<p class="shortcut">Ctrl+Shift+P</p>
<p class="where">Guida &gt; Tavolozza dei comandi...; scheda Visualizza</p>
<ol>
<li>Apri la tavolozza dei comandi.</li>
<li>Digita alcune lettere di ciò che vuoi fare.</li>
<li>Scegli il comando dall'elenco; Invio esegue il primo.</li>
</ol>
<p>Ogni comando di menu e ogni strumento è presente con il suo menu e la sua scorciatoia, quindi
non devi cercare nulla nella barra multifunzione. Le lettere devono solo comparire nell'ordine
giusto ("sal nom" trova Salva con nome, "ruo sin" trova Ruota pagina a sinistra), e i comandi
eseguiti di recente dalla tavolozza compaiono per primi.</p>
<h3 id="start-13">Tema</h3>
<p class="where">Visualizza &gt; Tema</p>
<p>Come Windows (Come il sistema su Linux e macOS), Chiaro o Scuro. I menu, anche quelli del clic
destro, seguono il tema; il grigio intorno alle pagine resta grigio.</p>
<p><b>Visualizza &gt; Mostra etichette di testo sulle barre degli strumenti</b> aggiunge i nomi
sotto le icone. Passa con il mouse su qualsiasi pulsante o casella della barra degli strumenti o
della barra multifunzione per una descrizione comando che indica cosa fa e la sua scorciatoia da
tastiera (quella impostata in Scorciatoie da tastiera); un pulsante che raccoglie più strumenti
(Forme, Misure) indica lo strumento che mostra e il suo tasto. Nella scheda CAD la descrizione
indica le lettere da digitare nella riga di comando (Sposta: digita M e premi Invio).</p>
<h3 id="start-9">Modalità notturna (linee bianche su nero)</h3>
<p class="shortcut">F12</p>
<p class="where">Menu Visualizza; scheda Visualizza; Preferenze &gt; Pagine e visualizzazione</p>
<p>Disegna le pagine come uno schermo CAD. La luminosità viene invertita e i colori vengono
mantenuti, quindi linee e testo neri diventano bianchi su un foglio nero, mentre una linea rossa
resta rossa e un'evidenziazione gialla resta gialla. Anche immagini e scansioni vengono invertite,
come un negativo.</p>
<p>Cambia solo lo schermo: stampa, esportazione, Cattura area e file salvato restano quelli di
sempre. La tua scelta viene ricordata.</p>
<h3 id="start-10">Migliora linee sottili</h3>
<p class="where">Menu Visualizza; Preferenze &gt; Pagine e visualizzazione; attivo per
impostazione predefinita</p>
<p>Ogni linea viene disegnata larga almeno un pixel dello schermo, come l'opzione omonima di
Acrobat. I disegni CAD usano linee molto sottili (un decimo di punto o meno); alla loro larghezza
reale coprono solo una parte di un pixel dello schermo quando lo zoom è ridotto e appaiono grigio
chiaro. Con questa opzione attiva restano scure e leggibili a qualsiasi zoom.</p>
<p>Cambia solo lo schermo: stampa, esportazione, OCR, Confronta e file salvato usano le larghezze
reali delle linee. La tua scelta viene ricordata.</p>
<h3 id="start-11">Mostra spessori di linea</h3>
<p class="where">Menu Visualizza; la freccia del gruppo Visualizzazione della scheda Visualizza;
Preferenze &gt; Pagine e visualizzazione; attivo per impostazione predefinita</p>
<p>Le linee vengono disegnate con lo spessore che dà loro il disegno. Disattivalo per disegnare
ogni linea del disegno della pagina sottile, larga un pixel dello schermo, come fanno i programmi
CAD con gli spessori di linea nascosti: un contorno spesso e una linea di quota sottile appaiono
uguali, e le linee vicine restano separate quando lo zoom è ridotto. Le annotazioni mantengono la
propria larghezza.</p>
<p>Cambia solo lo schermo: stampa, esportazione, OCR, Confronta e file salvato usano le larghezze
reali delle linee. La tua scelta viene ricordata.</p>
<h3 id="start-12">Annotazioni fuori dalla pagina</h3>
<p>Metti annotazioni, immagini e disegni catturati ovunque nel grigio attorno a una pagina:
accanto a un disegno, oppure altre tavole incollate a fianco per ricomporre un disegno diviso su
più fogli (Cattura area, Shift+P, le mantiene nitide). Una pagina con annotazioni accanto riceve
solo lo spazio che serve, su quei lati (lo stesso a sinistra e a destra, così le pagine restano
allineate; con due pagine affiancate, la pagina successiva si sposta perché nulla venga coperto).
Un clic o un trascinamento nel grigio va alla pagina più vicina.</p>
<p>Queste annotazioni vengono salvate nel file, ma <b>non vengono stampate</b> a meno che tu non
lo scelga nella finestra Stampa (Annotazioni fuori dalle pagine), e gli altri programmi PDF come
Acrobat non le mostrano (in Acrobat, al massimo si vedono riducendo lo zoom), quindi usale per le
tue note.</p>
<p class="tip">Per dare lo spazio a tutti, usa <b>Pagine &gt; Aggiungi spazio attorno alla
pagina...</b>: quello spazio fa parte della pagina.</p>
<ul>
<li><b>Visualizza &gt; Adatta alla pagina e annotazioni</b> (anche nell'elenco della casella dello
zoom) mostra una pagina con tutto ciò che le sta accanto; Adatta alla pagina e Adatta alla
larghezza adattano le pagine come sempre.</li>
<li><b>Revisione &gt; Mostra annotazioni</b> le nasconde o le mostra tutte; <b>Mostra annotazioni
sulla pagina</b> e <b>Mostra annotazioni fuori dalle pagine</b> nascondono un tipo o l'altro (con
quelle fuori nascoste, lo spazio attorno alle pagine si richiude).</li>
<li>Sanifica documento e Rimuovi le informazioni nascoste (quando applichi gli oscuramenti)
rimuovono le annotazioni del tutto fuori da una pagina.</li>
</ul>
<p>La prima volta in un documento che qualcosa che disegni, incolli o sposti esce dalla pagina,
KanzonasPDF chiede come stampare queste annotazioni: <b>Non stamparle</b>, <b>Stesso foglio</b> o
<b>Foglio aggiuntivo</b>. La tua risposta è l'impostazione iniziale della finestra Stampa (lì puoi
cambiarla). Seleziona <b>Non chiedere più</b> perché non lo chieda più.</p>


<h2 id="free">Gratuito</h2>
<p class="intro">Le versioni ufficiali di KanzonasPDF restano gratuite per uso personale e
commerciale.</p>
<ul>
<li>Niente abbonamenti e nessuna scadenza di prova.</li>
<li>Nessun livello di funzioni a pagamento: le donazioni facoltative non sbloccano mai
funzioni.</li>
<li>Nessun account obbligatorio e nessun servizio cloud a pagamento obbligatorio.</li>
</ul>
<p>Il codice sorgente è disponibile con licenza GNU AGPL-3.0.</p>


<h2 id="navigate">Spostarsi nel documento</h2>
<p class="intro">Girare le pagine, saltare e tornare indietro, ingrandire e spostare la vista,
seguire e creare collegamenti, trovare e sostituire testo, e vedere due punti insieme.</p>
<h3 id="navigate-0">Pagina successiva / precedente</h3>
<p class="where">Visualizza &gt; Vai a; i pulsanti &#9664; &#9654; accanto al numero di pagina
nella barra inferiore</p>
<ul><li>Pagina successiva o precedente: freccia destra o sinistra, Page Down o Page Up.</li><li>Prima o ultima pagina: Home o End.</li><li>Vai a pagina: Ctrl+Alt+G.</li></ul>
<p>Digita un numero di pagina nella casella della pagina e premi Invio per andarci.
<b>Visualizza &gt; Vai a &gt; Vai a pagina...</b> (Ctrl+Alt+G) mette il cursore nella casella della
pagina, pronta per un numero. Con le barre degli strumenti classiche, i pulsanti e la casella
della pagina sono nella barra degli strumenti.</p>
<p>Visualizza &gt; Vai a ha anche <b>Pagina successiva</b>, <b>Pagina precedente</b>, <b>Prima
pagina</b> e <b>Ultima pagina</b>, così li trovano anche la tavolozza dei comandi e la riga di
comando CAD ("pagina successiva", "ultima pagina").</p>
<h3 id="navigate-1">Indietro / Avanti</h3>
<p class="shortcut">Alt+Left / Alt+Right</p>
<p class="where">Visualizza &gt; Vai a &gt; Indietro e Avanti; le frecce accanto ad Annulla e
Ripeti, a sinistra delle schede della barra multifunzione; le prime due voci quando fai clic
destro sulla pagina</p>
<p><b>Indietro</b> torna dov'eri prima di un salto, nello stesso punto e con lo stesso zoom, e
<b>Avanti</b> va di nuovo avanti dopo Indietro. Un salto è:</p>
<ul><li>seguire un collegamento, anche un collegamento a un altro PDF (Indietro torna al
documento in cui eri, riaprendolo se ne hai chiuso la scheda);</li><li>un segnalibro, Vai a
pagina, Prima pagina o Ultima pagina, o una pagina scelta nel pannello Pagine;</li><li>un'annotazione
scelta nell'elenco delle annotazioni o con Commento successivo / precedente, o un foglio scelto in
un insieme;</li><li>la prima corrispondenza di una ricerca (le successive non aggiungono
passi).</li></ul>
<p>Scorrere e la pagina successiva o precedente non sono salti. Si tengono fino a 100 passi in
ciascun senso; un nuovo salto dopo Indietro riparte da lì. Un collegamento a una pagina mostra
quella pagina dal punto indicato dal collegamento, anche sui fogli ruotati di un quarto di giro, e
mai così in basso che la pagina esca dalla finestra.</p>
<h3 id="navigate-2">Il punto di un collegamento a parte</h3>
<p class="where">Clic centrale su un collegamento; Preferenze &gt; Mouse &gt; Il clic centrale su
un collegamento apre</p>
<ol><li>Fai clic con il tasto centrale su un collegamento a una pagina dello stesso documento
(con Ctrl premuto, come serve per il clic sinistro, tranne con lo strumento Mano).</li><li>La
prima volta, scegli dove si apre: in una <b>nuova scheda</b> del documento, a destra della sua
scheda, o nella <b>vista divisa</b>. Seleziona <b>Ricorda la mia scelta</b> per non sentirti più
chiedere.</li></ol>
<p>Vedi dove porta il collegamento senza lasciare il punto in cui sei. La nuova scheda è di sola
lettura, e il suo nome lo dice: "(sola lettura)". Segue ogni modifica fatta nella scheda propria
del documento, ma modifichi, annoti, salvi e annulli lì (Salva e Annulla nella scheda di sola
lettura agiscono su di essa). Chiudere la scheda di sola lettura lascia aperto il documento, e
chiudere il documento ne chiude le schede di sola lettura. Anche la vista divisa è di sola
lettura.</p>
<p class="tip">Tenere premuta la rotellina e trascinare continua a spostare la pagina: solo un
clic con il tasto centrale apre il collegamento.</p>
<h3 id="navigate-3">Ingrandisci / Riduci</h3>
<p class="shortcut">Ctrl+Più / Ctrl+Meno</p>
<p class="where">Menu Visualizza; scheda Home &gt; Zoom; il cursore e la casella dello zoom
nella barra inferiore</p>
<p>Anche Ctrl+rotellina del mouse esegue lo zoom, e anche <b>Ctrl+=</b> ingrandisce (senza Shift). <b>Adatta alla larghezza</b> è Ctrl+2, <b>Adatta alla pagina</b> Ctrl+0, <b>Adatta al contenuto</b> Ctrl+3 e <b>Dimensioni reali</b> Ctrl+1. I quattro comandi di adattamento sono anche in fondo all'elenco della casella dello zoom.</p>
<p><b>Visualizza &gt; Adatta al contenuto</b> adatta lo zoom perché ciò che è disegnato nella
pagina riempia la larghezza della finestra, senza i margini vuoti ai lati, e tiene il punto in cui
sei nella pagina, come Adatta alla larghezza: un libro con margini ampi si legge più grande su un
portatile, e un piccolo disegno su una tavola grande riempie la finestra da un lato all'altro.</p>
<p>Le annotazioni visibili contano come parte del disegno; una pagina vuota usa Adatta alla
pagina.</p>
<p>Nella casella dello zoom, digita una percentuale dal 10% al 6400%: 25.5 e 25,5 funzionano
entrambi, e anche 1,000 vale 1000%. Uno zoom non intero viene mostrato con un decimale.</p>
<p>Con la rotellina del mouse la pagina segue subito, un po' sfocata, e torna nitida appena la
rotellina si ferma. I disegni pesanti e le scansioni grandi si completano allo stesso modo dopo
ogni zoom o scorrimento, partendo dal centro della finestra, così la finestra non resta mai ad
aspettarli.</p>
<p><b>Adatta alla larghezza</b>, <b>Adatta alla pagina</b> e <b>Adatta al contenuto</b> continuano ad adattare la vista quando
la finestra o un pannello laterale cambiano dimensione, finché non scegli tu uno zoom. I documenti
si aprono con Adatta alla larghezza, alla pagina in cui eri l'ultima volta; puoi cambiare
entrambe le cose in Preferenze &gt; Avvio e apertura (<b>Zoom all'apertura</b> e <b>Riapri
all'ultima pagina visualizzata</b>).</p>
<p class="tip">Un documento molto lungo non può arrivare a uno zoom così alto: tutte le sue
pagine, una sotto l'altra, devono restare entro la dimensione massima che una finestra riesce a
disegnare.</p>
<h3 id="navigate-4">Miniature delle pagine</h3>
<p class="shortcut">F4</p>
<p class="where">Visualizza &gt; Miniature delle pagine; scheda Visualizza &gt; Pannelli; la
barra dei pannelli</p>
<p>Mostra o nasconde il pannello Pagine, una piccola immagine di ogni pagina. Fai clic su una per
andare a quella pagina (Indietro ti riporta indietro). Vedi <a href="#pages">Pagine</a> per
spostare, aggiungere ed eliminare pagine da lì.</p>
<h3 id="navigate-5">Collegamenti nel PDF</h3>

<p>Punta un collegamento per vedere dove porta. Con lo strumento <b>Mano</b>, fai clic su di esso
(il puntatore diventa una mano). Con qualsiasi altro strumento, in ogni modalità del mouse, fai
<b>Ctrl+clic</b> su di esso (tenendo premuto Ctrl sopra un collegamento compaiono una mano e la
destinazione).</p>
<ul><li>Un collegamento a una pagina del documento porta lì.</li><li>Un indirizzo web o e-mail
chiede prima conferma, poi si apre nel browser o nel programma di posta (seleziona <b>Non
chiedere più</b> per saltare la domanda da quel momento in poi).</li><li>Un collegamento a un
altro PDF lo apre in una nuova scheda; uno a un punto con nome nell'altro file lo apre in quel
punto.</li><li>Un collegamento a un altro tipo di file chiede conferma prima di aprirlo. Si aprono
solo documenti, immagini, file multimediali e disegni comuni: i collegamenti che avvierebbero un
programma, uno script o un file con macro vengono rifiutati.</li><li>Un collegamento a un file su
un altro computer (una condivisione di rete) chiede prima conferma; su Windows, aprirlo invia a quel computer le tue credenziali di accesso a Windows.</li></ul>
<p>I collegamenti scritti da AutoCAD e da altri programmi CAD quando stampano un gruppo di tavole
funzionano così, compresi i collegamenti a file con spazi nel nome.</p>
<p><b>Quando il file collegato non è dove dice il collegamento</b> (un indice creato sul computer
di un'altra persona punta alla sua cartella utente, C:\\Users\\<i>nome utente</i>\\..., oppure le
cartelle sono state spostate o sincronizzate altrove), KanzonasPDF lo cerca a partire dalla
cartella del documento che stai leggendo: il nome del file del collegamento in quella cartella,
oppure le sue ultime cartelle e il nome del file (Drawings\\14854940.pdf) in quella cartella o
qualche cartella più in alto. Se trova il file, lo apre e la barra di stato indica quale file ha
aperto; altrimenti il messaggio dice dove punta il collegamento e, su Windows, quando si tratta
della cartella utente di un'altra persona.</p>
<p class="tip">Perché Ctrl: un clic semplice seleziona, disegna o modifica ciò su cui si trova il
collegamento, così lavorando su testo, immagini o annotazioni con un collegamento non lo apri mai
per sbaglio.</p>
<h3 id="navigate-6">Trasforma qualsiasi cosa in un collegamento</h3>
<p class="where">Clic destro su ciò che è selezionato &gt; Aggiungi collegamento...</p>
<ol><li>Seleziona ciò che deve diventare cliccabile: <b>parole</b> con lo strumento Seleziona,
<b>annotazioni</b> (timbri, caselle di testo, forme, immagini, firme), oppure <b>immagini, forme e
testo</b> della pagina stessa con Modifica oggetti.</li><li>Fai clic con il tasto destro e scegli
<b>Aggiungi collegamento...</b>.</li><li>Digita un indirizzo web o e-mail (www.example.com va
bene; https:// viene aggiunto) oppure scegli una pagina di questo documento.</li><li>Scegli il
suo <b>Aspetto</b>.</li></ol>
<p>Diventano cliccabili solo le parole selezionate; una selezione su più righe crea un unico
collegamento. Gli aspetti:</p>
<ul><li><b>Sottolineatura</b>: una sottile linea blu disegnata nella pagina (la scelta
predefinita per le parole).</li><li><b>Riquadro intorno</b>.</li><li><b>Niente</b> (la scelta
predefinita per immagini, forme e annotazioni; il puntatore trova comunque il
collegamento).</li></ul>
<p>Le parole, l'immagine o l'annotazione in sé non cambiano.</p>
<h3 id="navigate-7">I collegamenti restano con ciò su cui si trovano</h3>
<p>Sposta, ridimensiona o ruota un'annotazione, un'immagine, una forma o un paragrafo con un
collegamento, oppure sposta con Modifica testo una riga con un collegamento, e il collegamento
(con la sua sottolineatura) si sposta insieme; eliminali e sparisce anche il loro collegamento.
Se modifichi con Modifica testo parole con un collegamento, il collegamento resta, compresi i
collegamenti che AutoCAD scrive su un gruppo di tavole.</p>
<p>Un collegamento ricorda su cosa è stato creato, quindi si sposta solo con quello: una nuvola o
un riquadro disegnato attorno a parole con un collegamento non si porta dietro il collegamento
delle parole quando viene spostato o eliminato. Dove i collegamenti si sovrappongono, Rimuovi
collegamento e Modifica collegamento agiscono sul più piccolo sotto il puntatore (il collegamento
delle parole, non quello di una nuvola che le circonda).</p>
<h3 id="navigate-8">Nuovo testo con collegamento</h3>
<p class="where">Scheda Home &gt; Inserisci &gt; Collegamenti; Strumenti &gt; Strumenti pagina
&gt; Collegamenti</p>
<ol><li>Scegli lo strumento <b>Collegamenti</b>.</li><li>Fai clic su un punto vuoto del foglio o
trascinaci sopra un riquadro.</li><li>Digita l'indirizzo o scegli una pagina. <b>Scrivi questo
testo sulla pagina</b> è selezionato, e il testo mostra l'indirizzo mentre lo digiti; se
preferisci, digita invece parole tue ("Il nostro sito").</li></ol>
<p>Il testo viene scritto nella pagina, in blu e sottolineato, con la dimensione di Modifica
testo per il testo nuovo (o adattato al riquadro), e il collegamento copre esattamente quel
testo.</p>
<p class="tip">Trascina un riquadro su ciò che è già nella pagina (un disegno, una scansione) per
rendere cliccabile quell'area senza scrivere nulla.</p>
<h3 id="navigate-9">Modificare o rimuovere un collegamento</h3>
<p class="where">Clic destro su un collegamento &gt; Modifica collegamento... o Rimuovi
collegamento; clic su di esso con lo strumento Collegamenti</p>
<p><b>Modifica collegamento...</b> cambia dove porta, il suo aspetto e le parole che ha scritto.
<b>Rimuovi collegamento</b> toglie il collegamento e la sua sottolineatura; le parole o
l'immagine su cui si trovava restano, e le parole scritte dal collegamento stesso spariscono con
lui. Anche un clic su un collegamento con lo strumento Collegamenti lo apre per la modifica, con
<b>Elimina collegamento</b>.</p>
<p>Lo strumento Collegamenti mostra i collegamenti della pagina come riquadri blu tratteggiati.
Tutte le parti di uno stesso collegamento (su più righe) cambiano e spariscono insieme. Ctrl+Z
annulla ognuna di queste operazioni.</p>
<p class="tip">Per un'intera serie di disegni, <b>Pagine &gt; Collega i richiami alle
tavole...</b> crea i collegamenti per te a partire dai numeri delle tavole.</p>
<h3 id="navigate-10">Panoramica</h3>
<p class="shortcut">H</p>
<p class="where">Strumenti &gt; Mano; le barre di scorrimento</p>
<p>Scegli lo strumento Mano e trascina la pagina, oppure usa le barre di scorrimento. Con qualsiasi strumento, <b>tieni premuta la barra spaziatrice e trascina</b> oppure <b>tieni premuta la rotellina del mouse e trascina</b>: il
puntatore è una mano mentre tieni premuta la barra spaziatrice, e rilasciandola torna lo
strumento (uno spazio scritto in una casella di testo o in un campo resta uno spazio).
<b>Shift+rotellina</b> (o Shift+Left e Shift+Right) scorre sempre a sinistra e a destra, in ogni modalità del mouse, anche
dove uno scatto della rotellina altrimenti girerebbe pagina. KanzonasPDF parte con lo strumento
Mano nella modalità del mouse Mano.</p>
<p class="tip">Sopra un elenco a discesa o una casella numerica con le frecce su e giù, in una
finestra, un pannello o la barra multifunzione, la rotellina scorre ciò che li contiene e ne
lascia stare il valore: fai clic, oppure usa i tasti freccia o le sue frecce, per cambiarlo.</p>
<h3 id="navigate-11">Modalità del mouse</h3>
<p class="shortcut">F2</p>
<p class="where">Scheda Home &gt; Mouse (Seleziona, Mano e CAD); il menu Visualizza; Preferenze
&gt; Mouse</p>
<p>Tre modi di lavorare, ognuno con le sue opzioni (vedi <a href="#preferences">Preferenze</a>). La scelta viene ricordata.</p>
<ul><li><b>Mouse: Standard (freccia, la rotellina scorre)</b>: KanzonasPDF parte con lo strumento
Seleziona (la freccia) ed Esc torna a quello; la rotellina scorre e Ctrl+rotellina esegue lo
zoom. In questa modalità niente trascina la pagina: scegliere lo strumento Mano (H) dà Seleziona,
quindi tieni premuta la rotellina (o la barra spaziatrice) e trascina per spostare la pagina,
oppure passa alla modalità del mouse Mano.</li>
<li><b>Mouse: Mano (trascina la pagina)</b>: parte con lo strumento Mano, che serve solo a
guardare: trascina la pagina, segue i collegamenti e compila i campi dei moduli, e non seleziona
mai testo, annotazioni o oggetti (per questo scegli Seleziona, V). In questa modalità il
movimento libero della pagina è attivo, quindi la Mano trascina la pagina ovunque, anche quando
entra tutta nella finestra. È la modalità con cui KanzonasPDF parte la prima volta.</li>
<li><b>Mouse: CAD (la rotellina esegue lo zoom, tienila premuta per la panoramica)</b>: come in
AutoCAD, la rotellina ingrandisce e riduce attorno al cursore e, tenendola premuta, sposti la
tavola, così puoi muoverti in un disegno con qualsiasi strumento attivo. Come in Bluebeam, tieni
premuto <b>Ctrl</b> e gira la rotellina per scorrere in alto e in basso. Le pagine stanno su
un'area di lavoro aperta, il puntatore è una <b>croce</b> (tranne con la Mano), la selezione
funziona come nei programmi CAD e compare la scheda <b>CAD</b>, in primo piano, con Sposta, Copia,
Ruota e gli altri comandi CAD (vedi <a href="#cad">Modalità CAD</a>). F2 la attiva, e la
disattiva tornando alla modalità che avevi.</li></ul>
<h3 id="navigate-12">Movimento libero della pagina (trascina la pagina oltre i bordi)</h3>
<p class="where">Menu Visualizza; sotto la freccia di scheda Visualizza &gt;
Visualizzazione</p>
<p>Un'area di lavoro aperta intorno alle pagine, così lo strumento Mano (o la rotellina tenuta
premuta) trascina la pagina ovunque, in alto, in basso e di lato, anche quando l'intera pagina
entra nella finestra, per esempio dopo Adatta alla pagina.</p>
<p>Il menu lo attiva o disattiva per la modalità del mouse in uso; ogni modalità ricorda la
propria impostazione (attivo in modalità Mano, disattivato in modalità Standard, attivo in
modalità CAD).</p>
<h3 id="navigate-13">Scorri una pagina per scatto della rotellina</h3>
<p class="where">Menu Visualizza; attivo per impostazione predefinita</p>
<p>Quando l'intera pagina entra nella finestra, in altezza e in larghezza (per esempio dopo
<b>Adatta alla pagina</b>), ogni scatto della rotellina passa alla pagina successiva o
precedente, centrata, invece di scorrere di poco. Appena ingrandisci tanto che un bordo della
pagina esce dalla finestra, la rotellina scorre normalmente. Disattivalo per uno scorrimento
fluido. Ogni modalità del mouse ricorda la propria impostazione; in modalità CAD la rotellina
esegue invece lo zoom.</p>
<p class="tip">Tieni premuto <b>Shift</b> per scorrere a sinistra e a destra invece di girare
pagina.</p>
<h3 id="navigate-14">Trova testo</h3>
<p class="shortcut">Ctrl+F</p>
<p class="where">Modifica &gt; Trova; la casella Trova a destra delle schede della barra
multifunzione</p>
<ol><li>Premi Ctrl+F.</li><li>Digita cosa cercare.</li><li>Premi Invio (o F3, <b>Trova successivo</b>) per la corrispondenza successiva e Shift+Invio (o Shift+F3, <b>Trova precedente</b>) per la precedente, oppure usa le frecce su e giù accanto alla casella.</li></ol>
<p>Il contatore accanto alla casella mostra a quale corrispondenza sei e quante ce ne sono ("3 di
120"; "Nessuna corrispondenza" quando non ce ne sono). Una parola divisa da un trattino a fine
riga conta come una sola corrispondenza.</p>
<p>La ricerca parte dalla pagina in cui sei e mostra la prima corrispondenza appena la trova. Nei
documenti lunghi continua a cercare nel resto in background (il contatore indica "3 di 120+" e la
barra di stato mostra quante pagine sono state esaminate) mentre continui a lavorare. Se cambi il
testo o modifichi il documento, la ricerca riparte da capo.</p>
<p>La corrispondenza corrente è ombreggiata in arancione con una spessa cornice arancione, che
resta abbastanza grande da notarla anche quando la vista è ridotta e il testo è minuscolo. Nella
vista <b>Adatta alla pagina</b>, ogni corrispondenza porta in primo piano la sua pagina intera,
centrata.</p>
<h3 id="navigate-15">Sostituisci testo...</h3>
<p class="shortcut">Ctrl+H</p>
<p class="where">Modifica &gt; Sostituisci testo...</p>
<ol><li>Digita cosa trovare e con cosa sostituirlo.</li><li>Seleziona
<b>Maiuscole/minuscole</b> o <b>Solo parole intere</b> se serve.</li><li>Scegli <b>Tutte le
pagine</b> o questa pagina.</li><li>Fai clic su <b>Sostituisci tutto</b>.</li></ol>
<p>Cambia il testo del PDF stesso (non i commenti). Ogni riga che cambia viene riscritta come fa
Modifica testo, nel carattere della riga quando questo contiene i caratteri necessari, con ogni
parola nel suo stile (grassetto, corsivo, colore...). Le pagine con segni di oscuramento non
ancora applicati vengono saltate (indica quali). Ctrl+Z annulla l'intera sostituzione.</p>
<p class="tip">Una riga viene riscritta sul posto e non va a capo di nuovo: quando il nuovo testo
finisce sopra altro testo o oltre il bordo della pagina, Sostituisci testo indica in quali pagine.
Annullala, oppure reimpagina il paragrafo con Modifica testo.</p>
<h3 id="navigate-16">Vista divisa</h3>
<p class="shortcut">F10</p>
<p class="where">Visualizza &gt; Vista divisa; scheda Visualizza &gt; Pannelli</p>
<p>Una seconda vista che scorre per conto suo, sotto i documenti, o accanto a loro con
<b>Affiancate</b> sulla sua barra (ricordato). Trascina la barra tra le due per dividere lo
spazio. Serve solo per guardare: apporta le modifiche nella vista principale (si vedono in
entrambe).</p>
<p>Il suo elenco mostra <b>Il documento in primo piano</b> (segue le schede) o un altro documento
aperto, per confrontare una pianta con una tavola di dettaglio o una revisione con un'altra. Se
quel documento viene chiuso, mostra quello in primo piano.</p>
<p>Spunta <b>Sincronizza</b> per scorrere e ingrandire le due viste insieme, come Sync di
Bluebeam:</p>
<ul><li><b>Per numero di pagina</b> tiene la stessa pagina in entrambe (due revisioni di una serie
di tavole).</li><li><b>Per le pagine visibili</b> tiene abbinate le due pagine mostrate quando
l'hai spuntato, ai loro zoom (una pianta e il suo dettaglio); muovere una vista muove
l'altra.</li></ul>
<h3 id="navigate-17">Righelli</h3>
<p class="shortcut">Ctrl+R</p>
<p class="where">Visualizza &gt; Righelli; scheda Visualizza &gt; Visualizzazione</p>
<p>Righelli lungo il bordo superiore e sinistro del documento. Misurano la pagina sotto il
puntatore (o la pagina visibile) dal suo angolo in alto a sinistra come viene mostrata, in unità
della carta: la lunghezza della pagina è la fascia più chiara, e una linea segna dove si trova il
puntatore.</p>
<p>Fai clic destro su un righello (o sul quadrato dove si incontrano) per scegliere Pollici,
Millimetri o Punti; la posizione del puntatore nella barra inferiore usa le stesse unità. La prima
volta sono pollici dove il computer misura in pollici, millimetri altrove. Restano attivi per ogni
documento finché non li disattivi.</p>


<h2 id="reading">Leggere comodamente</h2>
<p class="intro">Leggi su tutto lo schermo, con una pagina o due affiancate, come testo semplice
in caratteri grandi oppure ad alta voce. Si trovano nel menu Visualizza e nella scheda
<b>Lettura</b> della barra multifunzione.</p>
<h3 id="reading-0">Schermo intero</h3>
<p class="shortcut">F11</p>
<p class="where">Visualizza &gt; Schermo intero; scheda Lettura &gt; Schermo</p>
<p>Solo le pagine, su tutto lo schermo: le barre degli strumenti o la barra multifunzione, la
barra dei menu, i pannelli, le schede e la barra di stato sono nascosti. Porta il puntatore sul
bordo superiore dello schermo e scende una barra sottile con pagina precedente e successiva,
zoom, i layout di pagina, Modalità lettura, Leggi questa pagina ed <b>Esci da schermo
intero</b>; scompare quando il puntatore torna giù.</p>
<p><b>Esc</b> esce dallo schermo intero, e lo stesso fa di nuovo F11; tutto torna
com'era. Quando è scelto uno strumento, il primo Esc lo rilascia, come al solito, e il successivo
esce (anche in Modalità lettura).</p>
<p class="tip">F11 è lo schermo intero, come nella maggior parte dei programmi; funziona anche
Ctrl+Shift+L. La modalità del mouse CAD è F2.</p>
<h3 id="reading-1">Presentazione</h3>
<p class="shortcut">F5</p>
<p class="where">Visualizza &gt; Presentazione; scheda Lettura &gt; Schermo</p>
<p>Le pagine una alla volta, ognuna adattata a tutto lo schermo su sfondo nero, da mostrare a un
pubblico.</p>
<ul><li><b>Pagina successiva</b>: clic, Spazio, freccia destra o giù, Page Down, Invio o N
(oppure gira la rotellina).</li><li><b>Pagina precedente</b>: clic destro, Backspace, freccia
sinistra o su, Page Up o P.</li><li><b>Home</b> ed <b>End</b>: la prima e l'ultima pagina;
digita un numero di pagina e premi Invio per andarci.</li><li><b>B</b> (o il tasto punto) rende
lo schermo nero e <b>W</b> (o il tasto virgola) bianco, per distogliere lo sguardo del pubblico
dalla diapositiva; qualsiasi tasto riporta la pagina.</li><li><b>L</b> mostra un <b>puntatore
laser</b>: un punto rosso che segue il mouse.</li><li>I <b>collegamenti</b> funzionano: fai
clic su uno per seguirlo (sopra un collegamento il puntatore diventa una mano). <b>Alt+Sinistra</b>
torna alla pagina da cui sei arrivato e <b>Alt+Destra</b> va di nuovo avanti. Un indirizzo web
chiede prima e poi si apre nel browser; un collegamento a un altro file termina la presentazione
e lo apre nella finestra.</li><li><b>Zoom</b>: <b>Ctrl+rotellina</b> ingrandisce o riduce dove si
trova il puntatore, <b>Ctrl+Più</b> e <b>Ctrl+Meno</b> al centro dello schermo, e <b>Ctrl+0</b>
adatta di nuovo la pagina (anche girare pagina lo fa). Con lo zoom, trascina per spostarti sulla
pagina; un clic senza trascinare gira ancora la pagina o segue un collegamento.</li></ul>
<p>Il puntatore del mouse si nasconde dopo due secondi di immobilità. <b>Esc</b> termina la
presentazione, e la finestra mostra la pagina su cui hai finito. Premendo di nuovo F5 la
presentazione torna in primo piano.</p>
<p>Le annotazioni appaiono come sono sulla pagina (a meno che Mostra annotazioni sia
disattivato). La presentazione mostra soltanto il documento: nulla al suo interno modifica il
file. Una modifica fatta nel frattempo nella finestra (con la presentazione su un secondo
schermo) compare subito, anche Applica oscuramenti e Annulla.</p>
<h3 id="reading-2">Layout di pagina</h3>
<p class="where">Visualizza &gt; Layout di pagina; scheda Lettura &gt; Layout di pagina</p>
<p>Viene ricordato per ogni documento, come la pagina e lo zoom.</p>
<ul><li><b>Pagina singola</b> (Ctrl+5): una pagina alla volta. Scorri fino alla sua fine (rotellina, Page
Down o freccia giù in fondo alla pagina) e la pagina successiva ne prende il posto; in cima, Page
Up o la freccia su tornano alla fine della pagina precedente.</li>
<li><b>Continua</b> (Ctrl+6): le pagine una sotto l'altra (come KanzonasPDF le ha sempre mostrate).</li>
<li><b>Due pagine</b> (Ctrl+7): due pagine affiancate, una doppia pagina alla volta, che si sfogliano come
in Pagina singola.</li>
<li><b>Due pagine continue</b> (Ctrl+8): due pagine affiancate, con le doppie pagine una sotto
l'altra.</li>
<li><b>Mostra la copertina separatamente</b>: con due pagine affiancate, la prima pagina (la
copertina di un libro) sta da sola a destra, così le pagine sinistre e destre del libro si
allineano: 2 e 3, 4 e 5 e così via. Senza questa opzione, le pagine si accoppiano 1 e 2, 3 e
4.</li></ul>
<p>Con due pagine affiancate, le frecce sinistra e destra, Pagina successiva e Pagina precedente
spostano di un'intera doppia pagina; Adatta alla larghezza adatta le due pagine alla larghezza
della finestra e Adatta alla pagina l'intera doppia pagina.</p>
<p>Ogni strumento funziona in ogni layout, e anche a schermo intero (ogni modifica è un passo
che Annulla può annullare). Con due pagine affiancate, <b>Incolla</b> (Ctrl+V) di Modifica
oggetti mette ciò che hai copiato sulla pagina sotto il puntatore, una selezione trascinata da
una pagina a quella accanto si sposta lì, e <b>Sposta</b> e <b>Copia</b> della modalità CAD la
portano sull'altra pagina quando il secondo punto viene cliccato lì.</p>
<h3 id="reading-3">Modalità lettura</h3>
<p class="shortcut">Ctrl+4</p>
<p class="where">Visualizza &gt; Modalità lettura; scheda Lettura &gt; Leggi</p>
<p>Il testo della pagina in un pannello laterale, reimpaginato come semplici paragrafi in
caratteri grandi che vanno a capo secondo la larghezza del pannello, per uno schermo piccolo o
per occhi stanchi. I titoli sono più grandi, come nella pagina; le immagini vengono omesse. Le
colonne vengono lette in ordine (prima la colonna di sinistra, poi quella di destra), per quanto
lo permette il testo della pagina.</p>
<p>Ingrandisci o riduci il testo con <b>A+</b> e <b>A&minus;</b> o con Ctrl+rotellina nel
pannello (l'impostazione viene ricordata). Il pannello segue la pagina in cui sei e il PDF non
viene modificato.</p>
<p class="tip">Una pagina scansionata non ha testo da mostrare finché non passa per Riconosci
testo (OCR).</p>
<h3 id="reading-4">Leggi ad alta voce</h3>
<p class="where">Visualizza &gt; Leggi ad alta voce; scheda Lettura &gt; Leggi ad alta voce;
File &gt; Preferenze &gt; Lettura</p>
<p>Legge con le voci del computer: le voci di Windows su Windows, le voci di sistema su macOS,
Speech Dispatcher su Linux.</p>
<ul><li><b>Leggi questa pagina</b> (Ctrl+Shift+V) legge la pagina in cui sei.</li>
<li><b>Leggi dal testo selezionato</b> legge dal testo che hai selezionato con lo strumento
Seleziona (o dall'inizio della pagina) fino alla fine del documento.</li>
<li><b>Leggi tutto il documento</b> (Ctrl+Shift+B) legge dalla prima all'ultima pagina.</li>
<li><b>Sospendi o riprendi la lettura</b> (Ctrl+Shift+C) e <b>Interrompi la lettura</b> (Ctrl+Shift+E).</li></ul>
<p>Il testo viene letto una frase alla volta, nell'ordine in cui lo segue un lettore (prima i
titoli, poi le colonne una dopo l'altra). La frase in lettura è ombreggiata in azzurro sulla
pagina e la parola pronunciata in un blu più scuro (con le voci che indicano a quale parola sono
arrivate), e la pagina scorre per seguirla. Scegli la voce e la velocità in File &gt; Preferenze
&gt; Lettura.</p>
<p class="tip">Su Linux, installa Speech Dispatcher (il pacchetto speech-dispatcher, con una voce
come espeak-ng) se la lettura indica che la sintesi vocale non è disponibile.</p>
<h3 id="reading-5">Scorrimento automatico</h3>
<p class="shortcut">Ctrl+Shift+A</p>
<p class="where">Visualizza &gt; Scorrimento automatico; scheda Lettura &gt; Leggi</p>
<p>Il documento scorre lentamente da solo. Le frecce su e giù lo rallentano o lo accelerano (la
velocità viene ricordata), ed Esc o di nuovo Scorrimento automatico lo fermano. In Pagina singola
e Due pagine gira anche le pagine.</p>


<h2 id="cad">Modalità CAD: selezione e scheda CAD</h2>
<p class="intro">In modalità CAD KanzonasPDF seleziona e modifica come un programma CAD: clic,
sposta, clic invece di trascinare, una riga di comando su cui digitare, e Sposta, Copia, Ruota e
gli altri comandi della scheda CAD.</p>
<h3 id="cad-mode">Attivare la modalità CAD</h3>
<p class="shortcut">F2</p>
<p class="where">Visualizza &gt; Mouse: CAD; scheda Home &gt; Mouse; Preferenze &gt; Mouse</p>
<p>La modalità CAD parte con <b>Modifica oggetti</b>, che seleziona tutto insieme: le linee, il
testo e le immagini del disegno stesso e le annotazioni disegnate sopra (nuvole, linee, note...),
in un'unica selezione. Sposta, Copia, Ruota, Scala, Specchia, Allinea, Serie ed Elimina agiscono
poi su tutto insieme, e un solo Ctrl+Z annulla l'operazione. Il testo del disegno viene spostato e
copiato, ma non ruotato, scalato né specchiato.</p>
<p><b>Seleziona</b> (nella scheda CAD, oppure V quando le lettere non vanno alla riga di comando)
seleziona allo stesso modo solo le tue annotazioni o i caratteri del testo della pagina.</p>
<h3 id="cad-clicks">Solo clic, come in AutoCAD</h3>
<ol>
<li>Fai clic per iniziare: il primo angolo di un riquadro di selezione, un grip, ciò che è
selezionato, il primo punto di una forma.</li>
<li>Sposta il mouse senza tenere premuto alcun pulsante. Ciò che stai facendo segue il
puntatore, così lo vedi prima che venga fatto.</li>
<li>Fai di nuovo clic per finire.</li>
</ol>
<p>In modalità CAD non si tiene mai premuto il pulsante del mouse: ciò che altri programmi fanno
trascinando qui è <b>clic, sposta, clic</b>.</p>
<ul>
<li><b>Esc</b> o un <b>clic destro</b> lo interrompe e rimette tutto com'era.</li>
<li>Premere, trascinare e rilasciare conta come un clic e uno spostamento: al rilascio non succede
nulla, il clic successivo lo completa.</li>
<li>Ogni clic, sposta, clic si annulla con un solo Ctrl+Z.</li>
<li>Tenere premuta la <b>rotellina</b> e trascinare sposta ancora la vista, anche a metà.</li>
</ul>
<p class="tip">Per trascinare invece, disattiva <b>Clic, sposta, clic</b> in Preferenze &gt; Mouse
&gt; Opzioni CAD.</p>
<h3 id="cad-0">Fai clic</h3>
<p>Fai clic su un elemento per aggiungerlo alla selezione; <b>Shift+clic</b> lo toglie.
<b>Esc</b> annulla l'intera selezione, anche subito dopo una lettera scritta per la riga di comando
o un clic che ha iniziato un riquadro di selezione.</p>
<ul>
<li>Un clic su un punto vuoto del foglio mantiene la selezione.</li>
<li>Un'annotazione sta sopra il disegno, quindi un clic su di essa prende l'annotazione.
Un'annotazione bloccata non viene presa.</li>
<li>Ciò che è selezionato viene disegnato <b>tratteggiato</b> (trattini blu su bianco, così si
vede anche su una linea blu) con piccoli <b>grip</b> blu alle estremità e agli angoli, come in
AutoCAD.</li>
<li>I <b>tasti freccia</b> spostano di poco l'intera selezione, gli oggetti del disegno e le
annotazioni insieme.</li>
<li>Fai clic destro su un'annotazione per il suo menu, sugli oggetti del disegno per il
loro.</li>
<li><b>Fai doppio clic</b> su un testo per modificarlo: il testo della pagina si apre in Modifica
testo, il testo di un'annotazione (una casella di testo, una nota, il commento di una forma) nel
suo editor.</li>
</ul>
<p><b>Prima del clic</b>, il puntatore mostra cosa prenderebbe un clic. Sopra un elemento che può
prendere (un'annotazione o, con Modifica oggetti, una linea, un testo o un'immagine del disegno)
la croce mostra al centro un piccolo <b>quadratino di selezione</b>, come in AutoCAD, e
quell'elemento si <b>sbiadisce</b> (viene disegnato più chiaro) mentre il puntatore ci passa
sopra, così vedi cosa prenderanno Sposta, Copia, Specchia, Scala e gli altri comandi. Un elemento
già selezionato non si sbiadisce (è tratteggiato), un'annotazione bloccata non ha né l'uno né
l'altro, e nessuno dei due compare mentre un comando chiede dei punti.</p>
<p><b>Su più pagine:</b> ciò che è selezionato in una pagina resta selezionato (con un contorno
blu tratteggiato) mentre aggiungi alla selezione in un'altra. Canc elimina tutto in un solo
passaggio (un Annulla riporta tutto); gli altri comandi (spostare, i tasti freccia, Copia,
Proprietà...) lavorano su ciò che è selezionato nella pagina in cui ti trovi.</p>
<h3 id="cad-3">Clic, sposta, clic</h3>
<ol>
<li>Fai clic su un punto vuoto del foglio.</li>
<li>Sposta il puntatore: il riquadro lo segue.</li>
<li>Fai di nuovo clic.</li>
</ol>
<ul>
<li>Da sinistra a destra è una <b>finestra blu</b> a tratto continuo: prende ciò che sta
interamente al suo interno.</li>
<li>Da destra a sinistra è un <b>riquadro di intersezione verde</b> tratteggiato: prende tutto
ciò che tocca, compresa una linea che lo attraversa.</li>
<li>Tieni premuto Shift al secondo clic per togliere invece gli elementi.</li>
<li>Un riquadro a finestra prende una curva quando la curva, così come è disegnata, sta al suo
interno (i suoi punti di controllo possono sporgere).</li>
</ul>
<p>Il primo angolo viene segnato appena fai clic, e la barra di stato chiede l'altro angolo. Un
clic rapido conta come clic anche se il mouse si è mosso un po' mentre premevi, e un nuovo clic
sul primo angolo mantiene il riquadro. Anche premere su un punto vuoto del foglio, trascinare e
rilasciare avvia un riquadro: il suo altro angolo è il clic successivo. Esc elimina un riquadro
iniziato.</p>
<p>Un riquadro (o un lazo) può anche iniziare e finire nell'<b>area grigia intorno alla
pagina</b>, comodo quando la tavola è tutta coperta. Una forma piena o un'immagine che copre
l'intera tavola (uno sfondo, una scansione) qui conta come foglio vuoto: un clic su di essa avvia
un riquadro, e solo una finestra attorno all'intera tavola la prende (una forma piena anche un
clic proprio sul suo bordo).</p>
<p>Mentre disegni un riquadro o un lazo, ciò che prenderebbe si <b>illumina</b> (in blu per una
finestra, in verde per un riquadro di intersezione), così vedi cosa otterrai prima del secondo
clic (o, con un lazo, prima di rilasciare il pulsante); una volta preso, viene disegnato
tratteggiato con i grip. In un disegno molto grande si completa in un attimo mentre ti
muovi.</p>
<p>Con Seleziona, un riquadro o un lazo che non prende annotazioni seleziona il testo: i
caratteri dentro una finestra, o quelli toccati da un riquadro di intersezione (Ctrl+C li
copia).</p>
<h3 id="cad-4">Lazo</h3>
<p class="where">Preferenze &gt; Mouse &gt; Opzioni CAD</p>
<p>Il lazo è l'unica cosa della modalità CAD che tiene premuto il pulsante, quindi è disattivato
a meno che tu non attivi <b>Tieni premuto il pulsante e trascina per disegnare un lazo</b>. Allora,
tenendo premuto il pulsante e trascinando da un punto vuoto del foglio, disegni un lazo che segue
il puntatore.</p>
<ul>
<li>Se all'inizio lo disegni verso destra, è un lazo a finestra blu (prende ciò che sta
interamente al suo interno).</li>
<li>Verso sinistra, è un lazo di intersezione verde (prende ciò che tocca).</li>
<li>Shift+lazo toglie gli elementi.</li>
</ul>
<h3 id="cad-7">Spostare</h3>
<ol>
<li>Fai clic su ciò che è selezionato per sollevarlo. Sopra un elemento selezionato il puntatore
è la freccia a quattro punte.</li>
<li>Sposta il puntatore: l'intera selezione (annotazioni e linee, testo e immagini della pagina
insieme) lo segue, con il contorno tratteggiato, senza tenere premuto alcun pulsante.</li>
<li>Fai clic dove deve andare per posarla (aggancio come nel disegno; anche fuori, nel grigio
accanto alla pagina).</li>
</ol>
<p>Oppure, al posto dell'ultimo clic, digita una distanza nella riga di comando e premi Invio: si
sposta di quella distanza verso il puntatore, nell'unità di misura della pagina (va bene anche
12'-6"), come l'immissione diretta della distanza di AutoCAD.</p>
<ul>
<li>È un solo passaggio di annullamento; Esc o un clic destro la rimette dov'era.</li>
<li>Un clic in un altro punto seleziona, o avvia un riquadro, e non sposta nulla.</li>
<li>Il doppio clic su un'annotazione selezionata ne modifica ancora il testo.</li>
</ul>
<p><b>Sposta</b> della scheda CAD sposta da un punto base (vedi <a href="#cad-17">Sposta</a>).</p>
<h3 id="cad-8">Grip</h3>
<p>I grip funzionano allo stesso modo: fai clic su uno per attivarlo, sposta il mouse, fai clic
dove deve andare. La barra di stato dice cosa fa il clic successivo. I grip sono:</p>
<ul>
<li>le maniglie quadrate che ridimensionano un'annotazione, gli oggetti del disegno o il riquadro
intorno a più elementi;</li>
<li>le due estremità di una linea, e il rombo al centro che la curva;</li>
<li>gli angoli di un poligono, di una polilinea o di una misura;</li>
<li>la maniglia rotonda sopra una forma che la <b>ruota</b> (l'angolo si vede mentre sposti il
mouse; Shift: passi di 15&deg;).</li>
</ul>
<p><b>Ridimensionamento:</b> una sola annotazione selezionata mostra le sue maniglie (gli angoli e
i lati di un rettangolo, le estremità di una linea); le forme e le immagini del disegno mostrano
maniglie intorno a sé; più elementi (o annotazioni insieme a oggetti del disegno) mostrano un
unico riquadro con maniglie intorno a tutti. Fai clic su una maniglia e diventa <b>attiva</b>:
segue il puntatore; fai di nuovo clic dove deve andare. L'intera modifica si annulla con un solo
Ctrl+Z. Il testo del disegno si sposta soltanto.</p>
<p>Preferenze &gt; Mouse attiva o disattiva ciascuna di queste funzioni (vedi
<a href="#preferences">Preferenze</a>).</p>
<p class="tip">Un angolo mantiene le proporzioni. Tieni premuto Shift mentre lo sposti e al secondo
clic per ridimensionare liberamente (Shift al primo clic toglie invece un elemento dalla
selezione).</p>
<h3 id="cad-commands">Usare i comandi CAD</h3>
<p class="where">Scheda CAD &gt; Modifica; menu CAD; la riga di comando</p>
<ol>
<li>Seleziona ciò che vuoi cambiare.</li>
<li>Avvia il comando.</li>
<li>Rispondi alle sue richieste nella riga di comando: fai clic su punti della pagina, digita un
valore e premi Invio, oppure fai clic su un pulsante lì.</li>
</ol>
<p>Come in AutoCAD, puoi anche avviare prima il comando: se non c'è nulla di selezionato, ti
chiede di <b>selezionare gli oggetti</b> (clic, riquadri, lazi come sopra), e <b>Invio</b> (o un
clic destro) prosegue con ciò che hai selezionato.</p>
<ul>
<li>I punti su cui fai clic si agganciano alle estremità delle linee e agli angoli come gli
strumenti di disegno; tieni premuto Alt per non agganciare.</li>
<li>Tieni premuto <b>Maiusc</b> o <b>Ctrl</b> mentre fai clic su un punto per tenerlo esattamente
in orizzontale o in verticale rispetto al punto precedente, così come è mostrata la pagina (come
l'Orto di AutoCAD): una linea di specchiatura orizzontale o verticale, uno spostamento o una copia
in una sola direzione. Un punto agganciato a un oggetto mantiene l'altra coordinata di
quell'oggetto, così puoi ancora allinearlo.</li>
<li>Esc (o Annulla) interrompe un comando; il clic destro equivale a Invio.</li>
<li>Ogni modifica si annulla con un solo Ctrl+Z.</li>
</ul>
<h3 id="cad-tab">La scheda CAD</h3>
<p class="where">Compare solo in modalità CAD, con il menu CAD</p>
<p>Perché la modalità CAD non richieda altre schede per il lavoro di tutti i giorni, la scheda CAD
contiene anche gli strumenti più usati accanto ai suoi comandi (restano anche nelle loro schede).
Gli strumenti simili condividono un pulsante, come nella barra multifunzione di AutoCAD: fai clic
sul pulsante per lo strumento che mostra, o sulla freccia accanto per sceglierne un altro; il
pulsante mostra poi l'ultimo usato (o lo strumento attivo).</p>
<ul>
<li><b>Seleziona</b>: Seleziona e Modifica oggetti.</li>
<li><b>Modifica</b>: Sposta, Copia, Ruota, Scala, Specchia, Elimina, Serie e Taglia; Allinea è
sotto la freccia all'estremità destra del gruppo.</li>
<li><b>Annotazioni</b>: Rettangolo (freccia: Nuvola, Poligono, Maschera), Cerchio (freccia:
Arco), Linea (freccia: Polilinea, Curva, Penna), Freccia, Casella di testo (freccia: Richiamo),
Timbro (freccia: Immagine, Legenda). In modalità CAD le loro scorciatoie di una lettera scrivono
nella riga di comando.</li>
<li><b>Misure</b>: Lunghezza (freccia: Quota, Lunghezza polilinea, Area, Angolo, Raggio,
Perimetro, Ritaglio, Trova simili, Volume, Conteggio, Spazio, Calibra metro a nastro), e sotto
Aggancia agli oggetti, Aggancia alla griglia e Aggancia alla pagina come icone (come nella barra
di stato di AutoCAD; passa il puntatore su un'icona per vederne il nome).</li>
<li><b>Modifica</b>: Cancella contenuto; Porta in primo piano (freccia: Porta avanti, Porta
indietro, Porta in fondo); Allinea a sinistra (freccia: gli altri allineamenti, Distribuisci
orizzontalmente e Distribuisci verticalmente); Modifica testo, che cambia le parole già presenti
nella pagina, e un clic su un punto vuoto scrive nuovo testo nella pagina.</li>
</ul>
<p class="tip">Preferenze &gt; Mouse &gt; Opzioni CAD &gt; <b>Mostra la scheda CAD (Sposta, Copia,
Ruota...)</b> nasconde o mostra la scheda.</p>
<h3 id="cad-line">La riga di comando</h3>
<p class="where">Lungo il bordo inferiore della finestra, in modalità CAD</p>
<ol>
<li>Inizia semplicemente a digitare sopra il disegno; non serve fare prima clic nella riga.</li>
<li>Premi <b>Invio</b>. Spazio digita solo uno spazio, come in "adatta alla pagina".</li>
</ol>
<p>Funziona come quella di AutoCAD. Digita il nome breve di AutoCAD di un comando CAD, oppure
l'inizio del suo nome (MOV, COP, ROT, TRI...):</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Digita</th><th>Comando</th></tr>
<tr><td>M</td><td>Sposta</td></tr>
<tr><td>CO o CP</td><td>Copia</td></tr>
<tr><td>RO</td><td>Ruota</td></tr>
<tr><td>SC</td><td>Scala</td></tr>
<tr><td>MI</td><td>Specchia</td></tr>
<tr><td>E, ERASE o DEL</td><td>Elimina</td></tr>
<tr><td>AL</td><td>Allinea</td></tr>
<tr><td>AR</td><td>Serie</td></tr>
<tr><td>TR</td><td>Taglia</td></tr>
</table>
<p><b>Qualsiasi altro comando</b> con il suo nome, come lo trova la tavolozza dei comandi
(Ctrl+Shift+P): "rett", "nuvola", "adatta alla pagina", "salva con nome"...</p>
<ul>
<li>Dalla seconda lettera, sopra la riga compare un elenco dei comandi il cui nome, o una delle
sue parole, inizia con ciò che hai digitato ("ru" elenca Ruota e Ruota pagina a sinistra e a
destra), con i nomi brevi dei comandi CAD e il menu e la scorciatoia di ogni comando. Si accorcia
a ogni lettera che digiti.</li>
<li>Prima vengono i comandi CAD; poi i comandi il cui nome inizia con ciò che hai digitato, prima
di quelli in cui lo fa una parola successiva, prima quelli eseguiti di recente. I comandi che ora
non si possono usare non compaiono.</li>
<li>Scegline uno con il mouse, oppure con Freccia su e Freccia giù e Invio.</li>
<li>Invio su una riga vuota ripete l'ultimo comando.</li>
</ul>
<p><b>Viene eseguita solo una corrispondenza sicura</b>: il nome intero del comando, oppure almeno
tre lettere che iniziano il nome (o una delle sue parole) di quel solo comando e di nessun altro.
Accenti e maiuscole non contano. Qualsiasi altro testo non esegue nulla: la barra di stato indica
<b>Comando sconosciuto</b> (o che corrispondono più comandi) e la riga mantiene ciò che hai
digitato, per correggerlo o per scegliere un comando dall'elenco con Freccia su e Freccia giù e
Invio. Un'impostazione attivata o disattivata digitandone il nome indica se ora è attiva o
disattivata.</p>
<p class="tip">I comandi che chiudono la finestra o tolgono qualcosa dal documento (Esci, Chiudi
scheda, Elimina pagine, Rimuovi filigrane...) vengono eseguiti solo se digitati per intero, così
un EX digitato per sbaglio non chiude mai il programma.</p>
<h3 id="cad-values">Digitare valori e risposte</h3>
<p>Mentre un comando è in corso, la riga indica cosa fare dopo e accetta ciò che digiti:</p>
<ul>
<li>un angolo o un fattore di scala, poi Invio;</li>
<li>una scelta: bastano le prime lettere del nome di un pulsante (M per Mantienili, E per
Eliminali);</li>
<li>la risposta a una domanda («eliminare gli originali?» di Specchia, «scalarlo?» di Allinea):
<b>Sì</b> o <b>No</b>, o solo S o N (anche Y, come in AutoCAD); Invio da solo è No.</li>
</ul>
<p>Esc cancella ciò che hai digitato; se non hai digitato nulla, annulla il comando. Senza alcun
comando in corso, Esc elimina anche un grip o una forma che hai iniziato, oppure un riquadro che
hai iniziato e la selezione.</p>
<p>La riga accetta un valore anche senza alcun comando in corso:</p>
<ul>
<li>mentre disegni un cerchio (dopo aver fatto clic sul centro), digita il raggio e premi
Invio;</li>
<li>mentre la selezione segue il puntatore (sollevata con un clic), digita di quanto si
sposta.</li>
</ul>
<h3 id="cad-letters">Scorciatoie di una lettera in modalità CAD</h3>
<p class="where">Preferenze &gt; Mouse &gt; Opzioni CAD</p>
<p>In modalità CAD le scorciatoie degli strumenti di una lettera (V per Seleziona, H per Mano...)
scrivono invece nella riga di comando, e per gli strumenti basta digitarne il nome ("mano",
"seleziona").</p>
<ul>
<li>Le scorciatoie Shift+lettera (Shift+M Lunghezza, Shift+A Area...) funzionano ancora finché
non hai digitato nulla.</li>
<li>Le scorciatoie con Ctrl e Alt (Ctrl+S, Ctrl+Z...) funzionano come sempre.</li>
<li>Invio termina ancora un poligono o un'area in corso di disegno, e Spazio e Invio compilano
ancora il campo modulo raggiunto con Tab.</li>
</ul>
<p>Per mantenerle come scorciatoie degli strumenti, disattiva <b>Le lettere digitate sul disegno
vanno alla riga di comando</b>; poi fai clic nella riga di comando per digitare un comando.</p>
<h3 id="cad-17">Sposta</h3>
<p class="where">CAD &gt; Sposta; scheda CAD &gt; Modifica; riga di comando: M</p>
<ol>
<li>Fai clic sul punto base.</li>
<li>Fai clic su dove va, in questa pagina o in un'altra.</li>
</ol>
<p>Su un'altra pagina la selezione (le linee, le immagini e il testo del disegno, insieme alle
annotazioni) va lì, alla stessa distanza dal punto cliccato lì che aveva dal punto base, come sono
mostrate le pagine (anche su una pagina ruotata diversamente). I contorni seguono il puntatore
sull'altra pagina, e lì i clic si agganciano alle linee di quella pagina. Un solo Ctrl+Z la
riporta sulla sua pagina.</p>
<h3 id="cad-18">Copia</h3>
<p class="where">CAD &gt; Copia; scheda CAD &gt; Modifica; riga di comando: CO o CP</p>
<ol>
<li>Fai clic sul punto base.</li>
<li>Fai clic su dove va ogni copia, quante ne vuoi, in questa pagina o in altre (come
Sposta).</li>
<li>Premi Invio o Esc, oppure fai clic su <b>Fatto</b>, per terminare.</li>
</ol>
<h3 id="cad-19">Ruota</h3>
<p class="where">CAD &gt; Ruota; scheda CAD &gt; Modifica; riga di comando: RO</p>
<ol>
<li>Fai clic sul punto base.</li>
<li>Digita l'angolo in gradi e premi Invio, oppure fai clic su un punto: la selezione ruota in
modo che l'"est" punti lì.</li>
</ol>
<p>Gli angoli vanno in senso antiorario; -90 ruota in senso orario.</p>
<h3 id="cad-20">Scala</h3>
<p class="where">CAD &gt; Scala; scheda CAD &gt; Modifica; riga di comando: SC</p>
<ol>
<li>Fai clic sul punto base.</li>
<li>Digita il fattore e premi Invio, oppure fai clic su un punto a una distanza nota, poi sul
punto alla distanza che deve diventare.</li>
</ol>
<p>2 è il doppio, 0.5 la metà; il fattore va da 0.001 a 1000.</p>
<h3 id="cad-21">Specchia</h3>
<p class="where">CAD &gt; Specchia; scheda CAD &gt; Modifica; riga di comando: MI</p>
<ol>
<li>Fai clic su due punti della linea di specchiatura.</li>
<li>Scegli <b>Mantienili</b> (una copia specchiata; digita N o No, o premi Invio) o
<b>Eliminali</b> (gli originali vengono sostituiti; digita S o Sì).</li>
</ol>
<h3 id="cad-22">Elimina</h3>
<p class="where">CAD &gt; Elimina; scheda CAD &gt; Modifica; riga di comando: E, ERASE o DEL</p>
<p>Elimina la selezione.</p>
<h3 id="cad-23">Allinea</h3>
<p class="where">CAD &gt; Allinea; scheda CAD &gt; Modifica, sotto la freccia; riga di comando:
AL</p>
<ol>
<li>Fai clic su un punto della selezione, poi su dove va.</li>
<li>Fai clic su un secondo punto, poi su dove va.</li>
<li>Scegli <b>Scala</b> (così coincidono anche i secondi punti; S o Sì) o <b>Non scalare</b> (N,
No o Invio).</li>
</ol>
<h3 id="cad-24">Serie</h3>
<p class="where">CAD &gt; Serie; scheda CAD &gt; Modifica; riga di comando: AR</p>
<ol>
<li>Scegli le righe e le colonne (fino a 50 ciascuna).</li>
<li>Fai clic sul punto base.</li>
<li>Fai clic su dove va la copia della colonna successiva (con più di una colonna) e su dove va la
copia della riga successiva (con più di una riga). Conta anche la direzione.</li>
</ol>
<p>Una serie che creerebbe più di 20.000 oggetti chiede prima conferma (un gruppo conta tutti gli
oggetti che disegna), e così anche una che creerebbe più di 1.000 annotazioni.</p>
<p>Una serie grande (più di 20 copie di una selezione ampia) viene creata come i programmi CAD
creano i blocchi: la selezione entra nel file una volta sola, come gruppo di disegno, e ogni copia
colloca quel gruppo, così l'operazione è rapida e il file resta piccolo. In Modifica oggetti
ognuna di queste copie è un gruppo; Separa ne scompone una. Questo avviene solo per linee, forme e
immagini semplici che hanno tutte lo stesso ritaglio e stanno nello stesso livello, dove il
risultato è identico a copiare ogni oggetto; tutto il resto (gruppi, oggetti in livelli diversi)
viene copiato oggetto per oggetto, il che richiede più tempo.</p>
<p>Le copie di una selezione di questo tipo (Copia, la copia di Specchia e serie di qualsiasi
dimensione) vengono disegnate insieme sopra gli originali, come i programmi CAD disegnano i nuovi
oggetti; una selezione distribuita su livelli o ritagli diversi tiene ogni copia subito sopra il
suo originale.</p>
<h3 id="cad-25">Taglia</h3>
<p class="where">CAD &gt; Taglia; scheda CAD &gt; Modifica; riga di comando: TR</p>
<ol>
<li>Scegli i <b>bordi di taglio</b>, come in AutoCAD: le linee selezionate prima di TR, o quelle
che selezioni quando te lo chiede, poi Invio (Invio senza selezione: tagliano tutte le
linee).</li>
<li>Fai clic sulla parte di una linea da eliminare: viene tagliata fino ai bordi di taglio più
vicini che la attraversano su ciascun lato (o fino alla sua estremità, se nessuno la attraversa da
quel lato).</li>
<li>Fai clic più volte; Invio, Esc o <b>Fatto</b> termina il comando.</li>
</ol>
<ul>
<li>Senza bordi di taglio scelti, una linea che nessun'altra attraversa sparisce del tutto; con
bordi di taglio scelti, una linea che non ne attraversa nessuno resta (e il programma lo
segnala).</li>
<li>Il clic prende la linea più vicina e non si aggancia; un clic proprio dove le linee si
incrociano viene invece segnalato (fai clic un po' di lato).</li>
<li>Ogni taglio si annulla con un Ctrl+Z.</li>
</ul>
<p><b>Cosa taglia:</b></p>
<ul>
<li>Le linee e le curve del disegno stesso: una curva tagliata resta una curva, tagliata
esattamente dove le linee la incrociano.</li>
<li>Le linee che un disegno rappresenta come sottili barre piene (come alcuni programmi CAD
scrivono ogni linea): le parti rimaste sono barre spesse come prima.</li>
<li>Le annotazioni linea, freccia, polilinea, penna, arco e curva: ciò che resta di un arco è un
arco dello stesso cerchio, di una curva (una linea piegata) la stessa curva, e una freccia
mantiene la punta sulla parte all'estremità (le altre parti diventano linee semplici).</li>
<li>I cerchi e le ellissi, dove le linee li incrociano: ciò che resta di un cerchio è un arco, di
un'ellisse una polilinea che la segue. Se meno di due linee lo incrociano, sparisce del tutto,
come in AutoCAD.</li>
</ul>
<p><b>Rettangoli, poligoni e nuvole</b> vengono tagliati anche loro, e i loro angoli fanno da
taglio come le linee che li attraversano. Un clic su un lato di un rettangolo o di una nuvola
isolati toglie quel lato da angolo ad angolo, e un altro clic ne toglie un altro. Ciò che resta è
un'unica annotazione aperta che inizia e finisce in corrispondenza dell'apertura: un rettangolo o
un poligono diventa una polilinea (stesso colore, spessore e opacità; i suoi angoli continuano a
fare da taglio), e una nuvola resta una nuvola, con i lati rimanenti identici a prima (si sposta,
ruota, specchia, cambia stile e si taglia come qualsiasi annotazione; gli altri lettori PDF la
mostrano come disegnata). Un'ellisse a nuvola viene tagliata solo dove le linee la incrociano. Un
clic proprio su un angolo viene invece segnalato (fai clic sul lato, un po' lontano
dall'angolo).</p>
<p class="tip">Le forme piene (anche una Maschera, ma non le barre sottili descritte sopra) e le
immagini non vengono tagliate.</p>
<h3 id="cad-big">Disegni grandi</h3>
<p>In un disegno grande, la modalità CAD legge in background le linee della pagina mentre non stai
facendo nulla, un po' alla volta così la finestra risponde sempre, quindi il primo riquadro, lazo
o comando parte subito. Mentre un comando lavora, il puntatore mostra il cursore di attesa.</p>
<h3 id="cad-limits">Cosa non fanno i comandi</h3>
<ul>
<li>Il testo del disegno si sposta (Sposta) e si copia (Copia, Serie: come testo della pagina,
ogni parola nel suo stile, come lo copia Modifica oggetti), ma ruotarlo, scalarlo o specchiarlo lo
lascia dov'è, e il programma lo segnala (si cambia con Modifica testo).</li>
<li>Il testo della pagina non può andare oltre il bordo della pagina, né le sue immagini e forme
uscirne del tutto (le annotazioni sì).</li>
<li>Le evidenziazioni e le altre annotazioni di testo restano sulle loro parole, quindi si
possono solo spostare e copiare.</li>
<li>Un'immagine o un timbro specchiati continuano a leggersi nel verso giusto.</li>
<li>Le caselle di testo ruotano di un quarto di giro alla volta.</li>
</ul>


<h2 id="select">Selezionare e modificare le annotazioni</h2>
<p class="intro">Scegli le annotazioni per spostarle, ridimensionarle, cambiarne lo stile o
eliminarle, e seleziona il testo per copiarlo. Lo strumento Mano serve solo a guardare.</p>
<h3 id="select-0">Strumento Seleziona (V)</h3>
<p class="shortcut">V</p>
<p class="where">Strumenti &gt; Seleziona; scheda CAD &gt; Seleziona</p>
<ol>
<li>Scegli <b>Seleziona</b>.</li>
<li>Fai clic su un'annotazione per selezionarla.</li>
<li>Trascinala per spostarla, trascina una maniglia quadrata per ridimensionarla o cambiane
l'aspetto nel pannello Proprietà.</li>
</ol>
<p>Trascina sul testo per selezionarlo, anche attraverso lo spazio tra le pagine: resta evidenziato
(vedi <a href="#clipboard">Copiare, tagliare e incollare</a>).</p>
<p>Il suo puntatore è la freccia, e il cursore di testo sopra il testo che un trascinamento
seleziona. Nella modalità del mouse CAD il puntatore resta la croce o la freccia: lì il cursore di
testo compare solo con gli strumenti che lavorano sul testo (Modifica testo, Evidenzia e le altre
annotazioni di testo, Oscura) e nella casella in cui scrivi.</p>
<p>Nella modalità del mouse <b>CAD</b>, invece, Seleziona funziona come in AutoCAD: finestre blu e
riquadri di intersezione verdi, un lazo, clic che aggiungono alla selezione, Shift per togliere,
Esc per annullare la selezione, e il trascinamento non sposta nulla (vedi
<a href="#cad">Modalità CAD</a>).</p>
<h3 id="select-tools">Selezionare con uno strumento di disegno</h3>
<p>Con uno strumento di disegno attivo (rettangolo, linea, richiamo...), anche un clic su
un'annotazione esistente la seleziona, così non devi tornare alla freccia. Due eccezioni:</p>
<ul>
<li>in modalità CAD, dove uno strumento di disegno disegna sempre;</li>
<li>con la Penna, che disegna sempre: la scrittura a mano incrocia i propri tratti. Prendi un
tratto con Seleziona.</li>
</ul>
<h3 id="select-hand">Lo strumento Mano</h3>
<p class="shortcut">H</p>
<p class="where">Strumenti &gt; Mano; lo strumento proprio della modalità del mouse Mano</p>
<p>Lo <b>strumento Mano</b> non seleziona: serve solo a guardare, come un lettore.</p>
<ul>
<li>Il suo puntatore è sempre una mano: la mano chiusa mentre sposta la pagina, una mano che indica
sopra un collegamento.</li>
<li>Un trascinamento in qualsiasi punto sposta la pagina. Non seleziona mai testo, annotazioni o
oggetti.</li>
<li>Un doppio clic non modifica nulla (si apre un file allegato alla pagina).</li>
<li>Il suo menu del clic destro ha Indietro, Avanti, Copia (ciò che è già selezionato) e
Seleziona.</li>
<li>Un clic su un collegamento lo segue, anche su un'annotazione sopra un collegamento proprio del
PDF (un'evidenziazione su una voce di un sommario). Un clic su un campo di un modulo lo
compila.</li>
</ul>
<p>Nella modalità del mouse Standard non c'è la Mano: sceglierla dà Seleziona.</p>
<p class="tip">Un'annotazione trasformata in collegamento apre il suo collegamento con Ctrl+clic con
qualsiasi altro strumento (un clic semplice con Seleziona la seleziona). Un'annotazione su un
collegamento già presente nel PDF si seleziona con Seleziona: fai clic sul collegamento accanto
all'annotazione per aprirlo.</p>
<h3 id="select-2">Contorni e riempimenti</h3>
<p>Un rettangolo, un'ellisse, una nuvola, un poligono o una misura di area senza riempimento si
prende dal contorno (entro pochi pixel a qualsiasi zoom, o dall'etichetta di un'area), come in
Bluebeam. Uno pieno si prende in qualsiasi punto al suo interno.</p>
<p class="tip">Così, con uno strumento di disegno o di misura, premendo all'interno di una stanza
delimitata da un'Area o da una nuvola disegni lì (una Lunghezza attraverso la stanza, un
Conteggio, un'altra nuvola) invece di spostare il contorno.</p>
<h3 id="select-3">Più annotazioni</h3>
<ol>
<li>Fai Ctrl+clic su ciascuna, oppure trascina un riquadro partendo da uno spazio vuoto con lo
strumento Seleziona (Ctrl+trascinamento disegna sempre un riquadro di selezione).</li>
<li>Trascina una qualsiasi annotazione selezionata per spostarle tutte. Canc le rimuove tutte, e
le modifiche in Proprietà si applicano a tutte.</li>
</ol>
<p>Ctrl+clic su un'annotazione trasformata in collegamento apre il collegamento: per quella,
trascina invece un riquadro intorno.</p>
<p><b>Su più pagine:</b> ciò che è selezionato in una pagina resta selezionato (con un contorno blu
tratteggiato) mentre aggiungi alla selezione in un'altra.</p>
<ul>
<li>Canc elimina tutto in un solo passaggio (un Annulla riporta tutto).</li>
<li>Gli altri comandi (spostare, i tasti freccia, Copia, Proprietà...) lavorano su ciò che è
selezionato nella pagina in cui ti trovi.</li>
<li>Un clic normale ricomincia da capo.</li>
</ul>
<h3 id="select-4">Elimina</h3>
<p class="shortcut">Canc, Backspace</p>
<p>Premi Canc o Backspace, scegli <b>Modifica &gt; Elimina l'annotazione selezionata</b>, oppure
fai clic destro sull'annotazione &gt; <b>Elimina</b>.</p>
<ul>
<li>L'eliminazione di un'annotazione con risposte chiede prima conferma, e porta via con sé le
risposte e gli stati (un solo Ctrl+Z li ripristina tutti).</li>
<li>Se fai clic destro su un testo evidenziato che è selezionato, il menu offre <b>Elimina
evidenziazione</b>.</li>
<li>Nell'Elenco annotazioni (F7), fai clic destro su una riga per <b>Elimina</b>, oppure premi
Canc.</li>
</ul>
<h3 id="select-text">Modificare il testo di un commento</h3>
<p>Fai doppio clic sull'annotazione, oppure clic destro &gt; <b>Modifica testo...</b>.
Nell'Elenco annotazioni (F7), fai doppio clic su una riga per modificarne il testo, oppure clic
destro sulla riga &gt; <b>Modifica testo...</b> (quando il testo è modificabile).</p>
<p>Misure, timbri, legende e segnaposto di firma mostrano un testo generato da ciò che sono, quindi
non offrono Modifica testo: per commentarli aggiungi una nota o una casella di testo.</p>
<p class="tip">Fai doppio clic su un timbro compilabile per cambiarne i valori.</p>
<h3 id="select-5">Spostare con i tasti freccia</h3>
<p>Con annotazioni selezionate (o immagini e forme selezionate con Modifica oggetti), ogni
pressione di un tasto freccia le sposta:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasti</th><th>Sposta la selezione</th></tr>
<tr><td>Tasto freccia</td><td>1 pt</td></tr>
<tr><td>Shift+freccia</td><td>10 pt</td></tr>
<tr><td>Ctrl+freccia</td><td>0,1 pt, per le regolazioni fini</td></tr>
</table>
<ul>
<li>Una serie di pressioni si annulla con un solo Ctrl+Z.</li>
<li>Le annotazioni legate al testo (evidenziazioni, sottolineature, barrature) restano con il loro
testo.</li>
<li>Senza nulla di selezionato, le frecce sinistra e destra girano pagina come al solito.</li>
</ul>
<h3 id="select-6">Esc</h3>
<p class="shortcut">Esc</p>
<p>Esc annulla la selezione. Senza nulla di selezionato, rilascia lo strumento scelto (un timbro,
una forma, una misura, Ritaglia...) e torna al tuo strumento predefinito:</p>
<ul>
<li>la Mano nella modalità del mouse Mano;</li>
<li>Seleziona nella modalità Standard;</li>
<li>Modifica oggetti nella modalità CAD.</li>
</ul>
<p>Funziona anche subito dopo che una finestra di dialogo o un clic sulla barra degli strumenti ha
preso il focus della tastiera.</p>


<h2 id="clipboard">Copiare, tagliare e incollare</h2>
<p class="intro">Copia, taglia e incolla testo, annotazioni, il testo, le immagini e le forme della
pagina stessa, e pagine intere, nello stesso documento o in un altro documento aperto.</p>
<h3 id="clipboard-keys">I tasti</h3>
<p class="where">menu Modifica; il menu contestuale</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasti</th><th>Comando</th></tr>
<tr><td>Ctrl+C</td><td><b>Modifica &gt; Copia</b></td></tr>
<tr><td>Ctrl+X</td><td><b>Modifica &gt; Taglia</b></td></tr>
<tr><td>Ctrl+V</td><td><b>Modifica &gt; Incolla</b>, dove si trova il mouse</td></tr>
<tr><td>Ctrl+D</td><td><b>Modifica &gt; Duplica</b></td></tr>
<tr><td>Ctrl+A</td><td><b>Modifica &gt; Seleziona tutto il testo</b></td></tr>
</table>
<p>Agiscono su ciò che è selezionato: testo, annotazioni, il testo e il disegno della pagina
stessa, o le pagine dopo un clic sull'elenco delle pagine.</p>
<h3 id="clipboard-0">Testo</h3>
<ol>
<li>Con lo strumento Seleziona, trascina sul testo. La selezione resta evidenziata. Il
trascinamento può superare lo spazio tra una pagina e l'altra, e include le pagine
intermedie.</li>
<li>Scegli <b>Copia</b> (Ctrl+C) o <b>Taglia</b> (Ctrl+X).</li>
</ol>
<ul>
<li><b>Fai doppio clic</b> su una parola per selezionarla e fai clic una <b>terza volta</b> per
selezionarne l'intera riga.</li>
<li><b>Seleziona tutto il testo</b> (Ctrl+A) seleziona tutto il testo della pagina.</li>
<li>Esc o un clic altrove annulla la selezione.</li>
</ul>
<p>Copia mette il testo negli appunti, con una riga vuota tra una pagina e l'altra. Taglia toglie
anche quelle lettere dalla pagina (Annulla le riporta); le righe sopra e sotto mantengono le loro,
anche nel testo molto compatto.</p>
<p class="tip">In una pagina con segni di oscuramento non ancora applicati, Taglia lascia il testo
dov'è (tagliare applicherebbe i segni): prima applicali o rimuovili.</p>
<h3 id="clipboard-1">Menu contestuale</h3>
<p>Fai clic con il tasto destro sulla pagina per <b>Taglia</b>, <b>Copia</b>, <b>Incolla</b>,
<b>Elimina</b> (per le annotazioni selezionate) e <b>Seleziona tutto il testo</b>. Il clic con il
tasto destro su un'annotazione prima la seleziona.</p>
<p>Con del testo selezionato, offre anche <b>Evidenzia</b>, <b>Sottolinea</b>, <b>Barrato</b>,
<b>Commenta il testo...</b> e <b>Segna per l'oscuramento</b> per quel testo.</p>
<h3 id="clipboard-2">Annotazioni</h3>
<ol>
<li>Seleziona una o più annotazioni.</li>
<li>Scegli <b>Copia</b> o <b>Taglia</b>.</li>
<li>Punta il mouse dove vanno, su qualsiasi pagina o in un altro documento aperto, e scegli
<b>Incolla</b> (Ctrl+V).</li>
</ol>
<ul>
<li>Se le incolli su una pagina girata in un altro verso (una pagina ruotata), vengono girate per
apparire come erano dove le hai copiate; una casella di testo resta comunque dritta.</li>
<li>Un'annotazione tagliata e incollata mantiene le sue risposte e i suoi stati di revisione (con
autori e date); una copia viene incollata senza.</li>
</ul>
<h3 id="clipboard-3">Duplica</h3>
<p class="shortcut">Ctrl+D</p>
<p class="where">Modifica &gt; Duplica</p>
<p>Le copie delle annotazioni selezionate compaiono leggermente spostate, selezionate così puoi
trascinarle al loro posto.</p>
<ul>
<li>Nell'elenco delle pagine, Ctrl+D duplica le pagine selezionate.</li>
<li>Con lo strumento Modifica oggetti, duplica il testo, le immagini e le forme selezionati della
pagina.</li>
</ul>
<h3 id="clipboard-4">Il testo della pagina</h3>
<p class="where">strumento Modifica oggetti o Modifica testo</p>
<ol>
<li>Seleziona il testo (un clic).</li>
<li>Usa <b>Copia</b> (Ctrl+C), <b>Taglia</b> (Ctrl+X) o <b>Duplica</b> (Ctrl+D), con i tasti, dal
menu Modifica o dal menu contestuale.</li>
<li>Punta il mouse dove va, su qualsiasi pagina o in un altro documento aperto, e usa
<b>Incolla</b> (Ctrl+V).</li>
</ol>
<p>Incolla lo scrive nella pagina come il testo nuovo scritto con Modifica testo: con il suo
carattere (incorporato insieme al testo, così appare uguale anche se l'altro documento non lo ha),
la dimensione, il colore, il grassetto, il corsivo, il sottolineato e il barrato, la larghezza a
cui va a capo e le sue interruzioni di riga. Ogni parte incollata diventa poi un unico blocco per
Modifica testo (vedi <a href="#edittext-2">Modifica il testo che hai aggiunto</a>).</p>
<ul>
<li>Gli altri programmi ricevono solo le parole.</li>
<li>Viene copiato anche il testo del PDF non aggiunto qui: il testo continuo va ancora a capo alla
sua larghezza, le altre righe mantengono le loro interruzioni di riga, allineate a sinistra.</li>
<li>Ctrl+Z annulla un incollaggio, un taglio o una duplicazione in un solo passaggio.</li>
</ul>
<h3 id="clipboard-5">Le immagini e le forme della pagina</h3>
<p class="where">strumento Modifica oggetti, o la selezione della modalità mouse CAD</p>
<ol>
<li>Selezionale, anche insieme al testo se vuoi.</li>
<li>Usa <b>Copia</b> (Ctrl+C) o <b>Taglia</b> (Ctrl+X).</li>
<li>Punta il mouse dove vanno e usa <b>Incolla</b> (Ctrl+V): il loro angolo in alto a sinistra va
in quel punto, su qualsiasi pagina, su una pagina girata in un altro verso o in un altro documento
aperto.</li>
</ol>
<p>Appaiono esattamente come erano: colori, spessori e tratteggi delle linee, trasparenza, immagini
con le loro maschere di trasparenza, motivi e un contorno di ritaglio che appartiene a loro (una
striscia d'immagine nella propria finestra, come le scrive "Print to PDF") o sotto cui erano
disegnate.</p>
<p>Tornano a essere contenuto della pagina, quindi Modifica oggetti le seleziona, sposta, copia ed
elimina come prima (un gruppo resta un gruppo).</p>
<ul>
<li>Nello stesso documento, un'immagine viene memorizzata una sola volta, per quante volte la
incolli, e il contenuto incollato resta nel suo livello.</li>
<li>In un altro documento, ogni immagine viene copiata una sola volta (se la incolli di nuovo
viene riutilizzata) e lì il contenuto non è su alcun livello (l'altro documento non ha quel
livello: mettilo su uno con il pannello Livelli, se serve).</li>
<li>In modalità CAD, vengono incollate anche le annotazioni selezionate insieme.</li>
<li>Gli altri programmi ricevono un'immagine di ciò che è stato copiato (non per un disegno
grande, che richiederebbe troppo tempo).</li>
<li>Ctrl+Z annulla un incollaggio o un taglio in un solo passaggio.</li>
</ul>
<h3 id="clipboard-6">Immagini e testo da altri programmi</h3>
<p><b>Incolla</b> (Ctrl+V) mette un'immagine copiata (ad esempio una schermata) come annotazione
immagine, o il testo copiato come casella di testo, dove si trova il mouse.</p>
<p>Con lo strumento Modifica oggetti, il testo copiato va invece nella pagina stessa, con il
carattere, la dimensione e il colore di Modifica testo per il testo nuovo.</p>
<h3 id="clipboard-7">Colori del disegno e del testo propri della pagina</h3>
<p class="where">strumento Modifica oggetti, o la selezione della modalità del mouse CAD; clic
destro</p>
<ol>
<li>Seleziona forme o testo.</li>
<li>Fai clic con il tasto destro e scegli <b>Colore linea...</b> (il contorno delle forme
selezionate), <b>Colore riempimento...</b> (l'interno delle forme piene) o <b>Colore
testo...</b> (il testo selezionato; ogni parola mantiene carattere, dimensione, grassetto e
corsivo).</li>
</ol>
<ul>
<li>Ognuno è un solo passo per tutto ciò che è selezionato (Ctrl+Z lo annulla), e la selezione
resta.</li>
<li>Un comando è disattivato quando nulla di ciò che è selezionato lo ha (Colore riempimento per
linee senza riempimento, Colore testo senza testo).</li>
<li>Viene proposto per primo l'ultimo colore scelto per ciascuno.</li>
<li>Le immagini e i gruppi mantengono i loro colori (prima Separa per colorare le forme di un
gruppo).</li>
</ul>
<p class="tip">Per colorare solo alcune parole di una riga, usa Modifica testo e Colore testo in
Proprietà.</p>
<h3 id="clipboard-8">Pagine</h3>
<p class="where">menu Pagine; clic destro su una pagina selezionata nell'elenco delle pagine</p>
<ol>
<li>Sblocca l'elenco delle pagine (pulsante con il lucchetto sopra le miniature).</li>
<li>Seleziona le miniature: Ctrl+clic aggiunge o toglie una pagina, Shift+clic seleziona una serie
di pagine.</li>
<li>Fai clic con il tasto destro su una qualsiasi delle pagine selezionate (l'intera selezione
resta selezionata) o usa il menu Pagine: <b>Copia pagine</b>, <b>Taglia pagine</b>, <b>Incolla
pagine dopo quelle selezionate</b>, <b>Duplica pagine</b> ed <b>Elimina pagine</b>.</li>
</ol>
<p>Dopo un clic sull'elenco delle pagine, Ctrl+C, Ctrl+X, Ctrl+V e Ctrl+A agiscono sulle pagine, e
Canc (o Backspace) elimina le pagine selezionate, dopo aver chiesto conferma. Puoi incollare le
pagine anche in un altro documento aperto.</p>
<p>I collegamenti delle pagine copiate le seguono: un collegamento a un'altra pagina copiata porta
alla sua copia, e un collegamento a una pagina non copiata funziona ancora in un duplicato o in un
incollaggio nello stesso documento (in un altro documento viene omesso).</p>


<h2 id="markup">Annotazioni di testo e commenti</h2>
<p class="intro">Segna il testo di una pagina e lascia commenti. Sono annotazioni: chiunque può
vederle, spostarle o rispondere in qualsiasi visualizzatore PDF, finché non vengono appiattite
nella pagina.</p>
<p align="center"><img src="kz:page/markup"><br><span class="cap">Evidenziazione,
sottolineatura, barratura, una nota adesiva e un richiamo</span></p>
<h3 id="markup-highlight">Evidenzia, Sottolinea e Barrato</h3>
<p class="shortcut">Ctrl+Shift+H, Ctrl+Shift+U, Ctrl+Shift+X</p>
<p class="where">Scheda Home, gruppo Annota testo; scheda Annotazioni; Strumenti &gt; Annotazioni</p>
<ol>
<li>Scegli <b>Evidenzia</b>, <b>Sottolinea</b> o <b>Barrato</b>.</li>
<li>Trascina sul testo. La selezione procede lettera per lettera.</li>
</ol>
<p align="center"><img src="kz:ribbon/Home/Mark up text"></p>
<p class="tip">Nella scheda Home, Evidenzia, Evidenzia area, Sottolinea e Barrato condividono un
pulsante: mostra l'ultimo che hai usato, gli altri sono nella sua freccia.</p>
<h3 id="markup-area">Evidenzia area</h3>
<p class="where">Nella freccia di Evidenzia, nelle schede Home e Annotazioni; Strumenti &gt;
Annotazioni</p>
<ol>
<li>Scegli <b>Evidenzia area</b>.</li>
<li>Trascina un riquadro su ciò che vuoi evidenziare: una pagina scansionata, un disegno, una
tabella, un'immagine.</li>
</ol>
<p>Il suo colore si mescola con ciò che c'è sotto come l'inchiostro di un evidenziatore, quindi
il testo nero resta nero. È un rettangolo senza bordo: spostalo, ridimensionalo, e cambiane colore
o opacità in Proprietà.</p>
<h3 id="markup-comment">Commento</h3>
<p class="shortcut">C</p>
<ol>
<li>Scegli <b>Commento</b>.</li>
<li>Seleziona il testo.</li>
<li>Scrivi il commento.</li>
</ol>
<p>Il testo viene segnato (evidenziazione, sottolineatura, barratura o linea ondulata: scegli in
Proprietà) e il commento compare in una casella accanto.</p>
<p class="tip">Nascondi le caselle con Visualizza &gt; Mostra caselle dei commenti.</p>
<h3 id="markup-note">Nota adesiva</h3>
<p class="shortcut">N</p>
<ol>
<li>Scegli <b>Nota</b>.</li>
<li>Fai clic dove va messa e scrivi.</li>
</ol>
<p class="tip">Commento e Nota condividono un pulsante nelle schede Home e Annotazioni: mostra
l'ultimo che hai usato, l'altro è nella sua freccia.</p>
<h3 id="markup-textbox">Casella di testo</h3>
<p class="shortcut">T</p>
<ol>
<li>Scegli <b>Casella di testo</b>.</li>
<li>Trascina un riquadro, o fai clic.</li>
<li>Scrivi. Ctrl+Invio termina la scrittura.</li>
</ol>
<p>Una casella di testo è un commento (un'annotazione): chiunque può spostarla, modificarla o
eliminarla in qualsiasi visualizzatore PDF finché non viene appiattita. Il suo carattere può
essere Helvetica, Times o Courier (Proprietà &gt; Carattere): sono i caratteri che ogni
visualizzatore PDF possiede, quindi il commento appare uguale ovunque. Le lettere che quei
caratteri non hanno (cinese, giapponese, coreano, arabo, greco, russo...) vengono da caratteri
inclusi nell'app, tutte.</p>
<p>Ogni paragrafo prende la direzione dal proprio testo: uno in arabo, persiano o ebraico si legge
da destra a sinistra ed è allineato a destra, anche nella finestra in cui lo scrivi.</p>
<p><b>Interlinea</b>, in Proprietà, imposta lo spazio da una riga alla successiva in una casella
di testo o in un callout: 1 è singola (il predefinito), 1.5 una e mezza, 2 doppia. Una casella
che segue il suo testo cresce o si riduce con esso.</p>
<p class="tip">Per scrivere testo che fa parte della pagina, fai clic su un punto vuoto con
<b>Modifica testo</b> (vedi <a href="#edittext">Modificare il testo del PDF</a>).</p>
<h3 id="markup-callout">Richiamo</h3>
<p class="shortcut">K</p>
<ol>
<li>Scegli <b>Richiamo</b>.</li>
<li>Premi sul punto che vuoi indicare.</li>
<li>Trascina fino a dove va il testo.</li>
</ol>
<p class="tip">Casella di testo e Richiamo condividono un pulsante nelle schede Home e Annotazioni:
mostra l'ultimo che hai usato, l'altro è nella sua freccia.</p>
<h3 id="markup-leaders">Più linee guida su un richiamo</h3>
<p class="where">Come Add Leader di Bluebeam</p>
<ol>
<li>Seleziona il richiamo.</li>
<li>Fai clic destro dove deve puntare un'altra linea guida e scegli <b>Aggiungi linea
guida</b>.</li>
</ol>
<p>Con clic destro sul suo riquadro, la nuova linea guida punta lontano dal riquadro, dal lato
opposto alla prima. Ogni linea guida arriva al centro del lato più vicino del riquadro e ha la
punta di freccia e la Dimensione punta di freccia della prima; trascina il punto di presa della sua
estremità per farla puntare altrove. <b>Rimuovi linea guida</b> toglie la linea guida aggiunta più
vicina a dove hai fatto clic destro (la prima resta).</p>
<p>Sono disegnate nel richiamo stesso, quindi anche gli altri visualizzatori PDF le mostrano; uno
che ridisegna il richiamo dalle sue impostazioni mostra solo la prima.</p>
<h3 id="markup-fit">Le caselle di testo e i richiami si adattano al testo</h3>
<p>Il riquadro mantiene la larghezza ed è alto quanto il suo testo, che va a capo al suo interno,
quando lo crei, quando cambi il testo o la dimensione del carattere e quando trascini un suo lato
per allargarlo o restringerlo. Trascina il bordo superiore o inferiore (o un angolo) per dargli
un'altezza tua: da quel momento mantiene quel riquadro.</p>
<ul>
<li><b>Adatta riquadro al testo</b> (clic destro) allarga o restringe il riquadro attorno al testo:
alto quanto il testo e stretto quanto la sua riga più lunga (le righe vanno a capo dove andavano),
e fa sì che uno creato prima di questa versione, o con un altro programma, segua il suo testo da
allora in poi.</li>
<li><b>Adatta testo al riquadro</b> (clic destro) fa il contrario: il riquadro resta com'è e il
testo diventa grande quanto ci sta (la dimensione del carattere, al decimo di punto).</li>
</ul>
<p>È la casella <b>Adatta il riquadro al testo</b> in Proprietà, parte dello stile dello strumento
(Imposta come predefinito la conserva), attiva all'inizio.</p>
<h3 id="markup-edit">Modificare il testo di una casella di testo o di un richiamo</h3>
<p>Doppio clic con Seleziona, oppure un clic con lo strumento Casella di testo o Richiamo (che resta
scelto dopo averne disegnato uno; trascinarlo lo sposta): il testo si apre per cambiarlo, e un
riquadro adattato al testo lo segue.</p>
<h3 id="markup-dot">Punto numerato</h3>
<p class="shortcut">B</p>
<ol>
<li>Scegli <b>Punto numerato</b>.</li>
<li>Fai clic su ogni punto in ordine: ogni clic mette un punto con il numero successivo (1, 2,
3...).</li>
</ol>
<p>Serve a segnare punti in ordine, ad esempio quote su una pianta. Mentre li metti, Proprietà
mostra le impostazioni dello strumento, così una modifica lì vale per i punti successivi; per
cambiare un punto, selezionalo.</p>
<ul>
<li>In Proprietà scegli <b>Pieno</b> o <b>Solo bordo</b>, il colore, la dimensione e lo spessore
del bordo, e cosa <b>Mostra</b>: niente, il numero, un testo, oppure il numero e un testo.</li>
<li><b>Posizione</b> li mette a destra, sotto, a sinistra o sopra il punto; con entrambi, il testo
va lì e il numero dall'altra parte. Oppure spunta <b>Numero dentro il punto</b> (il punto si
allarga per contenerlo; su un punto pieno il colore del testo diventa bianco se era nero, e si può
scegliere qualsiasi colore).</li>
<li>Ogni nuovo punto prende il numero successivo al più alto del documento, e così le copie
(Duplica, copia e incolla) e i punti delle pagine copiate con Duplica pagine, o con Copia pagine e
Incolla pagine dopo quelle selezionate (le pagine tagliate con Taglia pagine e incollate di nuovo
tengono i loro numeri); per cambiare il numero di un punto, selezionalo e imposta
<b>Numero</b>.</li>
<li>Se il punto mostra un testo, lo scrivi dopo il clic (Annulla non mette niente); fai doppio clic
su un punto per cambiarlo. Un punto già messo che passa a mostrare un testo in Proprietà chiede il
suo testo se non ne ha.</li>
<li>Sulle pagine ruotate il numero e il testo restano dritti.</li>
</ul>
<p class="tip">Per contare elementi per gruppo, con i totali, usa Conteggio (vedi
<a href="#measure">Misurazioni</a>).</p>
<h3 id="markup-author">Nome dell'autore</h3>
<p class="where">Modifica &gt; Nome dell'autore delle annotazioni</p>
<p>Viene registrato sulle tue annotazioni e stampato sui timbri.</p>
<h3 id="markup-spelling">Controllo ortografico</h3>
<p class="where">Menu Modifica, attivo all'inizio</p>
<p>Mentre scrivi un commento, una casella di testo, un campo modulo su più righe, o con Modifica
testo, le parole errate ricevono una sottolineatura rossa ondulata (inglese americano). Fai clic con
il tasto destro su una di esse per le correzioni, o scegli <b>Aggiungi al dizionario</b> per non
segnalarla più (le tue parole vengono ricordate). Se il clic cade appena accanto alla parola, le
correzioni riguardano la parola in cui si trova il cursore di testo.</p>
<p>Le abbreviazioni in maiuscolo (HVAC) e i nomi con maiuscole all'interno (KanzonasPDF) non
vengono segnalati. Fai di nuovo clic su Controllo ortografico per disattivarlo.</p>


<h2 id="review">Revisione dei commenti (menu Revisione)</h2>
<p class="intro">Scorri i commenti e le annotazioni di un documento, rispondi, assegna loro uno
stato, e inviali, riepilogali, eliminali o appiattiscili. Il menu Revisione ha tutti i comandi; la
scheda Revisione quelli più usati.</p>
<h3 id="review-0">Aggiungere</h3>
<p class="shortcut">C, N</p>
<p class="where">Revisione &gt; Commento; Revisione &gt; Nota; scheda Revisione &gt;
Aggiungi</p>
<p>Lo strumento <b>Commento</b> (C) segna il testo e aggiunge un commento accanto; lo strumento
<b>Nota</b> (N) aggiunge una nota adesiva in qualsiasi punto. Vedi
<a href="#markup-comment">Commento</a> e <a href="#markup-note">Nota adesiva</a>.</p>
<h3 id="review-1">Commento successivo</h3>
<p class="shortcut">Alt+Down / Alt+Up</p>
<p class="where">menu Revisione; scheda Revisione &gt; Naviga</p>
<p><b>Revisione &gt; Commento successivo</b> (Alt+Down) e <b>Commento precedente</b> (Alt+Up)
scorrono tutti i commenti e le annotazioni in ordine di lettura, pagina per pagina, selezionandoli
uno alla volta. Alla fine ricomincia dall'inizio.</p>
<p>La barra di stato mostra dove sei: "Annotazione 3 di 12 (pagina 2)".</p>
<h3 id="review-2">Elenco annotazioni</h3>
<p class="shortcut">F7</p>
<p class="where">Visualizza &gt; Elenco annotazioni o Revisione &gt; Elenco annotazioni; scheda
Revisione &gt; Naviga; scheda Visualizza &gt; Pannelli</p>
<p>Tutte le annotazioni in una tabella, a partire da pagina 1.</p>
<ul>
<li>Fai clic sull'intestazione di una colonna per ordinare in base a essa.</li>
<li>Filtrala, e fai clic su una riga per andare alla sua annotazione.</li>
<li>Esportala in CSV, nell'ordine mostrato. Se il file non si può scrivere (perché è aperto in
Excel, ad esempio), un messaggio te lo segnala.</li>
</ul>
<p class="tip">Il clic su un'annotazione bloccata porta a essa senza selezionarla, e il pulsante
Elimina dell'elenco la lascia: prima sbloccala.</p>
<h3 id="review-3">Mostra annotazioni</h3>
<p class="where">Revisione &gt; Mostra annotazioni; scheda Revisione &gt; Mostra; scheda
Visualizza &gt; Visualizzazione</p>
<p>Togli la spunta da <b>Mostra annotazioni</b> per nascondere tutti i commenti e le annotazioni e
vedere la pagina come se non fosse annotata. Non viene eliminato nulla; rimetti la spunta per farli
ricomparire.</p>
<ul>
<li><b>Mostra caselle dei commenti</b> (menu Visualizza o Revisione) nasconde solo le caselle
gialle accanto al testo commentato.</li>
<li><b>Mostra annotazioni sulla pagina</b> e <b>Mostra annotazioni fuori dalle pagine</b>
nascondono l'uno o l'altro tipo (vedi
<a href="#start-12">Annotazioni fuori dalla pagina</a>).</li>
</ul>
<h3 id="review-4">Rispondi...</h3>
<p class="where">menu Revisione, menu contestuale di un'annotazione o una riga dell'Elenco
annotazioni</p>
<p>Risponde all'annotazione selezionata, o a una risposta, con il tuo nome (<b>Modifica &gt; Nome
dell'autore delle annotazioni...</b>) e la data.</p>
<ul>
<li>Le risposte vengono salvate nel modo standard dei PDF (una nota "in risposta a"
l'annotazione), così Acrobat, PDF-XChange e Bluebeam le mostrano come la stessa conversazione, e le
loro compaiono qui.</li>
<li>Una risposta non è mai un'icona sulla pagina: compare nell'Elenco annotazioni, rientrata sotto
la sua annotazione, e sopra il testo quando apri l'annotazione (con un doppio clic, o con Modifica
testo...).</li>
<li>Spostando l'annotazione si spostano anche le sue risposte.</li>
</ul>
<p>Per cambiare o rimuovere una risposta, fai clic con il tasto destro su di essa nell'Elenco
annotazioni &gt; <b>Modifica risposta...</b> o <b>Elimina risposta</b> (vengono rimosse anche le
risposte a essa).</p>
<h3 id="review-5">Imposta stato</h3>
<p class="where">Revisione &gt; Imposta stato; i menu contestuali</p>
<p>Dà uno stato alle annotazioni selezionate: <b>Accettato</b>, <b>Rifiutato</b>,
<b>Annullato</b>, <b>Completato</b> o <b>Nessuno stato</b>, e una spunta separata
<b>Contrassegnato</b> (un segno di spunta per un tuo promemoria).</p>
<ul>
<li>Ogni modifica viene conservata, con chi l'ha fatta e quando (visibile quando apri
l'annotazione), e la più recente è lo stato dell'annotazione.</li>
<li>Gli stati vengono salvati come li salva Acrobat, quindi viaggiano con il file.</li>
</ul>
<h3 id="review-6">Elenco annotazioni</h3>
<p><b>Conversazioni e stati</b> nell'Elenco annotazioni:</p>
<ul>
<li>La colonna Risposte mostra quante risposte ha un'annotazione; fai clic per comprimerle o
espanderle.</li>
<li>La colonna Stato mostra il suo stato (un segno di spunta se è contrassegnata).</li>
<li>Il secondo filtro mostra solo le annotazioni con un certo stato (o senza stato, o
contrassegnate, o non contrassegnate).</li>
<li>Il filtro di testo trova un'annotazione anche dalle parole delle sue risposte.</li>
<li>L'ordinamento in base a qualsiasi colonna mantiene ogni conversazione sotto la sua
annotazione.</li>
</ul>
<h3 id="review-7">Esporta commenti...</h3>
<p class="where">Revisione &gt; Esporta commenti...; il pulsante Esporta commenti... dell'Elenco
annotazioni</p>
<p>Salva i commenti (le annotazioni con le loro risposte e i loro stati) come file XFDF (il formato
XML che leggono Acrobat e altri programmi; o FDF, la sua forma PDF), per inviarli senza l'intero
PDF.</p>
<ul>
<li>Il pulsante <b>Esporta commenti...</b> dell'Elenco annotazioni esporta solo le annotazioni che
mostra (filtra prima).</li>
<li>Le immagini e i file allegati non vengono esportati: restano nel PDF.</li>
</ul>
<h3 id="review-import">Importa commenti...</h3>
<p class="where">Revisione &gt; Importa commenti...</p>
<p><b>Importa commenti...</b> aggiunge i commenti di un file XFDF o FDF a un'altra copia del
documento, sulle stesse pagine, in un unico passaggio di annullamento.</p>
<ul>
<li>Un commento già presente nel documento (con lo stesso nome) viene aggiornato se è cambiato e
lasciato com'è in caso contrario, così i commenti che vanno avanti e indietro non si
accumulano.</li>
<li>Le risposte si collegano alle annotazioni a cui rispondono.</li>
<li>I commenti per pagine che il documento non ha vengono saltati, e un messaggio indica quanti ne
sono stati aggiunti, aggiornati e saltati, e perché.</li>
<li>Le note scritte in testo formattato (come le scrive Acrobat) mantengono testo e formattazione
in entrambe le direzioni.</li>
</ul>
<p class="tip">Un file di commenti non può eseguire nulla: collegamenti, script e altre azioni al
suo interno vengono omessi, e un file che dichiara entità XML o supera i 64 MB non viene letto. Un
commento la cui posizione o dimensione non è un numero utilizzabile (NaN, infinito od oltre 10
milioni di punti) viene saltato ed elencato nel messaggio; gli altri vengono importati. Un timbro
immagine in un file di commenti viene disegnato solo dalla tua raccolta di timbri, in base al nome,
mai da un'altra posizione del computer o della rete.</p>
<h3 id="review-8">Riepiloga commenti...</h3>
<p class="where">Revisione &gt; Riepiloga commenti...</p>
<p>Crea un nuovo PDF che elenca ogni commento: pagina, tipo, autore, data, stato e testo, con le
risposte rientrate sotto.</p>
<ul>
<li>Ordinalo per pagina, autore, data o tipo.</li>
<li>Ordinato per pagina, la miniatura di ogni pagina è accanto ai suoi commenti, come fa il
riepilogo di Acrobat; togli la spunta da Miniature delle pagine per avere solo un elenco.</li>
</ul>
<p>Si apre in una nuova scheda: stampalo (Ctrl+P) o salvalo (Ctrl+S).</p>
<h3 id="review-9">Elimina commenti</h3>
<p class="where">Revisione &gt; Elimina commenti...; scheda Revisione &gt; Gestisci</p>
<p>Elimina i commenti di tutti, solo i tuoi o solo quelli di una persona, su tutte le pagine o
sulla pagina corrente. Annulla li riporta.</p>
<h3 id="review-10">Appiattisci commenti</h3>
<p class="where">Revisione &gt; Appiattisci commenti...; scheda Revisione &gt; Gestisci</p>
<p>Rende i commenti e le annotazioni parte permanente della pagina, mentre i campi modulo restano
compilabili. (<b>Documento &gt; Appiattisci...</b> appiattisce anche i campi modulo, con le annotazioni o senza.) Il testo di
una casella di testo o di un richiamo appiattiti, in qualsiasi lingua, si copia e si cerca ancora
così come è stato scritto.</p>
<p>I segni di oscuramento non ancora applicati non vengono mai appiattiti: impressi nella pagina,
sembrerebbero un oscuramento con il testo ancora sotto. Se ce ne sono, prima chiede:</p>
<ul>
<li><b>Applicali prima</b>: il normale Applica oscuramenti, per ogni segno del documento;</li>
<li><b>Lasciali come segni</b>: restano annotazioni, il resto viene appiattito;</li>
<li>Annulla.</li>
</ul>
<p>Le annotazioni diventano davvero disegno della pagina: nessun programma PDF le vede più come
annotazioni. I programmi che modificano il contenuto della pagina (Edit PDF di Acrobat, Edit
Content di PDF-XChange, Modifica oggetti di KanzonasPDF) possono ancora spostare quel disegno, come
il resto della pagina, e puoi farlo anche tu (Modifica oggetti seleziona ogni annotazione
appiattita come un gruppo; Modifica testo ne cambia il testo). Appiattire non è un blocco; vale lo
stesso in Acrobat e Bluebeam.</p>
<p class="tip">Appiattire serve a inviare un file le cui annotazioni tutti vedono e stampano
esattamente come le hai fatte. Per rendere rilevabile qualsiasi modifica successiva, firma
digitalmente il PDF con il blocco contro le modifiche (certifica): i lettori PDF che verificano le
firme (Acrobat, PDF-XChange, KanzonasPDF) segnalano allora qualsiasi modifica successiva.</p>


<h2 id="shapes">Forme, linee e penna</h2>
<p class="intro">Disegna forme, linee e tratti a mano libera come annotazioni sopra la pagina. Per
disegnare nella pagina stessa, usa la scheda Disegno (vedi <a href="#drawing">Scheda Disegno</a>).</p>
<h3 id="shapes-tools">Gli strumenti</h3>
<p class="where">scheda Annotazioni &gt; Forme; Strumenti &gt; Forme</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasti</th><th>Strumento</th></tr>
<tr><td>R / E / O</td><td>Rettangolo / Ellisse / Cerchio</td></tr>
<tr><td>D / Y</td><td>Nuvola / Poligono</td></tr>
<tr><td>L / A / Shift+L</td><td>Linea / Freccia / Polilinea</td></tr>
<tr><td>P</td><td>Penna</td></tr>
</table>
<p>Maschera, Arco e Curva non hanno un tasto. Con le barre degli strumenti classiche, le forme
condividono un unico pulsante della barra degli strumenti: fai clic sulla sua freccia per sceglierne
un'altra.</p>
<h3 id="shapes-1">Arco</h3>
<p class="where">scheda Annotazioni &gt; Forme; Strumenti &gt; Forme &gt; Arco; scheda CAD, sotto
la freccia di Cerchio</p>
<ol>
<li>Scegli <b>Arco</b> (come l'ARC a tre punti di AutoCAD).</li>
<li>Fai clic sull'inizio, poi su un punto per cui passa l'arco, poi sulla fine. L'arco segue il
puntatore prima dell'ultimo clic.</li>
</ol>
<p>Trascina i suoi tre punti per cambiarne la forma.</p>
<h3 id="shapes-2">Curvare una linea o una freccia</h3>
<ol>
<li>Seleziona la linea o la freccia.</li>
<li>Trascina il rombo al centro (in modalità CAD: clic su di esso, sposta, clic).</li>
</ol>
<p>Diventa una curva morbida che passa per quel punto; le estremità restano dove sono e la punta di
freccia segue la curva. Trascina di nuovo il rombo sulla linea retta per raddrizzarla.</p>
<p class="tip">Lo strumento <b>Curva</b> ne disegna una direttamente: fai clic sull'inizio, sulla
fine, poi sul punto verso cui si piega.</p>
<h3 id="shapes-3">Cerchio</h3>
<p class="shortcut">O</p>
<ol>
<li>Scegli <b>Cerchio</b>.</li>
<li>Trascina dal centro a un punto della circonferenza.</li>
</ol>
<p>In modalità CAD, fai clic sul centro, poi su un punto della circonferenza, oppure digita il
raggio nella riga di comando e premi Invio. Il raggio è nell'unità di misura della pagina, come la
mostra <b>Misure &gt; Imposta scala...</b> (funziona anche 12'-6", come pure una virgola decimale,
2,5); in pollici sulla carta quando non è impostata una scala.</p>
<p>Crea un'annotazione ellisse, quindi Proprietà, il bordo a nuvola, lo spostamento e il
ridimensionamento funzionano come per un'ellisse.</p>
<h3 id="shapes-4">Maschera</h3>
<p class="where">scheda Annotazioni &gt; Forme; Strumenti &gt; Forme &gt; Maschera</p>
<ol>
<li>Scegli <b>Maschera</b>.</li>
<li>Trascina un riquadro su ciò che vuoi nascondere.</li>
</ol>
<p>Viene coperto da un riquadro bianco senza contorno (come il Wipeout di AutoCAD). Proprietà può
cambiarne il colore di riempimento o dargli un contorno (Nessun bordo toglie di nuovo il
contorno).</p>
<p class="tip">Una maschera nasconde ciò che c'è sotto sullo schermo e in stampa, ma quel contenuto
resta nel file: usa Oscura per rimuoverlo definitivamente.</p>
<h3 id="shapes-5">In modalità CAD</h3>
<p>Gli strumenti che disegnano da un punto a un altro funzionano come in AutoCAD: fai clic dove
inizia, sposta il mouse (la forma segue il puntatore senza tenere premuto alcun pulsante) e fai
clic dove finisce. Sono Linea, Freccia, Rettangolo, Ellisse, Cerchio, Nuvola, Maschera, Casella di
testo, Richiamo, Lunghezza, Raggio, Calibra metro a nastro, il riquadro della Gomma, Cancella
contenuto, Cattura area, Ritaglia pagine, Collegamenti, i segnaposto firma e le legende.</p>
<ul>
<li>L'aggancio e Shift funzionano come durante il trascinamento.</li>
<li>Premere, trascinare e rilasciare è un clic e uno spostamento: la forma segue il puntatore
finché non fai clic dove finisce. Un clic con un leggero tremolio resta un clic.</li>
<li>Esc o un clic con il tasto destro annulla la forma che stai disegnando; lo zoom o lo
scorrimento tra i due clic non sposta il suo primo punto.</li>
<li>Un clic su un'annotazione con la Gomma la elimina comunque subito, un clic su un collegamento
con lo strumento Collegamenti lo apre comunque, e due clic nello stesso punto con Casella di testo
ne creano una delle dimensioni predefinite.</li>
<li>Nota, Timbro, Conteggio, Punto numerato e Immagine si posizionano ancora con un solo
clic.</li>
<li>La <b>Penna</b> disegna da un clic al successivo: fai clic per iniziare, sposta il mouse per
disegnare (senza tenere premuto alcun pulsante) e fai clic per finire; Esc elimina il tratto.</li>
<li><b>Evidenzia</b> e gli altri strumenti per il testo (Sottolinea, Barrato, Oscura...) segnano
da un clic sulla prima lettera a un clic sull'ultima.</li>
<li>Anche i punti di una <b>Quota</b> sono clic (nelle altre modalità un trascinamento dà i primi
due).</li>
</ul>
<h3 id="shapes-6">Poligono / polilinea</h3>
<p class="shortcut">Y, Shift+L</p>
<ol>
<li>Scegli <b>Poligono</b> o <b>Polilinea</b>.</li>
<li>Fai clic su ogni punto.</li>
<li>Fai doppio clic o premi Invio per terminare.</li>
</ol>
<p>Backspace toglie l'ultimo punto; Esc annulla.</p>
<h3 id="shapes-select">Uno strumento di disegno su un'annotazione</h3>
<p>Con uno strumento di disegno (tranne la Penna, che disegna sempre), un clic su un'annotazione
esistente la seleziona, e il trascinamento sposta l'annotazione o i suoi punti, senza cambiare
strumento.</p>
<ul>
<li><b>Shift+clic su un'annotazione</b> ne inizia invece una nuova proprio lì (per iniziare una
linea alla fine di un'altra, ad esempio): nulla viene selezionato o spostato, e il punto si
aggancia all'estremità o all'angolo dell'annotazione quando l'aggancio è attivo. Il puntatore
mostra la croce di disegno mentre tieni premuto Shift.</li>
<li><b>In modalità CAD</b> uno strumento di disegno disegna sempre, come in AutoCAD, senza bisogno
di Shift: un clic su un'annotazione inizia lì quella nuova (agganciata alla sua estremità o al suo
angolo). Seleziona le annotazioni con Modifica oggetti o Seleziona.</li>
</ul>
<h3 id="shapes-8">Tieni premuto Shift</h3>
<p>Mentre disegni:</p>
<ul>
<li>linee, frecce, misure e segmenti di polilinea si agganciano a passi di 45&deg; (orizzontale,
verticale o diagonale);</li>
<li>rettangoli, ellissi e nuvole diventano quadrati e cerchi perfetti.</li>
</ul>
<h3 id="shapes-9">Tieni premuto Shift mentre ridimensioni</h3>
<ul>
<li>Da un angolo: quadrati e cerchi restano perfetti, le altre annotazioni mantengono le
proporzioni.</li>
<li>Trascinando l'estremità di una linea: resta a passi di 45&deg;.</li>
<li>Trascinando un vertice di un poligono, una polilinea o una misura: i suoi lati restano dritti
(0, 45 o 90&deg;). Vicino a un punto in cui entrambi i lati risultano dritti, si posiziona lì (un
angolo retto); altrove scorre lungo il lato dritto più vicino, che si allunga o si accorcia.</li>
</ul>
<h3 id="shapes-10">Gomma</h3>
<p class="shortcut">X</p>
<p class="where">scheda Annotazioni &gt; Cancella; Strumenti &gt; Annotazioni &gt; Gomma</p>
<p>Fai clic su un'annotazione per eliminarla, o trascina un riquadro per eliminare tutte le
annotazioni che contiene.</p>
<h3 id="shapes-11">Cancella contenuto</h3>
<p class="shortcut">Shift+E</p>
<p class="where">scheda Home &gt; Strumenti; Strumenti &gt; Strumenti pagina &gt; Cancella
contenuto; scheda CAD &gt; Modifica</p>
<ol>
<li>Scegli <b>Cancella contenuto</b> (come quello di Bluebeam).</li>
<li>Trascina un riquadro: il contenuto della pagina al suo interno (testo, immagini e linee) viene
eliminato definitivamente.</li>
</ol>
<ul>
<li>Le linee e le curve che attraversano il bordo del riquadro vengono tagliate lì, così un muro
che passa attraverso il riquadro mantiene le parti esterne.</li>
<li>Una forma piena che attraversa il bordo (un colore pieno, un tratteggio o una sfumatura)
mantiene la parte esterna e perde ciò che era dentro il riquadro; una forma interamente dentro
viene rimossa.</li>
<li>Le annotazioni non vengono toccate (per quelle usa la Gomma, che elimina un'annotazione
intera).</li>
<li>Ctrl+Z lo annulla.</li>
</ul>
<p class="tip">A differenza dell'oscuramento non lascia alcun riquadro nero. Per le informazioni
riservate usa Oscura, che pulisce anche le copie nascoste (Cancella contenuto conserva nel file,
nascosto, il contorno di un riempimento tagliato).</p>
<h3 id="shapes-12">Cattura area</h3>
<p class="shortcut">Shift+P</p>
<p class="where">scheda Home &gt; Strumenti (Cattura); Strumenti &gt; Strumenti pagina &gt; Cattura
area</p>
<ol>
<li>Scegli <b>Cattura area</b> (come lo Snapshot di Bluebeam).</li>
<li>Trascina un riquadro: quell'area viene copiata, annotazioni incluse.</li>
<li>Premi Ctrl+V in KanzonasPDF, su qualsiasi pagina o in un altro documento: viene incollata alle
stesse dimensioni, <b>dentro la pagina stessa</b> (contenuto della pagina, non
un'annotazione).</li>
</ol>
<p><b>Modifica oggetti</b> (Shift+O) la sposta, la ridimensiona o la elimina, e <b>Cancella
contenuto</b> cancella al suo interno, come nel resto della pagina. È fatta del contenuto
<b>vettoriale</b> originale: linee e testo restano nitidi a qualsiasi zoom e in stampa.</p>
<ul>
<li>Un'immagine al suo interno, come un foglio scansionato, conserva solo i suoi pixel dentro il
riquadro, alla sua risoluzione: una cattura di una scansione è nitida quanto la scansione e grande
solo quanto l'area.</li>
<li>Viene conservato solo ciò che è dentro il riquadro: testo, immagini e linee all'esterno vengono
rimossi dalla copia; una linea che attraversa il bordo viene conservata intera, ma si vede solo la
parte interna.</li>
<li>Incollata in modo da uscire dal bordo della pagina, nel grigio accanto, entra invece come
annotazione immagine (la pagina stessa non mostra nulla oltre il suo bordo); spostala come
qualsiasi annotazione.</li>
<li>Una cattura è immediata: le sue immagini vengono ritagliate sull'area in background, pronte
prima di incollare (un incolla subito dopo la cattura di una scansione grande attende un
attimo).</li>
<li>Le catture incollate prima che catturi di nuovo restano come sono dentro la nuova (le linee
restano linee). Dopo molte catture di catture dello stesso punto, quelle che ne contengono di più
vengono tenute come un'immagine ciascuna, alla loro risoluzione, perché la pagina resti veloce da
disegnare.</li>
</ul>
<p>La cattura si incolla anche come immagine in Word, Excel, nelle email e in altri programmi.</p>


<h2 id="snap">Griglia e aggancio</h2>
<p class="intro">Una griglia sulla pagina, e l'aggancio, che fa saltare i punti che disegni o
trascini alla griglia, agli oggetti o alla pagina.</p>
<h3 id="snap-where">Dove sono gli interruttori</h3>
<p class="where">menu Visualizza; scheda Visualizza &gt; Griglia e aggancio; scheda Misure &gt;
Scala e aggancio; scheda Disponi &gt; Aggancio</p>
<p>Le opzioni di aggancio si trovano nel menu Visualizza e nella barra degli strumenti, nel gruppo
<b>Griglia e aggancio</b> della scheda Visualizza della barra multifunzione, nel gruppo <b>Scala e
aggancio</b> della scheda Misure e nel gruppo <b>Aggancio</b> della scheda Disponi, in Impostazioni
griglia e in Preferenze &gt; Pagine e visualizzazione. Anche il gruppo Misure della scheda CAD ha
i tre interruttori di aggancio, come icone.</p>
<h3 id="snap-0">Mostra griglia</h3>
<p class="where">Visualizza &gt; Mostra griglia; il pulsante Griglia dei gruppi di aggancio della
barra multifunzione</p>
<p><b>Visualizza &gt; Mostra griglia</b> disegna una griglia sulla pagina. È solo sullo schermo:
non viene salvata nel PDF né stampata con esso.</p>
<h3 id="snap-1">Impostazioni griglia</h3>
<p class="where">Visualizza &gt; Impostazioni griglia...; nella barra multifunzione sotto la
freccia a destra dei pulsanti di aggancio</p>
<p>Imposta la spaziatura in pollici, millimetri o punti, misurata sulla carta, e ogni quante linee
ne viene disegnata una più scura (all'inizio, 0,5 pollici e una linea ogni quattro). Con uno zoom
molto ridotto, vengono mostrate solo le linee più scure.</p>
<h3 id="snap-2">Aggancia alla griglia</h3>
<p class="where">Visualizza &gt; Aggancia alla griglia</p>
<p>I punti che disegni o trascini saltano all'intersezione della griglia più vicina.</p>
<h3 id="snap-3">Aggancia agli oggetti</h3>
<p class="where">Visualizza &gt; Aggancia agli oggetti</p>
<p>I punti saltano:</p>
<ul>
<li>agli angoli, ai punti medi dei lati, ai centri e alle estremità delle linee delle annotazioni
vicine;</li>
<li>alle estremità delle linee, ai punti medi e agli angoli del disegno stesso (utile sulle tavole
CAD);</li>
<li>agli angoli, ai punti medi dei lati e al centro delle immagini della pagina (anche ruotate),
così il punto base di un comando CAD può essere l'angolo di un'immagine.</li>
</ul>
<h3 id="snap-5">Aggancia alla pagina</h3>
<p class="where">Visualizza &gt; Aggancia alla pagina</p>
<p>I punti saltano agli angoli della pagina, ai punti medi dei suoi lati e al suo centro, e sui
suoi bordi, così un'annotazione può essere allineata esattamente al bordo o al centro della
pagina.</p>
<h3 id="snap-what">Che cosa si aggancia</h3>
<ul>
<li>Un quadrato rosa indica un aggancio a un oggetto, un cerchio verde un aggancio alla pagina,
una croce blu un aggancio alla griglia.</li>
<li>Quando ne sono attivi diversi, prevale un oggetto vicino, poi la pagina, poi la griglia.</li>
<li>L'aggancio funziona per forme, linee, misure, poligoni, richiami, caselle di testo, timbri,
note e conteggi, e quando sposti o ridimensioni le annotazioni.</li>
<li>La penna e gli strumenti di annotazione del testo non si agganciano.</li>
</ul>
<h3 id="snap-8">Trascinando un'annotazione o un'immagine</h3>
<p>Trascinando un'annotazione o un'immagine (anche un'immagine o un altro elemento della pagina
stessa, spostato con Modifica oggetti) si aggancia il suo intero riquadro:</p>
<ul>
<li>Con <b>Aggancia alla pagina</b>, il suo bordo sinistro, il centro o il bordo destro si
allineano al bordo sinistro, al centro o al bordo destro della pagina, e il suo lato superiore, il
centro o il lato inferiore a quelli della pagina, ogni direzione per conto suo. Una guida
tratteggiata verde mostra a cosa si è allineato (rilascia un'immagine vicino al centro del foglio
e si sistema esattamente al centro).</li>
<li>Con <b>Aggancia agli oggetti</b>, uno dei suoi angoli, dei punti medi dei lati o il centro va
su un punto di un'annotazione vicina o su un punto del disegno stesso (estremità e punti medi delle
linee, angoli; per gli elementi della pagina spostati con Modifica oggetti, non i loro stessi
punti dov'erano). Con entrambi attivi, quello più vicino.</li>
<li>Con <b>Aggancia alla griglia</b>, il suo angolo in alto a sinistra va sulla griglia.</li>
</ul>
<h3 id="snap-9">Tieni premuto Alt</h3>
<p>Tieni premuto Alt mentre disegni o trascini per posizionare un punto liberamente, senza
aggancio.</p>


<h2 id="kinds">Annotazione o contenuto della pagina</h2>
<p class="intro">Ciò che aggiungi a un PDF è di uno di due tipi, e KanzonasPDF dice quale a ogni
passo.</p>
<h3 id="kinds-0">Le annotazioni</h3>
<p>Le annotazioni (evidenziazioni, commenti, note, forme e linee disegnate con gli strumenti della
scheda Annotazioni, timbri, misure) stanno <b>sopra la pagina</b>.</p>
<ul>
<li>Si possono spostare, nascondere, eliminare, mettere su livelli o appiattire.</li>
<li>La pagina sotto resta com'era.</li>
<li>Gli altri lettori PDF le elencano come commenti.</li>
</ul>
<h3 id="kinds-1">Il contenuto della pagina</h3>
<p>Il contenuto della pagina è la pagina stessa: il suo testo, le sue linee e le sue immagini. Lo
cambiano:</p>
<ul>
<li><b>Modifica testo</b> (anche il testo nuovo) e <b>Modifica oggetti</b>;</li>
<li>lo strumento <b>Immagine</b> e <b>Cancella contenuto</b>;</li>
<li>gli strumenti della scheda <b>Disegno</b>.</li>
</ul>
<p>Ciò che scrivono fa parte della pagina: ogni lettore lo mostra e lo stampa, e non si può
nascondere né togliere come un'annotazione.</p>
<h3 id="kinds-2">Come capirlo</h3>
<p>Il pannello Proprietà mostra un'etichetta sopra il titolo, per ciò che è selezionato e per lo
strumento che stai per usare:</p>
<ul>
<li><b>Annotazione: sopra la pagina</b> (viola);</li>
<li><b>Contenuto della pagina: cambia la pagina stessa</b> (verde acqua).</li>
</ul>
<p>Anche la descrizione di ogni strumento comincia con <b>Annotazione:</b> o <b>Contenuto della
pagina:</b>.</p>
<h3 id="kinds-3">Evidenziare il testo in due modi</h3>
<ul>
<li>Lo strumento <b>Evidenzia</b> (scheda Annotazioni) aggiunge un'annotazione di evidenziazione
sulle parole: si può togliere, e un revisore la vede come un commento.</li>
<li><b>Sfondo del testo</b> (Proprietà, o il pulsante <b>ab</b> sopra la casella mentre modifichi
il testo) colora lo sfondo delle parole nella pagina stessa, come un evidenziatore sulla carta. Fa
parte dello stile di ogni parola, quindi si sposta e va a capo con le sue parole, si stampa sempre
e non è un commento.</li>
</ul>
<p>Lo stesso vale per <b>Sottolinea</b> e <b>Barrato</b>: quelli della scheda Annotazioni sono
annotazioni; quelli in Proprietà mentre modifichi il testo cambiano il testo stesso.</p>
<h3 id="kinds-4">Il testo della pagina in Proprietà</h3>
<p>Seleziona del testo con Modifica oggetti (o in modalità CAD) e Proprietà mostra il suo
<b>Carattere</b>, la <b>Dimensione carattere</b>, <b>Grassetto</b>, <b>Corsivo</b>,
<b>Sottolinea</b>, <b>Barrato</b>, <b>Colore testo</b> e <b>Sfondo del testo</b> (vuoti, o
"diversi", quando il testo selezionato è diverso).</p>
<p>Una modifica va a tutto: il testo viene riscritto nella pagina dov'è, ogni parola mantiene il
resto del suo stile, in un solo passaggio che Annulla annulla, e resta selezionato.</p>
<ul>
<li>Una nuova dimensione o un nuovo carattere rimandano a capo un paragrafo di più righe alla sua
larghezza, come Modifica testo.</li>
<li>Una sola riga (un'etichetta), il testo di lato e i blocchi di testo che hai aggiunto vengono
riscritti dove sono, con le righe allontanate (o avvicinate) quanto cresce (o cala) la
dimensione.</li>
<li>Il testo inclinato di un angolo che non è un quarto di giro (una filigrana in diagonale) non
ha sottolineatura, barrato né sfondo.</li>
</ul>
<p class="tip">Per cambiare singole parole, modifica il testo (Modifica testo) e selezionale nella
casella.</p>


<h2 id="drawing">Scheda Disegno</h2>
<p class="intro">La scheda <b>Disegno</b> disegna linee e forme nella pagina stessa, come suo
disegno vettoriale, così come le linee di un programma CAD fanno parte di una tavola stampata. Le
forme della scheda Annotazioni restano annotazioni, sopra la pagina (vedi
<a href="#kinds">Annotazione o contenuto della pagina</a>).</p>
<h3 id="drawing-0">Strumenti</h3>
<p class="where">scheda Disegno &gt; Disegna; Strumenti &gt; Disegno</p>
<p>Linea, Freccia, Polilinea, Poligono, Rettangolo, Ellisse, Cerchio, Arco, Nuvola e Penna. Si
disegnano come le forme con lo stesso nome della scheda Annotazioni:</p>
<ul>
<li>trascinando (in modalità CAD, clic, sposta, clic);</li>
<li>Polilinea e Poligono: un clic su ogni punto, doppio clic o Invio per finire;</li>
<li>Arco: l'inizio, un punto da cui passa e la fine.</li>
</ul>
<p>Le anteprime, l'aggancio, Shift (passi di 45&deg;, quadrati e cerchi) e la riga di comando CAD
funzionano allo stesso modo. Uno strumento di Disegno disegna sempre: un clic su un'annotazione non
la seleziona.</p>
<p class="tip">Nella riga di comando CAD, "rett" resta il Rettangolo della scheda Annotazioni:
scrivi "drawing rect" (il suo nome inglese) per questo.</p>
<h3 id="drawing-1">Stile</h3>
<p class="where">pannello Proprietà; scheda Disegno &gt; Stili</p>
<p>Con uno strumento di Disegno scelto, il pannello Proprietà mostra lo stile di quello strumento
per le prossime forme:</p>
<ul>
<li>Colore linea, Riempimento (e Nessun bordo, Nessun riempimento);</li>
<li>Spessore linea e Stile linea;</li>
<li>la Punta di freccia iniziale e finale e la Freccia centrale delle linee (nessuna, aperta o
chiusa);</li>
<li>Opacità e Opacità del riempimento.</li>
</ul>
<p>Nero, da 1 pt, per impostazione predefinita, come sono di solito le linee di un disegno; salvato
per la volta successiva, a parte gli stili degli strumenti di annotazione. Una forma senza colore
della linea né riempimento non disegna nulla.</p>
<h3 id="drawing-2">Il suo livello</h3>
<p>Tutto ciò che disegna la scheda Disegno va su un livello del PDF, <b>KanzonasPDF drawing</b>,
creato la prima volta che disegni.</p>
<ul>
<li>Il pannello Livelli lo elenca: togli la spunta per nascondere il disegno, a schermo e in
stampa, come fanno gli altri programmi PDF che mostrano i livelli.</li>
<li>Se disegni di nuovo mentre è nascosto, torna visibile.</li>
</ul>
<h3 id="drawing-3">Come distinguerlo dalle annotazioni</h3>
<p>Lo mostrano quattro cose:</p>
<ul>
<li>la sua scheda e il suo livello;</li>
<li>l'etichetta di Proprietà <b>Contenuto della pagina: cambia la pagina stessa</b>, per i suoi
strumenti e per ciò che hanno disegnato;</li>
<li>una selezione <b>arancione</b> quando Modifica oggetti o la modalità CAD lo selezionano (le
altre linee e forme della pagina appaiono in blu);</li>
<li>Proprietà dice anche che è sul livello KanzonasPDF drawing.</li>
</ul>
<h3 id="drawing-4">Cambiarlo dopo</h3>
<p class="where">Modifica oggetti (Shift+O), anche nella scheda Disegno &gt; Modifica</p>
<p>È il disegno della pagina stessa, quindi <b>Modifica oggetti</b> lavora su di esso come su
qualsiasi linea della pagina:</p>
<ul>
<li>selezionalo, spostalo, ridimensionalo, ruotalo, eliminalo e copialo;</li>
<li>cambia Colore linea, Colore riempimento, Spessore linea, Stile linea e punte di freccia in
Proprietà;</li>
<li>portalo In cima, Avanti, Indietro o In fondo;</li>
<li>raggruppalo con le linee del disegno stesso (ognuna mantiene il suo livello nel gruppo) e
separalo.</li>
</ul>
<p>Non compare nell'elenco annotazioni e non si può appiattire: fa già parte della pagina.</p>
<h3 id="drawing-5">Converti in disegno</h3>
<p class="where">scheda Disegno &gt; Converti; Strumenti &gt; Disegno &gt; Converti in disegno; il
menu del clic destro di un'annotazione</p>
<ol>
<li>Seleziona annotazioni di forme e linee (rettangoli, ellissi, cerchi, nuvole, poligoni, linee,
frecce, polilinee, archi e tratti di penna).</li>
<li>Scegli <b>Converti in disegno</b>.</li>
</ol>
<p>Diventano disegno della pagina sul livello KanzonasPDF drawing, con lo stesso identico aspetto,
e non sono più annotazioni. Misure, note, timbri, caselle di testo, richiami ed evidenziazioni
restano annotazioni.</p>
<h3 id="drawing-6">Annulla</h3>
<p>Ogni forma disegnata è un passo, e così ogni Converti in disegno. Salva li conserva, e il file
riaperto li ha sul loro livello.</p>


<h2 id="properties">Colori, bordi e stili</h2>
<p class="intro">Il pannello Proprietà imposta colore, spessore, riempimento, opacità e altre
impostazioni delle annotazioni: di quella selezionata, o delle prossime che crea uno strumento. La
Cassetta degli attrezzi tiene i tuoi stili preferiti a un clic di distanza.</p>
<h3 id="properties-panel">Il pannello Proprietà</h3>
<p class="shortcut">F6</p>
<p class="where">Visualizza &gt; Pannello Proprietà; Strumenti &gt; Pannello Proprietà; scheda
Annotazioni, gruppo Stili; scheda Visualizza, gruppo Pannelli</p>
<p>Ciò che modifica dipende da ciò che è scelto:</p>
<ul>
<li>Con uno strumento attivo, imposta lo <b>stile predefinito</b> di quello strumento, salvato per
la volta successiva. Il titolo del pannello dice <b>Rettangolo: stile predefinito</b> su una
striscia ambra (le prossime che crei con lo strumento).</li>
<li>Con un'annotazione selezionata, modifica <b>quell'annotazione</b>. Il titolo dice
<b>Selezionato: Rettangolo</b> su una striscia blu (l'annotazione sulla pagina).</li>
</ul>
<p>Imposta il colore della linea, il riempimento (o <b>Nessun riempimento</b>), <b>Nessun
bordo</b> per riquadri e forme, il colore del testo, lo spessore della linea, la dimensione del
carattere, le punte di freccia, il bordo a nuvola e l'opacità.</p>
<p>Il cursore <b>Opacità</b> si applica quando lo rilasci, quando fai clic sulla sua guida o quando
premi le frecce della tastiera su di esso. Anche le annotazioni immagine, comprese le catture
incollate nel grigio accanto a una pagina, hanno un'opacità.</p>
<h3 id="properties-1">Ciò che hai appena disegnato resta selezionato</h3>
<p>Resta selezionato con il suo strumento ancora scelto, così puoi cambiarne subito colore,
spessore o opacità in Proprietà. Trascina di nuovo per disegnare la successiva (che diventa
quella selezionata).</p>
<p>Fai clic in un punto vuoto o premi Esc per deselezionarla; Proprietà torna allora a impostare
lo stile dello strumento.</p>
<p class="tip">In modalità CAD, come in AutoCAD, ciò che disegni non resta selezionato.</p>
<h3 id="properties-2">Imposta come predefinito</h3>
<p class="where">Clic destro su un'annotazione &gt; Imposta come predefinito</p>
<p>Lo stile dell'annotazione diventa lo stile predefinito del suo strumento, per le prossime che
crei con esso (come Set as Default di Bluebeam).</p>
<h3 id="properties-4">Opacità del riempimento</h3>
<p class="where">Pannello Proprietà, per caselle di testo, richiami, rettangoli, ellissi, cerchi,
poligoni, nuvole, Area, Perimetro e Volume</p>
<p>Quanto è pieno il riempimento, da 100 (pieno) a 0 (nessuno). Il contorno e il testo mantengono
l'<b>Opacità</b>.</p>
<p>Il riempimento è disegnato con entrambe insieme: un'opacità del riempimento di 50 su
un'annotazione con opacità 50 è piena per un quarto. È disegnata nell'annotazione stessa, quindi
anche gli altri visualizzatori PDF la mostrano.</p>
<h3 id="properties-lines">Punte di freccia e stile della linea</h3>
<p class="where">Pannello Proprietà, per Linea, Freccia, Polilinea, Arco e Curva</p>
<ul>
<li><b>Punta di freccia iniziale</b> e <b>Punta di freccia finale</b>: ciascuna del proprio tipo
(aperta, chiusa, invertita, cerchio, quadrato, rombo, barra o nessuna), così una linea può
puntare in entrambi i sensi.</li>
<li><b>Freccia centrale</b> (aperta o chiusa): a metà della linea, nel senso in cui è stata
disegnata.</li>
<li><b>Stile linea</b>: continua, tratteggiata, punteggiata o tratto-punto, con trattini lunghi
quanto è larga la linea.</li>
</ul>
<p>Quando un'estremità è chiusa (piena), un cerchio, quadrato o rombo all'altra estremità viene
riempito anche lui: una linea PDF ha un solo colore di riempimento per le estremità.</p>
<p class="tip">Il PDF non ha una punta di freccia centrale, quindi la freccia centrale è disegnata
nell'annotazione stessa. KanzonasPDF la mantiene, ma un altro programma che ridisegna
l'annotazione dalle sue impostazioni mostra la linea senza.</p>
<h3 id="properties-6">Dimensione punta di freccia</h3>
<p class="where">Pannello Proprietà, per linee, frecce, polilinee, archi, curve, richiami e
quote</p>
<p>Rende le punte di freccia, le altre estremità di linea e la freccia centrale dal 25% al 500%
della dimensione data dallo spessore di linea (100%), così una linea sottile può avere punte
grandi.</p>
<p>Gli altri programmi PDF conoscono le sue estremità; uno che ridisegna l'annotazione dalle sue
impostazioni le disegna alla dimensione solita.</p>
<h3 id="properties-7">Scegliere un colore</h3>
<p>Ogni pulsante e comando di colore apre la stessa finestra dei colori: Proprietà, <b>Colore
linea...</b>, <b>Colore riempimento...</b> e <b>Colore testo...</b> di Modifica oggetti, il
riquadro di modifica del testo, <b>Colore segnalibro...</b>, Filigrana, Sfondo ed Elaborazione
batch.</p>
<p>Sopra il consueto selettore di colore ha due file di campioni:</p>
<ul>
<li><b>Recenti</b>: gli ultimi 12 colori scelti ovunque in KanzonasPDF, il più recente per primo
(restano dopo un riavvio).</li>
<li><b>In questo documento</b>: i colori usati dalle annotazioni del documento aperto (i loro
colori di linea, riempimento e testo), il più usato per primo.</li>
</ul>
<p>Fai clic su un campione per sceglierne il colore; puntaci sopra per vederne il valore
(#rrggbb). Qualsiasi colore scelto, da un campione o dal selettore, passa in testa a Recenti. Una
fila compare solo quando ha dei colori (nessun documento aperto: nessuna fila In questo
documento).</p>
<h3 id="properties-9">Ripristina predefiniti</h3>
<p class="where">Pannello Proprietà, con uno strumento scelto</p>
<p>Riporta lo strumento al suo stile originale.</p>
<h3 id="properties-10">Cassetta degli attrezzi</h3>
<p class="shortcut">F8</p>
<p class="where">Visualizza &gt; Cassetta degli attrezzi; scheda Annotazioni, gruppo Stili; scheda
Visualizza, gruppo Pannelli</p>
<p>I tuoi stili di annotazione preferiti, a un clic di distanza. F8 o il pulsante la apre e,
quando è visibile, la richiude (se è dietro la scheda Proprietà, viene portata davanti).</p>
<ol>
<li>Fai clic su una voce.</li>
<li>Disegna: ottieni quello strumento con quel colore e quella dimensione. Le impostazioni normali
dello strumento restano com'erano.</li>
</ol>
<p>All'inizio contiene alcune voci pronte: nuvola di revisione rossa, evidenziazione gialla e
verde, freccia rossa, rettangolo blu, casella di testo rossa, richiamo giallo, timbri APPROVATO e
RIFIUTATO. Rinominale o eliminale (clic destro).</p>
<ul>
<li>Per salvare le tue: disegna un'annotazione e dalle uno stile, selezionala e fai clic su
<b>Aggiungi</b> (senza annotazioni selezionate, Aggiungi salva le impostazioni dello strumento di
annotazione scelto).</li>
<li><b>Altro</b> &gt; Aggiungi gli strumenti iniziali riporta quelle pronte.</li>
<li><b>Altro</b> &gt; Esporta cassetta degli attrezzi... e Importa cassetta degli attrezzi...
condividono una cassetta con altre persone.</li>
</ul>


<h2 id="rotate">Ruotare le annotazioni</h2>
<p class="intro">Ruota una forma con la sua maniglia rotonda, o digita un angolo esatto nel
pannello Proprietà.</p>
<h3 id="rotate-handle">Con la maniglia rotonda</h3>
<ol>
<li>Seleziona una forma.</li>
<li>Trascina la <b>maniglia rotonda</b> sopra di essa. In modalità CAD: clic su di essa, sposta,
clic.</li>
</ol>
<p>Tieni premuto Shift per passi di 15&deg;.</p>
<h3 id="rotate-angle">Di un angolo esatto</h3>
<p class="where">Pannello Proprietà &gt; Rotazione</p>
<p>Digita un angolo in <b>Rotazione</b> (in senso antiorario).</p>
<p class="tip">Le caselle di testo e i richiami ruotano a passi di 90&deg; (un limite delle
caselle di testo PDF).</p>


<h2 id="arrange">Allineare, distribuire, ordinare</h2>
<p class="intro">Allinea gli elementi, distribuiscili a distanze uguali, mettili davanti o dietro
l'uno all'altro, raggruppali e riflettili. Possono essere annotazioni o le linee, forme, immagini e
testo della pagina stessa.</p>
<h3 id="arrange-align">Allinea</h3>
<p class="where">Menu Disponi; scheda Disponi, gruppo Allinea; scheda CAD, gruppo Modifica; la
barra degli strumenti Disponi, con le barre degli strumenti classiche</p>
<ol>
<li>Seleziona due o più elementi.</li>
<li>Scegli <b>Allinea a sinistra</b>, <b>Allinea al centro (orizzontalmente)</b>, <b>Allinea a
destra</b>, <b>Allinea in alto</b>, <b>Allinea i punti medi (verticalmente)</b> o <b>Allinea in
basso</b>.</li>
</ol>
<p>Gli elementi possono essere di qualsiasi tipo e misti: annotazioni, e linee, forme, immagini e
testo della pagina stessa selezionati con Modifica oggetti o con un riquadro di selezione in
modalità CAD. Il testo della pagina viene solo spostato (il suo riquadro mantiene le dimensioni).
L'intera modifica si annulla con un solo Ctrl+Z.</p>
<h3 id="arrange-1">Allinea rispetto a</h3>
<p class="where">Disponi &gt; Allinea rispetto a; scheda Disponi, gruppo Allinea a; il menu a
discesa della barra degli strumenti Disponi</p>
<p>A cosa si allineano gli elementi:</p>
<ul>
<li><b>Allinea alla prima selezionata</b> (predefinito)</li>
<li><b>Allinea all'ultima selezionata</b></li>
<li><b>Allinea all'intera selezione</b></li>
<li><b>Allinea alla pagina</b></li>
</ul>
<p>La prima e l'ultima seguono l'ordine in cui hai selezionato gli elementi, sia annotazioni sia
oggetti della pagina. L'annotazione selezionata per prima ha un contorno più marcato.</p>
<h3 id="arrange-2">Distribuisci orizzontalmente</h3>
<p class="where">Menu Disponi; scheda Disponi, gruppo Distribuisci; scheda CAD, gruppo
Modifica</p>
<p><b>Distribuisci orizzontalmente</b> e <b>Distribuisci verticalmente</b> funzionano con tre o più
elementi: rendono uguali gli spazi, e i due elementi esterni restano fermi.</p>
<h3 id="arrange-3">Porta in primo piano</h3>
<p class="where">Menu Disponi; scheda Disponi, gruppo Ordine; scheda Disegno, gruppo Ordine;
scheda CAD, gruppo Modifica</p>
<p>Quattro comandi cambiano quale elemento è disegnato sopra l'altro:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasti</th><th>Comando</th></tr>
<tr><td>Ctrl+Shift+]</td><td><b>Porta in primo piano</b></td></tr>
<tr><td>Ctrl+]</td><td><b>Porta avanti</b></td></tr>
<tr><td>Ctrl+[</td><td><b>Porta indietro</b></td></tr>
<tr><td>Ctrl+Shift+[</td><td><b>Porta in fondo</b></td></tr>
</table>
<p>Con immagini o forme della pagina stessa selezionate (strumento Modifica oggetti), cambiano
invece il loro ordine nella pagina (vedi
<a href="#editobjects-9">Ordine di sovrapposizione</a>).</p>
<h3 id="arrange-4">Raggruppa</h3>
<p class="shortcut">Ctrl+G</p>
<p class="where">Menu Disponi; scheda Disponi, gruppo Gruppo; il menu del clic destro</p>
<p><b>Raggruppa</b> fa delle annotazioni selezionate un solo gruppo: un clic su una qualsiasi le
seleziona tutte, così si spostano, si copiano, cambiano stile (Proprietà) e si eliminano insieme.
Anche le copie sono un gruppo.</p>
<ul>
<li><b>Separa</b> (Ctrl+Shift+G) le rende di nuovo indipendenti.</li>
<li>Raggruppare gruppi già raggruppati tra loro crea un gruppo più grande.</li>
<li>Allinea e Distribuisci spostano un gruppo come un solo elemento, così le sue annotazioni
mantengono il loro posto al suo interno.</li>
</ul>
<p>È il gruppo dello standard PDF (un'annotazione "in risposta" alla prima, di tipo Group), quindi
anche Acrobat le tiene insieme; in altri programmi restano annotazioni separate.</p>
<p class="tip">Le annotazioni e gli oggetti propri della pagina non possono formare un unico gruppo
(un PDF li tiene separati): se selezioni entrambi, Raggruppa è disattivato e il suo suggerimento
spiega perché.</p>
<h3 id="arrange-drawing">Raggruppare il disegno della pagina</h3>
<p class="where">Strumento Modifica oggetti o modalità CAD; poi Disponi &gt; Raggruppa, il gruppo
Gruppo della scheda Disegno o il menu del clic destro</p>
<p>Con linee, forme, immagini e testo del disegno della pagina selezionati, <b>Raggruppa</b> ne fa
un unico gruppo di disegno, il tipo in cui i programmi CAD esportano i blocchi. Un clic su un punto
qualsiasi, anche sul suo testo, lo seleziona tutto, e si sposta, si copia e si elimina come un
unico oggetto. Separa lo scompone di nuovo e lascia selezionati i suoi pezzi.</p>
<ul>
<li>Viene disegnato dove si trovava l'ultimo di essi, quindi ciò che era disegnato tra di loro
finisce sotto.</li>
<li>Il suo testo viene riscritto al suo interno con il suo carattere, la sua dimensione e il suo
colore, come quando si sposta il testo; si può ancora cercare e copiare. Modifica testo lo cambia
ancora, ma una riga cambiata così esce dal gruppo (raggruppala di nuovo, oppure prima Separa e poi
Raggruppa).</li>
<li>Gli oggetti su livelli diversi possono formare un unico gruppo: ognuno mantiene il proprio
livello al suo interno, quindi disattivando un livello nel pannello Livelli si nascondono ancora
solo gli oggetti di quel livello.</li>
<li>Non possono formare un unico gruppo gli oggetti disegnati con ritagli diversi (ritagliati su
aree diverse), né le parti di una pagina con tag che appartengono a tag diversi.</li>
</ul>
<p>Un gruppo selezionato appare come un unico riquadro, e Proprietà lo indica con ciò che contiene,
per esempio <b>Selezionato: Gruppo (31 oggetti)</b> (contando anche gli oggetti dei gruppi al suo
interno). Su un disegno grande raggruppare e spostare un gruppo è rapido: si parte dagli oggetti
già letti.</p>
<h3 id="arrange-5">Rifletti orizzontalmente</h3>
<p class="where">Menu Disponi; scheda Disponi, gruppo Gruppo; il menu del clic destro</p>
<p><b>Rifletti orizzontalmente</b> e <b>Rifletti verticalmente</b> specchiano la selezione da
sinistra a destra o dall'alto in basso attorno al suo centro, come viene mostrata la pagina.</p>
<ul>
<li>Un gruppo si riflette come un tutt'uno (ogni parte al suo posto speculare).</li>
<li>Anche gli oggetti della pagina selezionati con Modifica oggetti si riflettono.</li>
<li>Il testo continua a leggersi nel verso giusto.</li>
</ul>
<p class="tip">Specchia della modalità CAD fa lo stesso attorno a qualsiasi linea su cui fai
clic.</p>


<h2 id="objects">Pannello Oggetti e blocco</h2>
<p class="intro">Elenca le annotazioni di una pagina, scegline una coperta da altre, cambiane
l'ordine, e bloccale o nascondile una per una.</p>
<h3 id="objects-0">Pannello Oggetti</h3>
<p class="where">Visualizza &gt; Pannello Oggetti; scheda Visualizza, sotto la freccia del gruppo
Pannelli; la sua icona sulla barra dei pannelli</p>
<p>Tutte le annotazioni della pagina corrente, dalla più in primo piano (in cima all'elenco) alla
più in fondo.</p>
<ul>
<li>Fai clic su una riga per selezionare quell'annotazione, anche quando è completamente coperta
da altre; Ctrl/Shift+clic ne seleziona diverse.</li>
<li><b>Primo piano</b>, <b>Su</b>, <b>Giù</b> e <b>Secondo piano</b> cambiano l'ordine di
sovrapposizione.</li>
</ul>
<p>L'ultima riga, <b>Contenuto della pagina</b>, è il PDF originale stesso. Il suo testo e il suo
disegno non sono oggetti separati che puoi scegliere (una tavola CAD può contenere oltre 100.000
segmenti di linea).</p>
<p class="tip">Usa Modifica testo per il testo della pagina e la scheda Livelli per i livelli
CAD.</p>
<h3 id="objects-1">Colonna Blocca</h3>
<p class="shortcut">Ctrl+L</p>
<p class="where">Disponi &gt; Blocca selezionate; scheda Disponi, gruppo Blocca; la colonna Blocca
del pannello Oggetti</p>
<p>Un'annotazione bloccata si comporta come se facesse parte della pagina. Non puoi farci clic
sopra, spostarla, selezionarla o cancellarla, e trascinare su di essa avvia invece un riquadro di
selezione o una nuova annotazione.</p>
<p>Togli la spunta da Blocca (o usa <b>Disponi &gt; Sblocca tutte le annotazioni</b>) per
modificarla di nuovo.</p>
<p class="tip">Il blocco è il flag standard "locked" dei PDF, quindi anche Acrobat e PDF-XChange lo
rispettano.</p>
<h3 id="objects-2">Colonna Mostra</h3>
<p>Togli la spunta da Mostra per nascondere una singola annotazione. Resta nel file.</p>
<p class="tip">Togliere la spunta da Mostra annotazioni nel menu Revisione le nasconde tutte.</p>


<h2 id="stamps">Timbri</h2>
<p class="intro">Timbra una pagina con una parola come APPROVATO, con un tuo testo o una tua
immagine, o con un timbro che compili quando lo posizioni.</p>
<h3 id="stamps-tool">Strumento Timbro</h3>
<p class="shortcut">M</p>
<p class="where">Strumenti &gt; Annotazioni &gt; Timbro; scheda Home, gruppo Inserisci; scheda
Annotazioni, gruppo Richiami e timbri; scheda CAD, gruppo Annotazioni</p>
<ol>
<li>Scegli <b>Timbro</b>.</li>
<li>Scegli un timbro in Proprietà (APPROVATO, BOZZA, ...), o digita il tuo testo.</li>
<li>Fai clic per posizionarlo.</li>
</ol>
<p><b>Alt+rotellina</b> prima del clic ingrandisce o rimpicciolisce il timbro, come una firma.</p>
<p>Un timbro mostra al massimo 200 caratteri del suo testo, e un timbro da compilare al massimo 20
righe.</p>
<h3 id="stamps-1">Aggiungi il mio nome</h3>
<p><b>Aggiungi il mio nome</b> e <b>Aggiungi la data</b> sono caselle di controllo separate in
Proprietà. Se le cambi su un timbro già posizionato, il timbro viene ridisegnato (una data
aggiunta di nuovo mostra la data di oggi).</p>
<h3 id="stamps-2">Aggiungi timbro immagine...</h3>
<p class="where">Proprietà, con lo strumento Timbro scelto</p>
<p>Aggiunge una tua immagine (PNG, JPG o BMP) all'elenco dei timbri.</p>
<h3 id="stamps-3">Timbri da compilare</h3>
<ol>
<li>Scegli <b>Da compilare: N. ordine / Data ordine</b> o <b>Da compilare: N. richiesta / Data
invio</b> nell'elenco dei timbri.</li>
<li>Fai clic per posizionarlo.</li>
<li>Digita il numero e la data nella finestra che li chiede. La data parte da oggi, nel formato
data di Preferenze &gt; Utente.</li>
</ol>
<p>Fai doppio clic su un timbro già posizionato per cambiarne il contenuto; si ridimensiona per
adattarsi. Il suo testo di commento (nell'Elenco annotazioni, nel suo CSV e negli altri programmi
PDF) è del tipo "N. ordine PO-4471, Data ordine 26/10/2026".</p>


<h2 id="legends">Legende</h2>
<p class="intro">Un riquadro che elenca i tipi di annotazioni di una pagina o del documento, con un
campione di ciascuno, quante ce ne sono e i loro totali misurati. Si tiene aggiornata da sola.</p>
<h3 id="legends-0">Legenda</h3>
<p class="where">Strumenti &gt; Annotazioni &gt; Legenda; scheda Annotazioni, gruppo Richiami e
timbri; scheda CAD, sotto la freccia di Timbro</p>
<ol>
<li>Scegli <b>Legenda</b>.</li>
<li>Fai clic dove va il suo angolo in alto a sinistra, o trascina un riquadro per impostarne la
larghezza (il testo viene dimensionato per adattarsi).</li>
</ol>
<p>Come in Bluebeam, posiziona un riquadro che elenca i tipi di annotazioni usati. Ogni riga
ha:</p>
<ul>
<li>un piccolo campione disegnato nello stile proprio di quell'annotazione (colore, spessore della
linea, riempimento, nuvola, punta di freccia...);</li>
<li>la sua etichetta: il nome dello strumento, o l'oggetto dell'annotazione quando ne ha uno (come
accade spesso con le annotazioni di Bluebeam), il nome del gruppo di un conteggio, o la parola di
un timbro;</li>
<li>quante ce ne sono.</li>
</ul>
<p>Le annotazioni dello stesso tipo in stili diversi (nuvole rosse e nuvole blu) hanno una riga
ciascuna. Le misure mostrano anche la lunghezza, l'area o il volume totali, nelle unità della
pagina (<b>Misure &gt; Imposta scala...</b>).</p>
<h3 id="legends-1">Si aggiorna da sola</h3>
<p>Quando le annotazioni vengono aggiunte, modificate o eliminate, la legenda cambia all'interno
della stessa modifica: Ctrl+Z annulla insieme l'annotazione e l'aggiornamento della legenda, e
Ripeti li ripristina entrambi.</p>
<p>Non conta mai sé stessa o un'altra legenda, né le annotazioni nascoste, i segni di oscuramento,
i segnaposto firma, o le risposte e gli stati di revisione di una conversazione di commenti (fanno
parte dell'annotazione a cui rispondono).</p>
<p>L'applicazione degli oscuramenti la ridisegna con le annotazioni rimaste (vedi
<a href="#sign-7">Oscuramento</a>).</p>
<h3 id="legends-2">Opzioni</h3>
<p class="where">Pannello Proprietà: impostale prima di posizionarla, con lo strumento Legenda
scelto, o su una legenda selezionata</p>
<ul>
<li><b>Titolo</b>: all'inizio Legenda; vuoto per nessun titolo.</li>
<li><b>Annotazioni da</b>: <b>Questa pagina</b> o <b>Tutto il documento</b> (tutte le pagine, con
i totali nelle unità di questa pagina).</li>
<li><b>Mostra il conteggio</b> e <b>Mostra i totali delle misure</b>.</li>
<li><b>Dimensione testo</b>, <b>Bordo</b> e il suo colore, il riempimento e il colore del
testo.</li>
</ul>
<p>Si sposta, si ridimensiona (il testo cresce o si riduce con il riquadro), si copia, si blocca e
si annulla come qualsiasi annotazione. È un'annotazione timbro standard con un proprio aspetto,
quindi gli altri programmi PDF la mostrano e la stampano come appare qui, e <b>Revisione &gt;
Appiattisci commenti...</b> la rende parte della pagina.</p>


<h2 id="images">Immagini e file allegati</h2>
<p class="intro">Metti un'immagine o un disegno SVG nella pagina, o allega un file qualsiasi (un
video, un foglio di calcolo, una foto) perché viaggi dentro il PDF.</p>
<h3 id="images-0">Strumento Immagine</h3>
<p class="where">Strumenti &gt; Annotazioni &gt; Immagine; scheda Home, gruppo Inserisci; scheda
CAD, sotto la freccia di Timbro</p>
<ol>
<li>Scegli <b>Immagine</b>.</li>
<li>Trascina un riquadro, o fai solo clic per posizionare l'immagine alle sue dimensioni
naturali.</li>
<li>Scegli un'immagine (PNG, JPEG, BMP, GIF, TIFF) o un disegno SVG.</li>
</ol>
<p>In un riquadro, viene adattata al suo interno mantenendo le proporzioni. L'immagine viene
incorporata nel PDF con la qualità e le dimensioni di file originali e diventa parte della pagina
stessa, come Aggiungi immagine di Acrobat: i visualizzatori PDF non possono spostarla né
eliminarla.</p>
<p>Un SVG entra con le sue linee, forme e testo, nitido a qualsiasi zoom, come un solo gruppo in
<b>Modifica oggetti</b> (Separa lo divide nelle sue forme). Un'immagine che l'SVG si limita a
collegare, in un altro file, viene lasciata fuori.</p>
<ul>
<li>Spostala, ridimensionala, ruotala o eliminala con <b>Modifica oggetti</b> (Shift+O), come in
Acrobat e PDF-XChange.</li>
<li>Per un'immagine che resti un'annotazione spostabile, usa <b>Aggiungi timbro immagine...</b>
con lo strumento Timbro.</li>
<li>Allo stesso modo, firme, sigle e date posizionate fanno parte della pagina.</li>
</ul>
<h3 id="images-1">Strumento Allega file</h3>
<p class="where">Strumenti &gt; Annotazioni &gt; Allega file; scheda Home, gruppo Inserisci; scheda
Annotazioni, gruppo Richiami e timbri</p>
<ol>
<li>Scegli <b>Allega file</b>.</li>
<li>Fai clic dove deve andare l'icona della graffetta.</li>
<li>Scegli un file qualsiasi, ad esempio un video, un foglio di calcolo o una foto.</li>
</ol>
<p>Il file viene incorporato nel PDF, quindi viaggia con esso. <b>Fai doppio clic sull'icona</b>
per aprire il file con il programma che il tuo computer usa per quel tipo (i video si riproducono
nel tuo normale lettore video). Anche Adobe Acrobat, Bluebeam e PDF-XChange possono aprirli.</p>
<p>I video non si riproducono dentro la pagina: funziona solo in pochi lettori PDF, quindi allegare
è il modo affidabile per inviare un video con un PDF.</p>
<p class="tip">I file grandi fanno crescere il PDF di altrettanto (ricevi un avviso oltre i
50 MB).</p>
<h3 id="images-3">Allegati</h3>
<p class="where">Documento &gt; Allegati...; scheda Pagine, sotto la freccia del gruppo
Documento</p>
<p>Tutti i file allegati a questo PDF, compresi quelli aggiunti da altri programmi. <b>Apri</b>,
<b>Salva con nome...</b>, <b>Vai a</b> (la sua pagina) o <b>Elimina</b>.</p>
<p>Per la tua sicurezza, Apri chiede prima conferma e apre solo documenti, immagini, audio, video e
disegni comuni (PDF, testo, Word/Excel/PowerPoint senza macro, immagini, MP3/MP4, DWG/DXF...).
Tutto il resto, compresi programmi, script, pagine web e file di Office con macro, non viene
aperto.</p>
<p class="tip">Per aprire un file che Apri rifiuta, usa Salva con nome e aprilo tu se ti fidi. Su
Windows, le copie aperte vengono contrassegnate come scaricate da Internet, così Windows e Office
le trattano con la stessa cautela.</p>


<h2 id="editobjects">Modificare gli oggetti del PDF</h2>
<p class="intro">Seleziona, sposta, ridimensiona, ruota, cambia stile, copia ed elimina le
immagini, le forme e il testo che fanno parte della pagina stessa, non le annotazioni sopra di
essa.</p>
<h3 id="editobjects-tool">Strumento Modifica oggetti</h3>
<p class="shortcut">Shift+O</p>
<p class="where">Strumenti &gt; Modifica oggetti; scheda Home, gruppo Strumenti; scheda Disegno,
gruppo Modifica; scheda CAD, gruppo Seleziona</p>
<ol>
<li>Scegli <b>Modifica oggetti</b>.</li>
<li>Punta un oggetto per vederne il contorno.</li>
<li>Fai clic per selezionarlo.</li>
</ol>
<p>Come Edit content di Bluebeam, agisce sulle immagini (loghi, foto, scansioni) e sulle forme
vettoriali (linee, rettangoli, cerchi, curve, aree piene, linee di un disegno CAD) che fanno parte
della pagina stessa, non sulle annotazioni. Nella modalità mouse CAD prende anche le annotazioni
disegnate sul disegno (vedi <a href="#cad">Modalità CAD</a>).</p>
<p>Le linee vengono prese entro pochi pixel; una forma piena viene presa in qualsiasi punto al suo
interno.</p>
<p class="tip">Fuori dalla modalità CAD, un clic sul tipo di cosa sbagliato indica nella barra di
stato quale strumento lo prende: <b>Seleziona</b> sulle linee o sulle immagini della pagina
stessa, <b>Modifica oggetti</b> su un'annotazione.</p>
<h3 id="editobjects-1">Testo</h3>
<p>Il testo della pagina (il testo che hai aggiunto e il testo del PDF) viene selezionato un
paragrafo alla volta: fai clic su una parola per selezionarne il paragrafo. Tutto ciò che hai
aggiunto in una volta viene selezionato insieme.</p>
<ul>
<li>Un riquadro di selezione prende il testo solo quando non contiene immagini o forme, così un
riquadro attorno a un dettaglio del disegno ne seleziona le linee, non le etichette.</li>
<li>Ctrl+clic aggiunge testo a una selezione.</li>
<li>Premi <b>Canc</b> (o Backspace), o tasto destro &gt; <b>Elimina</b>, per rimuoverlo.</li>
<li>Trascinalo per spostarlo (le evidenziazioni e le altre annotazioni sopra di esso si spostano
insieme).</li>
<li>Quando possibile, si sposta così come l'ha scritto il PDF, nei suoi caratteri, quindi una formula conserva i
suoi simboli.</li>
<li>Spostato su un'ombreggiatura o un riquadro pieno, resta davanti.</li>
<li>Copia, Taglia, Incolla e Duplica (Ctrl+C, Ctrl+X, Ctrl+V, Ctrl+D) lo copiano con i suoi stili
come testo della pagina, anche in un'altra pagina o documento (vedi
<a href="#clipboard">Copiare, tagliare e incollare</a>).</li>
</ul>
<p>Nella modalità mouse <b>CAD</b>, invece, la selezione funziona come in AutoCAD: una finestra blu
(da sinistra a destra) prende linee, testo, immagini e annotazioni interamente al suo interno, un
riquadro intersecante verde (da destra a sinistra) tutto ciò che tocca, testo e linee insieme.
Clic, riquadri e lazo aggiungono alla selezione, Shift toglie da essa ed Esc la annulla, e i
comandi della scheda CAD la modificano (vedi <a href="#cad">Modalità CAD</a>).</p>
<p>Qui il testo non viene ridimensionato, ruotato né spostato nell'ordine di sovrapposizione:
cambiane le parole, il carattere e la dimensione con Modifica testo. Le immagini e le linee sotto
di esso restano.</p>
<p class="tip">Se un altro testo lo sovrappone così da vicino che anche alcune delle sue lettere
verrebbero rimosse, KanzonasPDF chiede prima conferma.</p>
<p><b>Pagine scansionate:</b> il testo riconosciuto su una scansione (OCR) si sceglie qui, anche
nella modalità CAD, come le parole che si vedono nella scansione.</p>
<ul>
<li>Il puntatore le contorna; un clic, un riquadro o un lazo le prende.</li>
<li>Spostate o eliminate da sole, anche le parole nella scansione si spostano o spariscono, come
con Modifica testo (vedi <a href="#edittext-13">Pagine scansionate</a>).</li>
<li>Prese insieme all'immagine della scansione (un riquadro attorno all'intera tavola), si spostano
con essa così come sono.</li>
<li>Il loro colore, font e dimensione si cambiano con Modifica testo, non qui.</li>
</ul>
<p>Altro testo invisibile, come la copia ricercabile del testo di un disegno CAD, non viene
selezionato: un clic lì prende le linee disegnate.</p>
<h3 id="editobjects-2">Gruppi</h3>
<p>Un gruppo di disegno che la pagina posiziona come un unico pezzo (le annotazioni appiattite e i
timbri diventano gruppi di questo tipo, e alcuni programmi esportano un intero disegno come un solo
gruppo) viene selezionato, spostato, ridimensionato, ruotato, eliminato e riordinato come un unico
oggetto, come in Acrobat e PDF-XChange. Un clic sul testo di un gruppo seleziona il gruppo.</p>
<p>Un gruppo che riempie l'intera pagina non viene preso con un clic (afferrerebbe la tavola ogni
volta che fai clic sulla carta vuota): trascina un riquadro di selezione attorno alla pagina per
selezionarlo.</p>
<ul>
<li>Clic destro &gt; <b>Raggruppa</b> (Ctrl+G) fa delle linee, forme, immagini, testo e
gruppi selezionati un unico gruppo (vedi
<a href="#arrange-drawing">Raggruppare il disegno della pagina</a>).</li>
<li>Fai clic con il tasto destro su un gruppo &gt; <b>Separa</b> per scomporlo: appare uguale, ma
le sue forme e immagini diventano oggetti separati che puoi selezionare uno per uno, e il suo
testo si può cambiare con Modifica testo.</li>
<li>Un gruppo che contiene solo un altro gruppo (come li scrivono molti programmi) viene scomposto
in una volta sola; un gruppo con gruppi al suo interno li conserva ancora dopo un solo
Separa.</li>
</ul>
<h3 id="editobjects-3">Più oggetti insieme</h3>
<ul>
<li>Ctrl+clic aggiunge o toglie un oggetto.</li>
<li>Trascina un riquadro partendo da uno spazio vuoto per selezionare tutto ciò che vi è
interamente contenuto (Ctrl+trascinamento aggiunge alla selezione). Nei disegni CAD una "forma" è
spesso composta da molte linee separate, quindi un riquadro è il modo più rapido per
prenderla.</li>
</ul>
<p><b>Su più pagine:</b> ciò che è selezionato in una pagina resta selezionato (con un contorno blu
tratteggiato) mentre aggiungi alla selezione in un'altra. Canc elimina tutto in un solo passaggio
(un Annulla riporta tutto), e gli altri comandi (spostare, i tasti freccia, Copia, Proprietà...)
lavorano su ciò che è selezionato nella pagina in cui ti trovi. Un clic normale ricomincia da
capo.</p>
<h3 id="editobjects-move">Spostare, ridimensionare e ruotare</h3>
<p><b>Spostare:</b> trascina la selezione. Le forme seguono il puntatore (non sono un riquadro
vuoto), e il testo si sposta così com'è lasciando vuoto il suo punto di partenza, così non sembra
copiato mentre lo trascini. La pagina cambia solo quando rilasci, così anche un gruppo grande resta
veloce da trascinare. Rilasciala su un'altra pagina e si sposta lì (il contorno mostra dove
arriva); le annotazioni trascinate con Seleziona fanno lo stesso.</p>
<p><b>Ridimensionare:</b> trascina una maniglia d'angolo per ridimensionarla mantenendo le
proporzioni (tieni premuto Shift per deformarla liberamente), o una maniglia laterale per renderla
più larga o più alta. Ridimensionare una forma ne scala anche lo spessore delle linee. In modalità
CAD si fa clic su una maniglia, la si sposta e si fa di nuovo clic (vedi
<a href="#cad">Modalità CAD</a>).</p>
<p><b>Ruotare:</b> trascina la <b>maniglia rotonda</b> sopra di essa. Ruota attorno al suo centro,
l'angolo appare nella barra di stato e Shift la ruota a passi di 15&deg;. Per ruotarla di un angolo
esatto, fai clic con il tasto destro &gt; <b>Ruota di un angolo...</b> e digita i gradi (in senso
antiorario, come la Rotazione di un'annotazione; -90 la ruota di un quarto in senso orario).</p>
<p>Anche il pannello <b>Proprietà</b> mostra l'angolo:</p>
<ul>
<li>Un'immagine o un gruppo mostra la sua <b>Rotazione</b>: digita un angolo e ruota fino a
quello.</li>
<li>Linee e forme, o più oggetti, non hanno un angolo proprio, quindi mostra <b>Ruota di</b>: di
quanto sono ruotati da quando li hai selezionati. Digita un numero, o cambialo con le frecce, di
5&deg; alla volta, e ruotano della differenza; una nuova selezione parte da 0.</li>
</ul>
<p class="tip">Il testo si sposta, non si ruota, quindi una selezione con del testo non ha la
maniglia rotonda (anche Ruota della modalità CAD lascia il testo dov'è).</p>
<h3 id="editobjects-5">Spessore linea</h3>
<p class="where">Pannello Proprietà, con linee o forme con un contorno selezionate (Modifica
oggetti, o la modalità CAD)</p>
<p>Mostra il loro spessore come è disegnato sulla pagina, in punti (vuoto se sono diversi). Digita
uno spessore e premi Invio, o cambialo con le frecce, e vengono disegnate con quello spessore. Ogni
modifica è un passaggio che Annulla annulla; il resto della pagina resta com'era.</p>
<p>È lo spessore sulla pagina, qualunque sia la scala a cui una linea è disegnata nel
disegno.</p>
<p class="tip">Per vedere ogni linea sottile per un po' senza cambiare il file, usa <b>Visualizza
&gt; Mostra spessori di linea</b>.</p>
<h3 id="editobjects-style">Colori, stile della linea e punte di freccia</h3>
<p class="where">Pannello Proprietà, accanto a Spessore linea, per la stessa selezione</p>
<ul>
<li><b>Colore linea</b> (linee e contorni) e <b>Colore riempimento</b> (forme piene), come li ha il
disegno.</li>
<li><b>Stile linea</b>: continua, tratteggiata, punteggiata, tratto-punto.</li>
<li>Per le linee (rette, polilinee e curve, non forme chiuse): <b>Punta di freccia iniziale</b>,
<b>Punta di freccia finale</b> e <b>Freccia centrale</b>: nessuna, aperta o chiusa (un triangolo
di contorno).</li>
<li><b>Dimensione punta di freccia</b>: dal 25% al 500% della dimensione data dallo spessore della
linea (100%). Resta quando cambiano lo spessore, lo Stile linea o le punte di freccia.</li>
</ul>
<p>Le punte di freccia diventano parte della linea: si spostano, ruotano e cambiano colore con
essa, e hanno il suo stesso spessore. Su una linea tratteggiata o punteggiata sono disegnate
continue.</p>
<p>Ogni modifica è un passaggio che Annulla annulla; scegliere nessuna toglie di nuovo le punte di
freccia. Anche gli strumenti Linea, Freccia, Polilinea e Arco della scheda Disegno hanno Dimensione
punta di freccia.</p>
<h3 id="editobjects-menu">Eliminare e il menu del clic destro</h3>
<p>Canc (o Backspace) elimina la selezione. Esc annulla la selezione. Fai clic con il tasto destro
sulla selezione per:</p>
<ul>
<li>Taglia, Copia, Incolla e Duplica;</li>
<li>Raggruppa, e Separa (gruppi);</li>
<li><b>Colore linea...</b>, <b>Colore riempimento...</b> e <b>Colore testo...</b>;</li>
<li>Ruota in senso orario, Ruota in senso antiorario e Ruota di un angolo... (non con del testo
selezionato);</li>
<li>i comandi dell'ordine di sovrapposizione, Aggiungi collegamento... ed Elimina;</li>
<li>per una sola immagine, Copia immagine (Ctrl+V la incolla come annotazione immagine) e Salva
immagine con nome....</li>
</ul>
<h3 id="editobjects-8">Duplica</h3>
<p class="shortcut">Ctrl+D</p>
<p>Mette copie del testo, delle immagini e delle forme selezionati leggermente più in basso e a
destra nella stessa pagina, selezionate, così puoi trascinarle al loro posto.</p>
<p><b>Copia</b> (Ctrl+C), <b>Taglia</b> (Ctrl+X) e <b>Incolla</b> (Ctrl+V) li portano in un'altra
pagina o in un altro documento (vedi <a href="#clipboard">Copiare, tagliare e incollare</a>).</p>
<h3 id="editobjects-9">Ordine di sovrapposizione</h3>
<p class="where">Menu del clic destro; menu Disponi</p>
<p>Quando gli oggetti della pagina si coprono a vicenda, selezionane uno e usa <b>Porta in primo
piano</b> (Ctrl+Shift+]), <b>Porta avanti</b> (Ctrl+]), <b>Porta indietro</b> (Ctrl+[) o <b>Porta
in fondo</b> (Ctrl+Shift+[).</p>
<ul>
<li>In cima e in fondo significano davanti o dietro a tutto ciò che c'è nella pagina, testo della
pagina incluso.</li>
<li>Avanti e indietro lo spostano oltre l'oggetto successivo con cui si sovrappone.</li>
</ul>
<p>L'oggetto mantiene colori, stile della linea e trasparenza. Se nella posizione di partenza era
ritagliato da un contorno di ritaglio, non lo è più dove arriva.</p>
<h3 id="editobjects-notes">Buono a sapersi</h3>
<ul>
<li>Cambiano solo gli oggetti selezionati: spostamento, ridimensionamento e rotazione mantengono
il loro posto nell'ordine di disegno (il testo stampato sopra un'immagine resta sopra), i colori e
gli stili delle linee, e le immagini non vengono ricompresse, quindi la qualità non cala. Ctrl+Z
annulla ogni modifica.</li>
<li>Un'eccezione: il testo, una linea o un contorno spostato su un'area ombreggiata o piena
disegnata dopo passa davanti, così non sparisce sotto. Una forma piena o un'immagine mantiene il
suo posto (coprirebbe ciò su cui finisce); usa <b>Porta in primo piano</b> per metterla sopra.</li>
<li>Gli oggetti dentro un oggetto raggruppato (un form XObject; usa prima Separa) e i contorni di
ritaglio non si possono selezionare con questo strumento.</li>
<li>Nei disegni molto grandi, il primo clic su una pagina richiede un attimo mentre la pagina viene
letta.</li>
</ul>


<h2 id="edittext">Modificare il testo del PDF</h2>
<p class="intro">Cambia le parole della pagina stessa, o aggiungine di nuove, con un solo strumento:
<b>Modifica testo</b>. Ciò che scrivi viene scritto nella pagina stessa, non aggiunto come
annotazione.</p>
<h3 id="edittext-0">Testo nuovo</h3>
<p class="shortcut">Ctrl+E</p>
<p class="where">Strumenti &gt; Modifica testo; scheda Home &gt; Strumenti; scheda CAD &gt;
Modifica</p>
<ol>
<li>Scegli <b>Strumenti &gt; Modifica testo</b>.</li>
<li>Fai clic su un punto vuoto e scrivi. Shift+Invio inizia una nuova riga.</li>
<li>Premi Invio, o fai clic altrove, per terminare.</li>
</ol>
<p>Un solo strumento cambia il testo della pagina e ne aggiunge di nuovo, quindi non c'è da passare
da uno strumento all'altro. Il testo viene scritto nella pagina stessa, come Aggiungi testo di
Acrobat: i visualizzatori PDF non possono cambiarlo, e Modifica testo lo cambia in seguito. Il
testo nuovo viene ricordato come un unico blocco: Modifica testo lo riapre tutto (vedi
<a href="#edittext-2">Modifica il testo che hai aggiunto</a>). Nel file vengono salvate solo le
lettere usate.</p>
<p>Quando c'è del testo selezionato, un clic su un punto vuoto annulla solo la selezione; fai di
nuovo clic per scrivere lì.</p>
<p>Con Modifica testo scelto e nessun testo aperto, Proprietà mostra <b>Testo nuovo</b>: scegli lì
il font (qualsiasi font installato, più Grassetto e Corsivo), la dimensione e il colore.</p>
<ul>
<li>Anche la <b>Dimensione carattere</b> e il <b>Carattere</b> si possono cambiare mentre scrivi:
cambiano le parole selezionate nella casella, o tutte quando nessuna è selezionata, e si vedono
subito.</li>
<li>Il testo successivo riparte con il carattere e la dimensione di Testo nuovo.</li>
<li>I pulsanti di stile sopra la casella applicano lo stile a singole parole, come in Modifica
testo (vedi <a href="#edittext-6">Grassetto, corsivo, sottolineato e colore per singole
parole</a>).</li>
</ul>
<p class="tip">Modifica testo ha preso il posto dello strumento Aggiungi testo (Shift+T), che era uno
strumento a sé.</p>
<h3 id="edittext-box">La casella in cui scrivi</h3>
<p>Per il testo nuovo e per il testo che stai modificando:</p>
<ul>
<li>La casella è larga quanto il testo che scrivi, e si allarga e si restringe con esso. Trascina
una maniglia laterale della casella per renderla più stretta: le parole vanno a capo alla sua
larghezza.</li>
<li>È trasparente: le linee, il testo e le annotazioni della pagina sotto di essa si vedono, per
allineare le parole. Mentre modifichi un testo, quel testo viene tolto dalla pagina sotto la
casella.</li>
<li>Il testo scritto ingrandito (vedi <a href="#edittext-small">Testo piccolo con lo zoom
ridotto</a>) è in una casella bianca, come quello di Modifica testo su una tavola così pesante da
richiedere un attimo per essere disegnata. Lì il testo trascinato con Modifica oggetti si sposta
come il suo contorno e resta al suo posto finché non rilasci.</li>
</ul>
<h3 id="edittext-small">Testo piccolo con lo zoom ridotto</h3>
<p>Su una tavola vista per intero, il testo che a quello zoom sarebbe troppo piccolo da leggere,
nuovo o modificato, si scrive ingrandito in una casella appena sotto la sua posizione.
Un'anteprima nella dimensione reale, con un sottile contorno tratteggiato, mostra esattamente dove
va.</p>
<p>Trascina la casella per spostare il testo; l'anteprima la segue.</p>
<h3 id="edittext-1">Seleziona, sposta e copia il testo con Modifica testo</h3>
<p class="where">Lo strumento Modifica testo; pulsante destro sul testo selezionato</p>
<p>Il testo funziona come le caselle di testo di PowerPoint:</p>
<ul>
<li>Un <b>clic</b> sul testo lo seleziona come un unico pezzo, il suo paragrafo o tutto ciò che hai
aggiunto in una volta, con un contorno intorno. Proprietà mostra il suo carattere, la dimensione e
lo stile; cambiati lì, cambiano il testo selezionato.</li>
<li>Ctrl+clic aggiunge testo alla selezione, e un riquadro trascinato da uno spazio vuoto seleziona
il testo al suo interno.</li>
<li><b>Premi sul testo e trascina</b> per spostarlo: il testo stesso segue il puntatore e il suo
punto di partenza resta vuoto.</li>
<li>Esc o un clic su uno spazio vuoto annulla la selezione (senza nulla di selezionato, un clic lì
scrive nuovo testo, vedi <a href="#edittext-0">Testo nuovo</a>).</li>
<li>Un <b>doppio clic</b> apre il testo per scriverci (vedi sotto); pulsante destro &gt;
<b>Modifica testo</b> fa lo stesso.</li>
</ul>
<p>Questi funzionano su di esso come con Modifica oggetti (vedi <a href="#clipboard">Copiare,
tagliare e incollare</a>), anche dal menu del pulsante destro:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasti</th><th>Comando</th></tr>
<tr><td>Ctrl+C</td><td><b>Copia</b></td></tr>
<tr><td>Ctrl+X</td><td><b>Taglia</b></td></tr>
<tr><td>Ctrl+V</td><td><b>Incolla</b>, dove si trova il mouse</td></tr>
<tr><td>Ctrl+D</td><td><b>Duplica</b></td></tr>
<tr><td>Canc</td><td><b>Elimina</b></td></tr>
</table>
<h3 id="edittext-2">Modifica il testo che hai aggiunto</h3>
<ol>
<li>Con lo strumento Modifica testo, fai doppio clic su una riga qualsiasi di testo che hai
aggiunto (o incollato con Modifica oggetti). Si apre tutto, con il cursore sulla parola su cui hai
fatto clic.</li>
<li>Scrivi le modifiche.</li>
<li>Premi Invio.</li>
</ol>
<p>La casella è larga quanto la misura a cui vanno a capo le sue parole (larga quanto le sue righe
se non andavano a capo), con le sue interruzioni di riga (Shift+Invio) e ogni parola con il proprio
stile. Invio lo riscrive come un unico blocco dal punto in cui iniziava, a capo alla stessa
larghezza: modificarlo più volte, salvare e riaprire il file non lo spostano.</p>
<ul>
<li>Trascina una maniglia laterale per cambiare la larghezza, o il contorno per spostarlo.</li>
<li>Alt+doppio clic modifica ancora una sola riga.</li>
<li>Se lo sposti con Modifica oggetti, resta un unico blocco.</li>
<li>Un oscuramento applicato su alcune sue parole trasforma il resto in normale testo della
pagina.</li>
</ul>
<p class="tip">Il testo aggiunto con KanzonasPDF 1.9 o versioni precedenti, o con altri programmi,
si modifica come prima: un paragrafo o una riga.</p>
<h3 id="edittext-3">Cambia il font o la dimensione di una riga</h3>
<ol>
<li>Con lo strumento Modifica testo, fai doppio clic sulla riga. Proprietà mostra lo stile del
testo nel punto del cursore.</li>
<li>Cambia lì <b>Dimensione carattere</b>, <b>Grassetto</b> o <b>Corsivo</b>. La modifica si applica
alle parole selezionate nella casella (che restano selezionate), oppure a tutto il testo quando non
c'è nulla di selezionato.</li>
<li>Premi Invio, che tu abbia cambiato il testo o no.</li>
</ol>
<p>Oppure fai un solo clic sulla riga, e Proprietà la cambia tutta. Un font scelto lì si applica a
tutta la riga.</p>
<p>La scelta vale solo per quella riga: la riga successiva che apri riprende il proprio font e la
propria dimensione (<b>Mantieni il carattere della riga</b> / <b>Mantieni la dimensione della
riga</b>).</p>
<p class="tip">Scelti prima di aprire una riga, un font o una dimensione sono quelli di Testo nuovo,
per il testo che aggiungi.</p>
<h3 id="edittext-4">Elimina testo</h3>
<p class="shortcut">Canc</p>
<ol>
<li>Con lo strumento Modifica testo, fai clic sul testo.</li>
<li>Premi Canc (o pulsante destro sul testo &gt; <b>Elimina</b>).</li>
</ol>
<p>Oppure selezionalo con lo strumento Modifica oggetti e premi Canc (vedi
<a href="#editobjects">Modificare gli oggetti del PDF</a>).</p>
<p>Sparisce l'intero paragrafo, tutte le righe che hai aggiunto in una volta; immagini e linee sotto
di esso restano. Ctrl+Z lo ripristina.</p>
<h3 id="edittext-5">Modifica un paragrafo</h3>
<ol>
<li>Scegli lo strumento Modifica testo (Ctrl+E). Il contorno tratteggiato sotto il puntatore mostra
cosa modifica un doppio clic: un intero paragrafo o una sola riga (tieni premuto Alt per una
riga).</li>
<li>Fai doppio clic in un punto qualsiasi di un paragrafo. L'intero paragrafo si apre in una
casella della sua larghezza, con il cursore sulla parola su cui hai fatto clic.</li>
<li>Scrivi. Le parole vanno di nuovo a capo mentre scrivi, come in Word; Shift+Invio inizia un
nuovo paragrafo.</li>
<li>Premi Invio.</li>
</ol>
<p>Il paragrafo viene riscritto con il suo font, la dimensione, il colore e l'interlinea.
Mantiene:</p>
<ul>
<li>l'allineamento: a sinistra, a destra, centrato o giustificato;</li>
<li>una prima riga rientrata (un rientro) o sporgente (il rientro sporgente di un paragrafo
numerato);</li>
<li>il numero o il punto elenco di una voce di elenco, dov'è (il suo testo viene riscritto);</li>
<li>lo stile di ogni parola, durante la modifica e il ritorno a capo: font, dimensione,
grassetto, corsivo, colore, sottolineatura e barrato. La casella li mostra come nella
pagina.</li>
</ul>
<p>Una parola divisa da un trattino a fine riga viene riunita quando il dizionario conosce la
parola intera (spe-/cification); una parola composta con trattino (self-/consolidating) mantiene il
trattino.</p>
<p>Trascina una maniglia laterale per renderlo più largo o più stretto, o il contorno per spostarlo.
I collegamenti sopra di esso si spostano insieme; evidenziazioni e sottolineature disegnate nella
pagina restano dov'erano, perché le parole si sono spostate al suo interno.</p>
<p class="tip">Un paragrafo che si allunga cresce verso il basso; non spinge in giù ciò che c'è
sotto. Se ora si sovrappone ad altro testo o supera il fondo della pagina, la barra di stato lo
segnala (Ctrl+Z lo annulla).</p>
<h3 id="edittext-6">Grassetto, corsivo, sottolineato e colore per singole parole</h3>
<p class="where">I pulsanti sopra la casella, durante la modifica; Proprietà</p>
<ol>
<li>Durante la modifica (un paragrafo, una riga o nuovo testo), seleziona le parole.</li>
<li>Fai clic su un pulsante sopra la casella. Premilo di nuovo per togliere lo stile.</li>
</ol>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasti</th><th>Comando</th></tr>
<tr><td>Ctrl+B</td><td><b>Grassetto</b></td></tr>
<tr><td>Ctrl+I</td><td><b>Corsivo</b></td></tr>
<tr><td>Ctrl+U</td><td><b>Sottolineato</b></td></tr>
<tr><td>Ctrl+]</td><td><b>Testo più grande</b>, un punto alla volta</td></tr>
<tr><td>Ctrl+[</td><td><b>Testo più piccolo</b>, un punto alla volta</td></tr>
</table>
<p>Gli altri pulsanti:</p>
<ul>
<li><b>Barrato</b>.</li>
<li><b>Colore testo</b>.</li>
<li><b>Sfondo del testo</b> (ab): le parole evidenziate nella pagina stessa (vedi
<a href="#kinds">Annotazione o contenuto della pagina</a>).</li>
</ul>
<p>Una riga con parole più grandi scende quanto serve, così non si sovrappongono alla riga sopra.
Uno stile che hanno tutte le parole selezionate appare premuto. Senza nulla di selezionato, un
pulsante imposta lo stile di ciò che scrivi dopo. Il testo scritto accanto a una parola prende lo
stile di quella parola; il testo scritto in una casella vuota prende lo stile principale del
paragrafo.</p>
<p>Proprietà fa lo stesso mentre la casella è aperta: <b>Grassetto</b>, <b>Corsivo</b>,
<b>Sottolinea</b>, <b>Barrato</b>, <b>Dimensione carattere</b>, <b>Colore testo</b> e <b>Sfondo
del testo</b> (e, per il testo nuovo, il <b>Carattere</b>) cambiano le parole selezionate, che
restano selezionate, o tutto il testo della casella quando non c'è nulla di selezionato. Proprietà
mostra lo stile delle parole selezionate. Non cambiano le impostazioni dello strumento per il
testo successivo.</p>
<h3 id="edittext-bold">Font in grassetto e in corsivo</h3>
<p>Grassetto e corsivo mantengono il font della riga:</p>
<ul>
<li>Si usa il vero grassetto o corsivo della stessa famiglia quando è incorporato nel PDF o
installato su questo computer (Arial Bold per Arial, Times New Roman Italic per Times New
Roman...).</li>
<li>Quando nessuno dei due lo ha, lo stesso identico font viene disegnato più spesso (grassetto) o
inclinato (corsivo), come fa Word per un font senza grassetto o corsivo.</li>
<li>Solo i caratteri che il font non sa scrivere affatto passano a un altro font, una parola alla
volta.</li>
</ul>
<p class="tip">Togliere il grassetto da una parola scritta in un font grassetto richiede lo stile
normale di quel font (incorporato o installato); senza di esso la parola resta in grassetto.</p>
<h3 id="edittext-underline">Linee di sottolineatura e di barratura</h3>
<p>Sottolineature e barrature vengono disegnate nella pagina nel colore delle parole, una linea per
ogni riga di testo. Si spostano e vanno a capo con le loro parole quando il paragrafo viene
modificato di nuovo.</p>
<p>Una linea sottile disegnata appena sotto (o attraverso) una serie di parole e lunga quanto esse,
come l'esportazione PDF di Word scrive le sottolineature, viene letta come loro sottolineatura. Una
linea più lunga, il bordo di una tabella o la riga di un cartiglio restano dove sono.</p>
<h3 id="edittext-7">Cosa conta come paragrafo</h3>
<p>Righe di una sola dimensione, una sotto l'altra con un'interlinea regolare, allineate su un lato
(o centrate), che vanno a capo come testo continuo.</p>
<ul>
<li>Un paragrafo termina con la sua ultima riga corta, quindi i passaggi numerati e i paragrafi
senza spazio tra loro sono ciascuno a sé.</li>
<li>Una riga che inizia con un numero o un punto elenco ("2.", "(b)", "1.Turn", un simbolo) ne
inizia uno nuovo.</li>
</ul>
<p>Tutto il resto si modifica una riga alla volta:</p>
<ul>
<li>righe singole;</li>
<li>etichette dei disegni, cartigli e testo delle quote;</li>
<li>celle di tabelle e di abachi;</li>
<li>una colonna accanto a un'altra colonna;</li>
<li>un titolo (la sua dimensione è diversa da quella del testo sotto);</li>
<li>le voci di elenco, ciascuna a sé (anche un elenco di voci di una riga i cui punti elenco sono
disegnati, dove ogni riga è una frase a sé);</li>
<li>testo scansionato e testo girato di lato, e pagine ruotate.</li>
</ul>
<h3 id="edittext-8">Modifica una sola riga</h3>
<ol>
<li>Fai <b>Alt+doppio clic</b> su una riga per modificare solo quella riga, anche dentro un
paragrafo. Il cursore va dove hai fatto clic, e la riga riceve un contorno tratteggiato con
maniglie, come un oggetto selezionato.</li>
<li>Scrivi la modifica. Shift+Invio inizia una nuova riga.</li>
<li>Premi Invio (o fai clic altrove) per terminare, o Esc per annullare.</li>
</ol>
<ul>
<li>Trascina il contorno per spostare il testo; trascina una maniglia per cambiare la larghezza a
cui va a capo il testo (le lettere mantengono la loro dimensione).</li>
<li>Anche il salvataggio, la chiusura del documento, Annulla o un cambio di pagina terminano una
modifica in corso, così il testo scritto non va mai perso.</li>
<li>Il testo di lato (girato sulla pagina, o su una pagina ruotata) si apre in una casella diritta
sopra il centro della riga, così è facile scrivere, con il cursore nel punto della riga in cui hai
fatto clic; quando hai finito il testo resta girato sulla pagina.</li>
<li>Evidenziazioni, sottolineature, barrature, commenti e note su quella riga si spostano con
essa.</li>
<li>Le parole che la pagina disegna invisibili (le parole di un livello OCR in una riga, una parola
nascosta) restano invisibili quando la loro riga o il loro paragrafo viene modificato, trascinato,
cambiato da <b>Modifica &gt; Sostituisci testo...</b> o spostato con un disegno; la casella le
mostra sbiadite. Le parole trasparenti mantengono la loro opacità.</li>
</ul>
<p><b>Premi sul testo e trascina</b> per spostarlo senza aprirlo: si sposta il suo paragrafo, come
lo seleziona un clic, e testo e font restano come sono, così come lo stile e la sottolineatura di
ogni parola.</p>
<p class="tip">Una riga di una pagina che ha ancora segni di oscuramento non applicati non si può
modificare finché non li applichi o li rimuovi.</p>
<h3 id="edittext-characters">Quale font viene usato</h3>
<p>Per il testo che scrivi o modifichi:</p>
<ul>
<li>Si usa il font originale quando è incorporato o installato e contiene tutti i caratteri che hai
scritto.</li>
<li>Altrimenti il font standard più simile, o, per i caratteri che questi non sanno scrivere (greco
come &Omega; &Delta;, simboli, cinese e altre scritture), un font Unicode integrato.</li>
<li>Se nessun font ha un simbolo che hai scritto o che proveniva dal PDF (un segno meno, un simbolo
di diametro, uno spazio stretto invisibile...), si prova un font installato più completo come
Segoe UI, poi si usa un carattere simile (- per il segno meno, &Oslash; per il simbolo di diametro,
uno spazio normale per uno invisibile).</li>
<li>Le caselle e gli elenchi puntati di un documento Word in Wingdings restano quello che sono:
scritti in Wingdings se è installato, altrimenti come lo stesso simbolo in un altro carattere
(&#10065; per la sua casella), mai come la lettera con cui Word li memorizza (una "q").</li>
<li>I caratteri che non si possono scrivere affatto, come le emoji, vengono indicati in un
messaggio, e non viene cambiato nulla.</li>
</ul>
<p>Vengono salvate solo le lettere usate, così i file restano piccoli. La barra di stato indica
quale font è stato usato.</p>
<h3 id="edittext-12">Arabo, persiano, urdu ed ebraico</h3>
<p>Il testo scritto da destra a sinistra si modifica, si sposta e si aggiunge come qualsiasi altro
testo: le lettere si uniscono come le unisce la lingua, e ogni paragrafo prende la direzione dalla
sua prima lettera che ne ha una.</p>
<ul>
<li>Un paragrafo in persiano si legge da destra a sinistra ed è allineato a destra. Mentre
scrivi, il riquadro cresce verso sinistra: l'estremità destra della riga resta dov'è, come sarà
sulla pagina.</li>
<li>Uno in inglese con qualche parola araba si legge da sinistra a destra, con le parole arabe nel
loro ordine.</li>
</ul>
<p>Per girare un paragrafo nell'altro verso, fai clic destro su di esso mentre lo modifichi e
seleziona o deseleziona <b>Da destra a sinistra</b> (il menu lo mostra solo per testo con quelle
lettere).</p>
<p>Quel testo si copia e Trova lo trova come l'hai scritto.</p>
<h3 id="edittext-13">Pagine scansionate</h3>
<p>Una pagina scansionata è un'immagine del foglio con il testo riconosciuto sopra, dall'OCR dello
scanner o da <b>Strumenti &gt; Riconosci testo (OCR)...</b>. Modifica testo, Trova e sostituisci e
lo spostamento di una riga cambiano anche l'immagine:</p>
<ul>
<li>Le vecchie parole vengono coperte con il colore della carta.</li>
<li>Il nuovo testo viene scritto in modo da somigliare alla scansione. KanzonasPDF disegna le
vecchie parole in ogni font standard e nei font installati più comuni (Arial, Calibri, Times New
Roman, Courier New e altri), normale, grassetto e corsivo, le confronta con le lettere scansionate e
usa il più simile, alla dimensione e sulla linea di base adatte, nel colore dell'inchiostro della
scansione (grigio, blu...).</li>
<li>Le lettere strette o larghe, come le maiuscole condensate di un timbro con la data, sono
scritte nel font alla loro stessa altezza, ristrette o allargate perché la nuova riga sia lunga
quanto la vecchia. Anche l'editor mostra il testo ristretto, e la barra di stato indica la
larghezza ("Adattato alla scansione: Helvetica Grassetto, 19 pt, al 66% di larghezza...").</li>
<li>L'editor si apre in quel font e in quella dimensione, e la barra di stato indica cosa è stato
abbinato ("Adattato alla scansione: Helvetica Bold, 11 pt"). Un font o una dimensione scelti in
Proprietà hanno comunque la precedenza.</li>
<li>Le linee di modulo sotto il testo e il testo delle righe sopra e sotto restano come sono. Una
casella di controllo con cui inizia il testo della scansione resta nell'immagine finché il nuovo
testo inizia ancora con essa.</li>
</ul>
<p>La nuova riga è vero testo: ricerca, copia e Modifica testo funzionano su di essa, e modificarla
di nuovo mantiene il suo font.</p>
<p class="tip">Il carattere tipografico scansionato non si può riconoscere da un'immagine, quindi il
risultato è il font disponibile più simile. Se il testo riconosciuto non corrisponde alle lettere
(l'OCR le ha lette male), si usa Helvetica alla dimensione delle lettere, e la barra di stato lo
segnala.</p>


<h2 id="measure">Misurazioni</h2>
<p class="intro">Misura lunghezze, aree, angoli e volumi alla scala del disegno, conta i simboli,
dai un nome agli spazi e somma il computo in un riepilogo o in una cartella di lavoro Excel.</p>
<h3 id="measure-scale">Imposta la scala</h3>
<p class="where">Misure &gt; Imposta scala...; Misure &gt; Calibra metro a nastro; fai clic sulla
scala in scheda Misure &gt; Scala della pagina, o sulla barra di stato</p>
<p>Imposta prima la scala del disegno, in uno di questi due modi:</p>
<ul>
<li><b>Misure &gt; Imposta scala...</b>: scegli una scala predefinita, come 1/4" = 1'-0" o
1:100.</li>
<li><b>Misure &gt; Calibra metro a nastro</b> (Calibra sulla barra multifunzione): trascina lungo
una dimensione nota e digita la sua lunghezza reale.</li>
</ul>
<p>KanzonasPDF legge le note di scala scritte sulla tavola (SCALE: 1/4" = 1'-0", 1" = 20', 1:50,
NTS, nel cartiglio o sotto i titoli dei dettagli). Imposta scala le propone come <b>Scala indicata
sulla tavola</b>, già scelta per te quando il cartiglio ne ha una, e la barra di stato riporta ciò
che dice la tavola finché non è impostata nessuna scala.</p>
<p>La scala di una pagina la accompagna: le copie fatte con Duplica pagine, Copia pagine e Incolla,
Estrai pagine, Inserisci pagine da file e Combina file la mantengono.</p>
<h3 id="measure-page-scale">La scala della pagina</h3>
<p class="where">Scheda Misure &gt; Scala della pagina; la destra della barra di stato</p>
<p>La scala della pagina corrente è sempre visibile: in caratteri grandi sotto "Imposta scala" nel
gruppo <b>Scala della pagina</b> della scheda Misure (1/4" = 1'-0", 1:100...), e in grassetto a
destra della barra di stato. Fai clic su uno dei due per aprire Imposta scala. Entrambi seguono la
pagina in cui ti trovi e cambiano non appena una scala viene impostata, calibrata o annullata.</p>
<p>Una pagina senza scala mostra lì <b>Scala non impostata</b> in rosso, e le sue misure sono nelle
dimensioni del foglio (pollici sulla tavola). La prima misurazione su una pagina così (una volta
per pagina) mostra anche un banner sopra la pagina che lo segnala, con un pulsante <b>Imposta
scala...</b>; scompare quando la pagina riceve una scala, o con il suo pulsante di chiusura.</p>
<p class="tip">Conteggio e Angolo non dipendono dalla scala e non fanno comparire il banner.</p>
<h3 id="measure-2">Mostra barra della scala</h3>
<p class="where">Visualizza &gt; Mostra barra della scala; Misure &gt; Mostra barra della scala; la
piccola icona accanto a "Imposta scala" in scheda Misure &gt; Scala della pagina; Preferenze &gt;
Pagine e visualizzazione</p>
<p>Disegna una scala grafica in basso a sinistra di ogni pagina che ha una scala: segmenti alternati
bianchi e neri con numeri tondi nelle unità del disegno (0 5' 10' 15' 20' per piedi e pollici,
0 1 2 3 4 m per i metri; i millimetri passano ai metri per le lunghezze grandi).</p>
<ul>
<li>Sceglie una lunghezza adatta allo zoom, così resta di una dimensione utile mentre ingrandisci e
riduci.</li>
<li>Si trova su una piastra propria, così si legge su disegni chiari e scuri (scura in modalità
notte).</li>
<li>È solo a schermo: non viene mai stampata, esportata o salvata nel file.</li>
</ul>
<p>La tua scelta viene ricordata.</p>
<h3 id="measure-3">Leggi le scale dai cartigli</h3>
<p class="where">Misure &gt; Leggi le scale dai cartigli; scheda Misure &gt; Scala e aggancio</p>
<p>Per un intero set in una volta: ogni pagina riceve la scala indicata dal proprio cartiglio. Le
pagine segnate come non in scala o senza nota restano come sono e vengono elencate.</p>
<p class="tip">Fidati ma verifica: una tavola stampata in formato ridotto (una 24x36 su carta 11x17)
riporta ancora la scala originale, e niente sulla pagina lo rivela. Misura una dimensione nota dopo
aver letto le scale, e usa Calibra metro a nastro se non torna.</p>
<h3 id="measure-4">Lunghezza</h3>
<p class="shortcut">Shift+M</p>
<p class="where">Menu Misure; scheda Misure &gt; Misure; Strumenti &gt; Misure</p>
<p>Gli strumenti di misura principali:</p>
<ul>
<li><b>Misure &gt; Lunghezza</b> (Shift+M): trascina da un punto all'altro.</li>
<li><b>Misure &gt; Lunghezza polilinea</b>: fai clic sui punti lungo un percorso, poi fai doppio
clic o premi Invio.</li>
<li><b>Misure &gt; Area</b> (Shift+A), con il suo perimetro: fai clic sui vertici, poi fai doppio
clic o premi Invio.</li>
<li><b>Misure &gt; Conteggio</b> (Shift+C): fai clic su ogni elemento, in gruppi con nome (vedi
<a href="#measure-7">Conteggio</a>).</li>
</ul>
<p>I valori si aggiornano quando modifichi l'annotazione o cambi la scala.</p>
<h3 id="measure-5">Area della parete da una lunghezza</h3>
<p class="where">Proprietà &gt; Altezza, per una Lunghezza o una Lunghezza polilinea</p>
<ol>
<li>Scegli Lunghezza o Lunghezza polilinea (per le lunghezze successive), o seleziona una
lunghezza.</li>
<li>Imposta la sua <b>Altezza</b> in Proprietà, nell'unità della scala della pagina (piedi quando
la scala è in piedi e pollici). All'inizio è "nessuna".</li>
</ol>
<p>Con un'altezza, la misura mostra anche l'area della parete (lunghezza &times; altezza: "Area
parete 120.00 sq ft"), per cartongesso, pittura, isolamento o muratura. Il Riepilogo misure e il
computo in Excel la elencano come <b>Area parete</b> a sé accanto alla lunghezza.</p>
<h3 id="measure-6">Discese e risalite sui percorsi</h3>
<p class="where">Clic destro su una Lunghezza polilinea selezionata, vicino a uno dei suoi
punti</p>
<p>Per tubi, cavi e tubazioni, una Lunghezza polilinea può contare i tratti verticali che la pianta
non mostra.</p>
<ol>
<li>Seleziona la Lunghezza polilinea.</li>
<li>Fai clic destro vicino a uno dei suoi punti e scegli <b>Aggiungi discesa o risalita...</b>.</li>
<li>Digita la lunghezza verticale (12'-6", o un numero nell'unità della pagina).</li>
</ol>
<p>Ognuna è indicata al suo punto ("Discesa 10.00 ft"), e la misura mostra il totale con esse
("27.00 ft, comprese 2 discese, 12.00 ft"). Il Riepilogo misure, il computo in Excel e le legende
contano il totale.</p>
<ul>
<li>Fai clic destro di nuovo vicino al punto per <b>Cambia questa discesa...</b> o <b>Rimuovi
questa discesa</b>.</li>
<li>Restano ai loro punti quando il percorso viene spostato, copiato o ruotato.</li>
<li>Imposta come predefinito non le passa alle Lunghezze polilinea successive.</li>
</ul>
<h3 id="measure-7">Conteggio</h3>
<p class="shortcut">Shift+C</p>
<p class="where">Misure &gt; Conteggio; scheda Misure &gt; Misure; Strumenti &gt; Misure</p>
<ol>
<li>Scegli <b>Misure &gt; Conteggio</b>.</li>
<li>Preparalo in Proprietà (sotto).</li>
<li>Fai clic su ogni elemento. Ogni clic mette un indicatore con il numero successivo del suo
gruppo.</li>
</ol>
<p>Con lo strumento Conteggio scelto, Proprietà ha:</p>
<ul>
<li><b>Gruppo</b>: scegli uno dei gruppi del documento o scrivi un nome, come Rilevatori di fumo.
Gli indicatori di un gruppo sono numerati insieme e sommati insieme nel Riepilogo misure e nelle
legende.</li>
<li><b>Nuovo conteggio</b>: il gruppo successivo, Conteggio 2 in poi, il cui primo indicatore è
l'1, in un colore che nessun gruppo del documento ha ancora; cambialo se vuoi.</li>
<li><b>Mantieni i numeri in ordine</b>, attivo a meno che non lo disattivi: eliminando un
indicatore, o spostandolo in un altro gruppo, gli altri del suo gruppo vengono numerati di nuovo
1, 2, 3..., su tutte le pagine, in un solo passo di annullamento. Disattivato, il buco resta e il
prossimo indicatore prende il numero dopo il più alto.</li>
<li><b>Livello</b>: il livello su cui vanno gli indicatori: Come dice la scheda Livelli, Nessun
livello, uno dei livelli del documento o Nuovo livello...</li>
</ul>
<p>Scegliendo un gruppo che il documento ha già, i prossimi indicatori prendono il livello, il
colore, la dimensione del testo e l'opacità dei suoi indicatori, così una lista a cui torni ha lo
stesso aspetto. Gli indicatori che metti non restano selezionati, così Proprietà continua a
mostrare tutto questo mentre fai clic.</p>
<h3 id="measure-renumber">Cambiare e rinumerare gli indicatori di Conteggio</h3>
<p>Proprietà mostra anche il gruppo e il numero del prossimo indicatore. Quando i numeri del gruppo
hanno buchi o ripetizioni (un indicatore eliminato con Mantieni i numeri in ordine disattivato o in
un altro visualizzatore PDF, un numero scritto due volte, un file precedente alla 1.15.9), dice
quali ("Numeri di Conteggio 1 mancanti: 4, 9; usati più di una volta: 3"), con <b>Rinumera</b>
accanto per numerare di nuovo il gruppo 1, 2, 3... (Ctrl+Z annulla).</p>
<p>Per cambiare un indicatore, fai clic su di esso con Seleziona. Poi cambia:</p>
<ul>
<li>il suo Gruppo (prende il numero successivo del nuovo gruppo);</li>
<li>il suo <b>Numero</b> (con Mantieni i numeri in ordine attivo, gli altri del suo gruppo salgono
o scendono per fargli posto);</li>
<li>il suo Livello, il colore e la dimensione.</li>
</ul>
<p>Clic destro su un indicatore &gt; <b>Rinumera il gruppo</b> numera di nuovo il suo gruppo 1, 2,
3... senza buchi.</p>
<p>Un indicatore di Conteggio copiato con Duplica (Ctrl+D) o con copia e incolla prende il numero
successivo del suo gruppo, e così gli indicatori delle pagine copiate con Duplica pagine, o con
Copia pagine e Incolla pagine dopo quelle selezionate. Le pagine tagliate con Taglia pagine e
incollate di nuovo tengono i loro numeri, come le pagine di un altro documento i cui gruppi questo
non ha.</p>
<p>Un indicatore selezionato mostra un riquadro tratteggiato attorno a sé e al suo numero (trattini
blu su bianco, così si vede anche su un indicatore blu).</p>
<h3 id="measure-8">Trova simili</h3>
<p class="where">Misure &gt; Trova simili; scheda Misure &gt; Altro</p>
<p>Conta un simbolo al posto tuo, come VisualSearch di Bluebeam.</p>
<ol>
<li>Scegli <b>Misure &gt; Trova simili</b>.</li>
<li>Trascina un riquadro stretto attorno a un simbolo (un apparecchio illuminante, una presa, uno
sprinkler).</li>
<li>Scegli dove cercare (<b>Questa pagina</b>, o tutte le pagine: <b>Tutte le 12 pagine</b> in un
documento di 12 pagine), il gruppo di Conteggio in cui <b>Contare come</b> (ne viene proposto uno
nuovo, o scegline uno del documento), la <b>Sensibilità</b> (da 50 a 99%, 80% all'inizio; meno ne
trova di più, e più che non sono uguali) e se trovarlo <b>Anche ruotato di un quarto, mezzo o tre
quarti di giro</b>.</li>
<li>Fai clic su <b>Trova</b>.</li>
</ol>
<p>KanzonasPDF guarda ogni pagina com'è disegnata, senza le annotazioni, una pagina alla volta. Una
finestra mostra a che punto è, e <b>Interrompi</b> la ferma: allora non viene messo nulla. Mette un
indicatore di Conteggio su ogni corrispondenza, numerato dal numero più alto del gruppo, in un solo
passaggio.</p>
<ul>
<li>Un simbolo su cui il gruppo ha già un indicatore non viene contato due volte, quindi puoi
cercare di nuovo con un'altra sensibilità.</li>
<li>Funziona anche con disegni scansionati; un riquadro vuoto non trova nulla.</li>
<li>Confronta immagini, quindi un simbolo disegnato a un'altra dimensione non viene trovato.</li>
</ul>
<p class="tip"><b>Controllali prima di tenerli</b>: elimina quelli che non sono il simbolo, o premi
Ctrl+Z per toglierli tutti.</p>
<h3 id="measure-9">Quota</h3>
<p class="shortcut">Shift+D</p>
<p class="where">Misure &gt; Quota; scheda Misure &gt; Altro; scheda CAD &gt; Misure</p>
<p>Come la quota di Bluebeam e la quota allineata di AutoCAD.</p>
<ol>
<li>Scegli <b>Misure &gt; Quota</b>.</li>
<li>Fai clic sui due punti da misurare.</li>
<li>Sposta il puntatore e fai clic dove va la linea di quota.</li>
</ol>
<p>Nella modalità mouse Standard puoi anche trascinare dal primo punto al secondo, poi fare clic.
Esc annulla.</p>
<p>Disegna due linee di estensione dai punti, una linea di quota con le frecce tra di esse e la
lunghezza sopra la linea, nella scala e nell'unità della pagina, come la misura Lunghezza. Il testo
si legge diritto anche sulle pagine ruotate.</p>
<ul>
<li>Trascina i suoi punti di presa per modificarla: i due punti misurati (misurata di nuovo) o il
punto di presa al centro della linea di quota (più vicina o più lontana dai punti).</li>
<li>Colore della linea, spessore, <b>Punta freccia</b> (chiusa, aperta, barra, punto o nessuna) e
dimensione del testo sono in Proprietà.</li>
</ul>
<p>È una linea di quota PDF standard, quindi anche gli altri visualizzatori PDF la mostrano.</p>
<h3 id="measure-more">Angolo, Raggio, Perimetro e Volume</h3>
<p class="where">Menu Misure; scheda Misure &gt; Altro; Strumenti &gt; Misure</p>
<ul>
<li><b>Misure &gt; Angolo</b>: fai clic su un'estremità, sul vertice, poi sull'altra estremità;
mostra l'angolo in gradi.</li>
<li><b>Misure &gt; Raggio</b>: trascina dal centro di un cerchio al suo bordo; disegna il cerchio e
mostra il raggio (R) e il diametro (&Oslash;).</li>
<li><b>Misure &gt; Perimetro</b>: fai clic sui vertici, poi fai doppio clic o premi Invio; mostra
la lunghezza del contorno.</li>
<li><b>Misure &gt; Volume</b>: fai clic sui vertici dell'area, poi fai doppio clic o premi Invio;
mostra area &times; profondità. Imposta la <b>Profondità</b> nel pannello Proprietà, nell'unità
della scala della pagina (piedi quando la scala è in piedi e pollici); cambiarla aggiorna la misura
selezionata.</li>
</ul>
<h3 id="measure-11">Ritaglio</h3>
<p class="where">Misure &gt; Ritaglio; scheda Misure &gt; Altro; clic destro su un'Area o un Volume
selezionato &gt; Aggiungi ritaglio</p>
<p>Toglie un'apertura da un'Area o un Volume, come il vano di una scala da un solaio, finestre e
porte da una parete o un pilastro da una soletta.</p>
<ol>
<li>Seleziona l'Area o il Volume.</li>
<li>Scegli <b>Misure &gt; Ritaglio</b>, o fai clic destro sulla misura &gt; <b>Aggiungi
ritaglio</b>.</li>
<li>Fai clic sui vertici dell'apertura, poi fai doppio clic o premi Invio. Disegnane quanti ne
servono; ognuno va in quella misura.</li>
</ol>
<p>Senza nulla di selezionato, un ritaglio va nell'Area o nel Volume in cui è disegnato.</p>
<p>La misura mostra allora la sua area <b>netta</b> (o il volume netto), con una riga che dice cosa
è stato tolto da cosa ("2 ritagli da 1,200 sq ft"), e il Riepilogo misure e le legende sommano i
valori netti.</p>
<ul>
<li>I ritagli disegnati uno sull'altro o oltre il bordo della misura vengono tolti una sola volta,
e solo dove la coprono.</li>
<li>Un contorno che si incrocia (un angolo trascinato sopra un altro lato) misura tutto ciò che
riempie.</li>
<li>Un ritaglio fa parte della sua misura: si sposta, si copia, si capovolge, si annulla e si salva
con essa, e il riempimento della misura lo lascia vuoto.</li>
<li>Per rimetterlo, fai clic destro al suo interno &gt; <b>Rimuovi questo ritaglio</b>, o
<b>Rimuovi tutti i ritagli</b>.</li>
</ul>
<p>Gli altri visualizzatori PDF mostrano la misura con le sue aperture e il valore netto nel suo
commento (uno che ridisegna le annotazioni da zero la mostra senza).</p>
<h3 id="measure-12">Riepilogo misure</h3>
<p class="where">Misure &gt; Riepilogo misure...; scheda Misure &gt; Scala e aggancio</p>
<p>Somma tutto: ogni tipo di misura e ogni gruppo di Conteggio, con le pagine in cui si trova,
quanti sono e il totale (aree e volumi al netto dei loro ritagli).</p>
<ul>
<li><b>Esporta CSV...</b> salva quella tabella.</li>
<li><b>Esporta Excel...</b> salva tutto il computo come una cartella di lavoro Excel (.xlsx),
l'inizio di un computo metrico.</li>
</ul>
<p>La cartella di lavoro ha quattro fogli:</p>
<ul>
<li><b>Riepilogo</b>: la stessa tabella.</li>
<li><b>Per tavola</b>: ogni pagina, chiamata con la sua etichetta di pagina se ne ha una, con le
sue misure per tipo e gruppo di Conteggio, le quantità e le unità, e un subtotale per ogni
unità.</li>
<li><b>Per spazio</b>: lo stesso per ogni Spazio, in tutte le tavole, e ciò che non è in nessuno
spazio.</li>
<li><b>Elementi</b>: ogni misura su una riga (tavola, spazio, tipo, gruppo, oggetto, quantità e
unità), con i filtri attivi, per una tabella pivot o il tuo computo.</li>
</ul>
<p>I subtotali sono formule, quindi una quantità cambiata in Excel li cambia. I nomi presi dal PDF
(spazi, gruppi, oggetti) sono scritti come testo, mai come formule.</p>
<h3 id="measure-13">Una quantità per conteggio, e sfrido</h3>
<p class="where">Proprietà &gt; Quantità e sfrido..., con lo strumento Conteggio scelto o un
indicatore selezionato</p>
<ol>
<li>Scegli lo strumento Conteggio, o seleziona un indicatore.</li>
<li>Fai clic su <b>Quantità e sfrido...</b> in Proprietà.</li>
<li>Elenca cosa rappresenta ogni elemento contato del suo gruppo: ogni articolo con la sua quantità
per conteggio e la sua unità (ogni apparecchio = 2 Scatola pz + 1 Cavo pz).</li>
<li>Imposta una percentuale di <b>Sfrido / extra</b> per il gruppo.</li>
</ol>
<p>Lunghezze, Lunghezze polilinea, Aree, Perimetri e Volumi hanno il proprio <b>Sfrido / extra</b>
in Proprietà.</p>
<p>Il Riepilogo misure e il computo in Excel mostrano allora i conteggi, una riga per ogni articolo
con la quantità risultante (8 Scatola pz per 4 apparecchi) e una colonna <b>Con sfrido</b> con lo
sfrido aggiunto. L'impostazione di un gruppo è salvata nel PDF, e Ctrl+Z annulla una sua
modifica.</p>
<h3 id="measure-14">Pendenza per le aree di copertura</h3>
<p class="where">Proprietà &gt; Pendenza, per un'Area</p>
<ol>
<li>Seleziona l'Area.</li>
<li>In Proprietà, digita la pendenza della copertura in <b>Pendenza</b>, come alzata su base (6:12,
6/12) o in gradi (30&deg;), e premi Invio.</li>
</ol>
<p>L'area che mostra, somma ed esporta è allora l'area inclinata, calcolata dalla sua area in
pianta (al netto dei ritagli). L'etichetta le dice entrambe ("Inclinata 1,341.64 sq ft", "In
pianta 1,200.00 sq ft a 6:12").</p>
<p>Lasciala vuota per un'area piana.</p>
<h3 id="measure-15">Spazio</h3>
<p class="where">Misure &gt; Spazio; scheda Misure &gt; Altro; scheda CAD &gt; Misure</p>
<p>Un'area con un nome in una tavola (una stanza, una zona, un piano), come gli Spaces di
Bluebeam.</p>
<ol>
<li>Scegli <b>Misure &gt; Spazio</b>.</li>
<li>Fai clic su ogni angolo, poi fai doppio clic o premi Invio.</li>
<li>Digita il suo nome (viene proposto Spazio 1, Spazio 2...).</li>
</ol>
<p>È un poligono blu trasparente con il suo nome scritto dentro sullo schermo. Colore, contorno e
trasparenza sono in Proprietà, e i suoi grip spostano gli angoli come quelli di un poligono.</p>
<ul>
<li>Fai clic sul contorno per selezionarlo: un clic all'interno disegna o seleziona ciò che c'è
nella stanza.</li>
<li>Per rinominarlo, fai clic destro &gt; <b>Rinomina spazio...</b>.</li>
<li>Ogni annotazione il cui centro è dentro uno spazio appartiene a quello spazio (al più piccolo,
dove gli spazi si sovrappongono). Sposta un'annotazione dentro o fuori e il suo spazio la
segue.</li>
<li>L'Elenco annotazioni lo mostra nella colonna <b>Spazio</b> e, quando il documento ha degli
spazi, ha un elenco per mostrare le annotazioni di un solo spazio (con Tipo impostato su
Conteggio, in alto compare il suo conteggio, come "12 di 40").</li>
</ul>
<p>Gli altri programmi PDF mostrano uno spazio come un poligono con il suo nome come commento.</p>


<h2 id="pages">Pagine</h2>
<p class="intro">Ruotare, ritagliare, ingrandire, spostare, aggiungere, sostituire ed eliminare
pagine, combinare file in un unico PDF, e lavorare con i livelli e i collegamenti tra tavole.</p>
<h3 id="pages-0">Ruota pagina a sinistra / Ruota pagina a destra</h3>
<p class="shortcut">Ctrl+Shift+Meno / Ctrl+Shift+Più</p>
<p class="where">Menu Pagine; scheda Pagine &gt; Ruota</p>
<p><b>Pagine &gt; Ruota pagina a sinistra</b> ruota la pagina corrente di un quarto di giro in
senso antiorario, e <b>Pagine &gt; Ruota pagina a destra</b> di un quarto di giro in senso
orario.</p>
<h3 id="pages-1">Ritaglia pagine</h3>
<p class="where">Pagine &gt; Ritaglia pagine; scheda Pagine &gt; Ritaglia; scheda Stampa &gt;
Ritaglia; Strumenti &gt; Strumenti pagina &gt; Ritaglia pagine</p>
<ol>
<li>Scegli <b>Pagine &gt; Ritaglia pagine</b>.</li>
<li>Trascina un riquadro attorno a ciò che vuoi tenere. Si aggancia come le forme: con
<b>Aggancia alla pagina</b> attivo, agli angoli e ai bordi della pagina.</li>
<li>Scegli <b>Questa pagina</b> o <b>Tutte le pagine</b>. Sulle altre pagine lo stesso riquadro è
misurato dal loro angolo superiore sinistro.</li>
</ol>
<p>Cambia solo l'area visibile; non viene eliminato nulla. Le annotazioni restano dove sono sulla
pagina, anche quando le modifichi dopo.</p>
<p><b>Pagine &gt; Rimuovi ritaglio...</b> (anche nelle schede Pagine e Stampa) mostra di nuovo la
pagina intera, su questa pagina o su tutte. Ctrl+Z annulla entrambe le operazioni.</p>
<h3 id="pages-2">Aggiungi spazio attorno alla pagina...</h3>
<p class="where">Pagine &gt; Aggiungi spazio attorno alla pagina...; scheda Pagine &gt; Ritaglia
&gt; Aggiungi spazio</p>
<ol>
<li>Scegli <b>Pagine &gt; Aggiungi spazio attorno alla pagina...</b>.</li>
<li>Scrivi quanto aggiungere a <b>Sinistra</b>, in <b>Alto</b>, a <b>Destra</b> e in
<b>Basso</b>, in pollici, millimetri o punti. I lati sono quelli della pagina così come viene
mostrata.</li>
<li>Scegli le pagine: quella corrente, tutte o un elenco come 1-3, 5.</li>
</ol>
<p>La pagina si ingrandisce sui lati che hai scelto. Il disegno, le annotazioni, i collegamenti e
i campi modulo restano esattamente dove sono sulla pagina; il nuovo spazio è pagina bianca.</p>
<p>È pagina vera: ciò che ci metti (commenti, o altre tavole incollate con Cattura area per formare
un unico disegno combinato) si vede in qualsiasi programma PDF e viene stampato.</p>
<p>Ctrl+Z lo annulla; <b>Ritaglia pagine</b> toglie di nuovo lo spazio. Una pagina può misurare al
massimo 200 pollici per lato (il limite del PDF).</p>
<h3 id="page-size">Dimensioni pagina...</h3>
<p class="where">Pagine &gt; Dimensioni pagina...; scheda Pagine &gt; Ritaglia &gt;
Dimensioni</p>
<ol>
<li>Scegli <b>Pagine &gt; Dimensioni pagina...</b>.</li>
<li>Scegli un formato di carta e l'orientamento, oppure digita <b>Larghezza</b> e <b>Altezza</b>
(in pollici, millimetri o punti). Si parte dalle dimensioni della pagina corrente.</li>
<li>In <b>Mantieni il disegno</b>, scegli dove resta il disegno: <b>Centro</b>, un angolo o un
lato.</li>
<li>Scegli le pagine: quella corrente, tutte o un elenco come 1-3, 5.</li>
</ol>
<p>Nulla viene ridimensionato: il disegno, il testo, le immagini e le annotazioni mantengono le
loro dimensioni e restano insieme. Una pagina più grande riceve spazio vuoto intorno, come con
Aggiungi spazio attorno alla pagina; una più piccola nasconde ciò che resta fuori, come Ritaglia
pagine (<b>Pagine &gt; Rimuovi ritaglio...</b> lo mostra di nuovo). Ciò che nasconde resta nel
file: per eliminarlo davvero, usa <b>Oscura</b> e <b>Applica oscuramenti</b>.</p>
<p class="tip">Per dare un'altra dimensione a una pagina nuova, inseriscila con <b>Inserisci pagina
vuota dopo la corrente</b> (prende le dimensioni della pagina corrente), poi usa Dimensioni pagina
su di essa. Ctrl+Z annulla un cambio di dimensioni.</p>
<h3 id="pages-3">Dimensione dell'elenco pagine</h3>
<p>Trascina il bordo del pannello Pagine per allargarlo o restringerlo. Le miniature crescono e si
riducono con esso, disegnate nitide nella nuova dimensione: fino a 600 pixel di larghezza, e
strette quanto vuoi, quando il pulsante del lucchetto mostra solo Bloccato / Sbloccato.</p>
<p>Le schede che non ci stanno scorrono di lato.</p>
<h3 id="pages-4">Blocco dell'ordine delle pagine</h3>
<p class="where">Il pulsante del lucchetto sopra le miniature; Preferenze &gt; Pagine e
visualizzazione &gt; Blocca l'ordine delle pagine</p>
<p>Il blocco è attivo per impostazione predefinita e protegge l'ordine delle pagine. Finché è
bloccato, nulla sposta, aggiunge o rimuove pagine, che sia il trascinamento, il menu Pagine, la
barra multifunzione o una scorciatoia:</p>
<ul>
<li>Sposta pagina su e Sposta pagina giù;</li>
<li>Elimina pagine, Inserisci pagine e Inserisci pagina vuota;</li>
<li>Taglia, Incolla e Duplica pagine.</li>
</ul>
<p>Se ne usi uno, ti viene chiesto se sbloccare prima. Copiare, ruotare ed estrarre pagine
funziona anche con il blocco attivo.</p>
<h3 id="pages-5">Riordina</h3>
<p class="shortcut">Ctrl+Shift+Up / Ctrl+Shift+Down</p>
<p class="where">Trascina nel pannello Pagine; Pagine &gt; Sposta pagina su e Sposta pagina giù;
scheda Pagine, sotto la freccia del gruppo Organizza</p>
<ol>
<li>Sblocca l'elenco delle pagine.</li>
<li>Trascina le miniature. Più pagine selezionate si spostano insieme.</li>
</ol>
<p>Ctrl+Z annulla l'intero trascinamento. Per portare una pagina in un punto che non si vede,
tienila vicino alla parte alta o bassa dell'elenco, oppure appena sopra o sotto di esso: l'elenco
scorre, tanto più veloce quanto più ti allontani.</p>
<p><b>Pagine &gt; Sposta pagina su</b> e <b>Pagine &gt; Sposta pagina giù</b> (i tasti qui sopra)
spostano la pagina corrente di un posto.</p>
<p class="tip">Per copiare, tagliare, incollare o duplicare pagine (<b>Copia pagine</b>, <b>Taglia
pagine</b>, <b>Incolla pagine dopo quelle selezionate</b>, <b>Duplica pagine</b>), vedi
<a href="#clipboard-8">Copiare, tagliare e incollare: Pagine</a>.</p>
<h3 id="pages-6">Combina file</h3>
<p class="where">File &gt; Combina file...; scheda Pagine &gt; Crea &gt; Combina</p>
<ol>
<li>Scegli <b>File &gt; Combina file...</b>. Il documento aperto è già nell'elenco.</li>
<li>Aggiungi i PDF con <b>Aggiungi file...</b>, o trascinali nell'elenco da Esplora file.</li>
<li>Imposta l'ordine, dall'alto in basso: trascinali, o usa <b>Sposta su</b>, <b>Sposta giù</b> e
<b>Ordina per nome</b>.</li>
<li>Fai clic su <b>Combina...</b> e scegli un nome. Il PDF combinato si apre.</li>
</ol>
<p>Con <b>Aggiungi un segnalibro per ogni file</b> selezionato, ogni file riceve un segnalibro con
il suo nome e mantiene i propri segnalibri sotto di esso (ognuno porta ancora al suo punto della
pagina, con il suo stile).</p>
<p>Per i file protetti da password viene chiesta la password. I file originali non vengono
modificati, e il nuovo PDF non può sostituirne uno.</p>
<p>Combina file accetta anche immagini (JPG, PNG, TIFF, BMP, GIF, WebP): ognuna diventa una pagina,
come in Crea PDF da immagini (sotto).</p>
<h3 id="pages-images">Crea PDF da immagini...</h3>
<p class="where">File &gt; Crea PDF da immagini...; scheda Pagine &gt; Crea &gt; Da immagini</p>
<ol>
<li>Scegli <b>File &gt; Crea PDF da immagini...</b>.</li>
<li>Scegli le immagini e mettile in ordine.</li>
<li>Fai clic su <b>Crea...</b>.</li>
</ol>
<ul>
<li>Con <b>Metti ogni immagine su una pagina Letter</b> selezionato (impostazione predefinita),
ogni immagine viene adattata a una pagina Letter orientata secondo l'immagine (orizzontale per le
immagini larghe); deselezionalo perché ogni pagina abbia le dimensioni dell'immagine.</li>
<li>Le foto del telefono risultano diritte, e le foto JPEG non vengono ricompresse (nessuna perdita
di qualità).</li>
<li>Ogni pagina di una scansione TIFF multipagina diventa una pagina.</li>
</ul>
<p>Seleziona <b>Rendi le immagini ricercabili (riconoscimento del testo, OCR)</b>, qui e in Combina
file, per le immagini di testo, come scansioni e foto di documenti fatte con il telefono. Quando il
PDF si apre, il testo delle pagine create dalle immagini viene riconosciuto, come fa Riconosci
testo (OCR), e il PDF viene salvato con esso, così le sue parole si possono cercare e selezionare.
Le pagine PDF aggiunte restano come sono. La scelta viene ricordata.</p>
<h3 id="pages-8">Inserisci pagine da file</h3>
<p class="where">Pagine &gt; Inserisci pagine da file...; scheda Pagine &gt; Organizza &gt;
Inserisci file</p>
<ol>
<li>Scegli <b>Pagine &gt; Inserisci pagine da file...</b>.</li>
<li>Scegli PDF e immagini (JPG, PNG, TIFF, BMP, GIF, WebP); puoi sceglierne più di uno
insieme.</li>
<li>Scegli dove vanno: dopo la pagina corrente, alla fine o all'inizio.</li>
</ol>
<p>Entrano nell'ordine scelto, come un unico passaggio di annullamento. Ogni immagine diventa una
pagina delle dimensioni della pagina precedente, orientata secondo l'immagine. Senza nulla di
aperto, crea da essi un nuovo PDF non salvato.</p>
<h3 id="pages-9">Sostituisci pagine</h3>
<p class="where">Pagine &gt; Sostituisci pagine...; scheda Pagine, nella freccia accanto a
Estrai</p>
<p>Mette una nuova revisione delle tavole al posto delle vecchie e mantiene tutto ciò che vi era
stato aggiunto, come Sostituisci pagine di Acrobat e lo slip sheeting di Bluebeam.</p>
<ol>
<li>Scegli <b>Pagine &gt; Sostituisci pagine...</b> e scegli il PDF della nuova revisione.</li>
<li>Abbina le pagine <b>Per numeri di pagina</b> (qui le pagine 3-5 sostituite dalle pagine 1-3
del nuovo file, abbinate in ordine), oppure scegli <b>Abbina le tavole per numero di tavola</b>: i
numeri di tavola vengono letti dai cartigli di entrambi i file (come li legge Collega i richiami
alle tavole), e ogni pagina qui viene abbinata alla pagina del nuovo file che ha lo stesso
numero.</li>
<li>Controlla l'elenco. Correggi un abbinamento digitando la pagina del nuovo file in
<b>Sostituita dalla pagina</b>, o svuota il campo per lasciare la pagina com'è.</li>
<li>Fai clic su <b>Sostituisci</b>.</li>
</ol>
<p>Le pagine qui senza corrispondenza restano invariate, e le tavole del nuovo file che non
corrispondono a nessuna pagina sono elencate sotto l'elenco, così lo sai.</p>
<p>Cambia solo il disegno della pagina (il contenuto, i riquadri di pagina e la rotazione). La
pagina stessa resta, quindi restano le sue annotazioni, i collegamenti, i campi modulo, la scala e
i segnalibri, e i segnalibri e i collegamenti da altre pagine continuano a portare lì.</p>
<p>Quando una nuova pagina ha un'altra dimensione, scegli cosa succede alle annotazioni:</p>
<ul>
<li><b>Ridimensionale in base alla nuova pagina</b>: insieme al testo e allo spessore delle linee;
deformate se le proporzioni sono diverse. Un ridimensionamento uniforme adatta anche la scala di
misura della pagina e il suo nome: 1/4" = 1'-0" diventa 1/2" = 1'-0" su una tavola di dimensioni
doppie.</li>
<li><b>Mantienile nella stessa posizione</b>, misurata dall'angolo superiore sinistro.</li>
</ul>
<p>Le misure vengono ricalcolate quando ciò che misurano è cambiato (la nuova pagina ha una sua
scala, o le annotazioni sono state deformate o ridimensionate su una pagina senza scala). Un
segnalibro a un punto della pagina porta allo stesso punto del nuovo disegno, come vengono
posizionate le annotazioni.</p>
<ul>
<li>Le sottolineature e il testo dei collegamenti creati con KanzonasPDF vengono ridisegnati sul
nuovo disegno. Un collegamento su parole che nel nuovo disegno non sono nella stessa posizione (un
richiamo di tavola che si è spostato) resta dov'era e viene segnalato, così puoi controllarlo.</li>
<li>Intestazioni, piè di pagina, filigrane, sfondi e modifiche al testo scritti nel vecchio disegno
se ne vanno con esso.</li>
<li>I livelli dei nuovi disegni si uniscono ai livelli del documento (pannello Livelli), attivi o
disattivi come nel nuovo file.</li>
<li>Una pagina di sommario sostituita diventa da quel momento una pagina normale.</li>
<li>Le annotazioni delle pagine del nuovo file non vengono portate, e il nuovo file non viene
modificato.</li>
</ul>
<p>Ctrl+Z annulla l'intera sostituzione in un solo passaggio. Un documento protetto contro le
modifiche non la consente.</p>
<h3 id="pages-delete">Pagine vuote, estrarre ed eliminare</h3>
<p class="where">Menu Pagine; scheda Pagine &gt; Organizza</p>
<ul>
<li><b>Pagine &gt; Inserisci pagina vuota dopo la corrente</b> aggiunge una pagina delle stesse
dimensioni della pagina corrente.</li>
<li><b>Pagine &gt; Estrai pagine in un nuovo file...</b> salva le pagine che indichi (per esempio
3-7) come un nuovo file; non può scrivere sopra il documento stesso.</li>
<li><b>Pagine &gt; Elimina pagine</b> elimina le pagine selezionate nell'elenco delle pagine, o la
pagina corrente. Chiede conferma, e Ctrl+Z le ripristina.</li>
</ul>
<p>Un segnalibro a una pagina eliminata porta poi alla pagina successiva (o all'ultima
pagina).</p>
<h3 id="pages-11">Pannello Livelli</h3>
<p class="where">Visualizza &gt; Pannello Livelli; scheda Visualizza, sotto la freccia del gruppo
Pannelli</p>
<p>Mostra o nasconde i livelli CAD / di contenuto opzionale.</p>
<p><b>Annotazioni sui livelli</b>, come in Bluebeam:</p>
<ul>
<li><b>Nuovo livello...</b> aggiunge un livello al documento.</li>
<li><b>Le nuove annotazioni vanno su</b> sceglie il livello su cui vanno le annotazioni che disegni
(Nessun livello: nessuno).</li>
<li>Per mettere su un livello annotazioni già disegnate, selezionale e fai clic destro &gt;
<b>Livello</b> &gt; un livello, Nessun livello o Nuovo livello....</li>
</ul>
<p>Un'annotazione su un livello nascosto non viene disegnata e non si può cliccare; resta nel
file. Le annotazioni con lo stile cambiato, spostate e copiate restano sul loro livello.</p>
<p>I livelli sono quelli del PDF stesso, quindi anche Acrobat e gli altri programmi con i livelli
mostrano e nascondono le annotazioni insieme a loro. L'Elenco annotazioni ha una colonna Livello
e, quando il documento ha dei livelli, un elenco per mostrare le annotazioni di un solo
livello.</p>
<h3 id="pages-12">Pannello Segnalibri</h3>
<p class="shortcut">F9</p>
<p class="where">Visualizza &gt; Segnalibri; Documento &gt; Segnalibri; scheda Pagine &gt;
Documento</p>
<p>Aggiungi, rinomina, riordina e rientra i segnalibri, creali dai titoli e inserisci un sommario:
vedi <a href="#bookmarks">Segnalibri e sommario</a>.</p>
<h3 id="pages-13">Collega i richiami alle tavole</h3>
<p class="where">Pagine &gt; Collega i richiami alle tavole...; scheda Pagine, sotto la freccia
del gruppo Documento</p>
<p>Per una serie di disegni stampata senza collegamenti ipertestuali.</p>
<ol>
<li>Scegli <b>Pagine &gt; Collega i richiami alle tavole...</b>. KanzonasPDF legge il numero e il
titolo di ogni tavola dal suo cartiglio: il valore dopo una didascalia SHEET, SHEET NO o DWG NO, o
il numero più grande che somiglia a un numero di tavola nell'area del cartiglio.</li>
<li>Correggi i numeri e i titoli che mostra, dove serve.</li>
<li>Scegli le opzioni e prosegui.</li>
</ol>
<p>Ogni bolla di richiamo, nota o riga di indice che cita una di quelle tavole diventa un
collegamento a quella pagina (3/A-501, SEE A-201; A101 e A-101 contano come la stessa). Un numero
che non è una pagina qui ma è nel nome di un PDF nella stessa cartella (A-501 Details.pdf) collega
a quel file.</p>
<p>Le parole che hanno già un collegamento restano invariate, quindi i collegamenti ipertestuali
propri di AutoCAD restano ed eseguirlo due volte non aggiunge nulla.</p>
<p>Le opzioni:</p>
<ul>
<li>un sottile riquadro blu attorno ai collegamenti (disattivato per impostazione predefinita, per
tenere puliti i disegni);</li>
<li>segnalibri con il numero e il titolo della tavola.</li>
</ul>
<p>Ctrl+Z annulla tutto.</p>


<h2 id="sets">Raccolte: più PDF come uno solo</h2>
<p class="intro">Come i Sets di Bluebeam: una serie di disegni tenuta come un PDF per tavola (o i
disegni e il capitolato di un progetto) sfogliata come un solo documento, senza combinare i file.
Ogni PDF resta com'è, e le annotazioni vengono salvate nel file su cui sono disegnate.</p>
<h3 id="sets-0">Nuova raccolta...</h3>
<p class="where">File &gt; Nuova raccolta...; scheda Pagine, sotto la freccia del gruppo Crea; il
pulsante Raccolta del pannello Raccolte</p>
<ol>
<li>Scegli <b>File &gt; Nuova raccolta...</b>.</li>
<li>Scegli i PDF.</li>
<li>Scegli dove salvare la raccolta.</li>
</ol>
<p>Una raccolta è un piccolo file a sé (.kzset) che elenca i PDF. Quelli nella sua cartella o sotto
vengono tenuti in base alla loro posizione rispetto a esso, così la cartella si può spostare o
condividere con la raccolta dentro.</p>
<p><b>File &gt; Apri raccolta...</b> ne apre una; lo stesso fa trascinare un file .kzset sulla
finestra.</p>
<h3 id="sets-panel">Il pannello Raccolte</h3>
<p class="where">Visualizza &gt; Pannello Raccolte; scheda Visualizza, sotto la freccia del gruppo
Pannelli; la sua icona sulla barra dei pannelli</p>
<p>Elenca ogni file con le sue pagine sotto.</p>
<ul>
<li>Nelle pagine di formato da disegno (11x17 e più grandi) il numero e il titolo della tavola
vengono letti dal cartiglio (SHEET NO, SHEET TITLE), così compare A-101 FLOOR PLAN; le altre
pagine con la loro etichetta o il loro numero.</li>
<li>Un file che non si trova viene elencato in grigio.</li>
<li>Scrivi in <b>Filtra tavole</b> per trovare una tavola dal suo numero o titolo.</li>
</ul>
<h3 id="sets-browse">Sfogliare una raccolta</h3>
<p>Fai clic su una tavola per aprire il suo file a quella pagina.</p>
<p><b>&#9654;</b> (Tavola successiva) e <b>&#9664;</b> (Tavola precedente) vanno pagina per pagina
attraverso i file: dopo l'ultima pagina di un file viene la prima del successivo.</p>
<p class="tip">Un file aperto dalla raccolta viene richiuso quando passi a un altro file, a meno
che tu non l'abbia modificato, così sfogliare una raccolta di 60 tavole non lascia 60 schede.</p>
<h3 id="sets-manage">Modificare una raccolta</h3>
<ul>
<li>Fai clic destro su un file nel pannello per <b>Sposta su</b>, <b>Sposta giù</b> o <b>Rimuovi
dalla raccolta</b>.</li>
<li>Il pulsante Raccolta ha <b>Aggiungi file...</b>, <b>Rinomina raccolta...</b>, <b>Chiudi
raccolta</b> e <b>Combina in un solo PDF...</b> (Combina file con i file della raccolta, nel suo
ordine).</li>
</ul>
<p>Una modifica alla raccolta viene salvata subito nel suo file.</p>


<h2 id="bookmarks">Segnalibri e sommario</h2>
<p class="intro">I segnalibri (la struttura del PDF) portano a punti del documento. Aggiungili a
mano o lascia che KanzonasPDF li trovi, poi elencali in una pagina di sommario.</p>
<h3 id="bookmarks-panel">Il pannello Segnalibri</h3>
<p class="shortcut">F9</p>
<p class="where">Visualizza &gt; Segnalibri; Documento &gt; Segnalibri; scheda Pagine &gt;
Documento</p>
<p>Il pannello <b>Segnalibri</b> elenca i segnalibri; F9 lo apre e lo chiude. Fai clic su uno per
andare al suo punto.</p>
<p>I pulsanti sopra l'elenco:</p>
<ul>
<li><b>+</b> aggiunge un segnalibro alla pagina corrente;</li>
<li><b>Rinomina</b> rinomina il segnalibro selezionato, e <b>✕</b> lo elimina;</li>
<li><b>↑</b> e <b>↓</b> lo spostano su e giù;</li>
<li><b>→</b> ne aumenta il rientro (lo rende figlio di quello sopra), e <b>←</b> lo riduce.</li>
</ul>
<p>Il pulsante <b>⋯</b>, il clic con il pulsante destro nell'elenco e <b>Documento &gt; Strumenti
segnalibri</b> offrono il resto. Ogni modifica è un passaggio di annullamento (Ctrl+Z), e
modificare un segnalibro mantiene punti, zoom e stili degli altri.</p>
<h3 id="bookmarks-0">Aggiungi segnalibro alla vista corrente</h3>
<p class="shortcut">Ctrl+B</p>
<p class="where">Documento &gt; Strumenti segnalibri &gt; Aggiungi segnalibro alla vista
corrente</p>
<p>Aggiunge un segnalibro al punto mostrato dalla finestra, dopo il segnalibro selezionato. Con del
testo selezionato, il segnalibro porta a quel testo e prende il suo nome.</p>
<p class="tip">Ctrl+B aggiunge un segnalibro solo quando non stai modificando testo: mentre modifichi
testo, mette in grassetto le parole selezionate.</p>
<h3 id="bookmarks-1">Imposta la destinazione del segnalibro sulla vista corrente</h3>
<p class="where">Documento &gt; Strumenti segnalibri &gt; Imposta la destinazione del segnalibro
sulla vista corrente</p>
<p>Il segnalibro selezionato ora porta al punto mostrato dalla finestra. Nome e stile
restano.</p>
<h3 id="bookmarks-2">Ordina segnalibri per pagina</h3>
<p class="where">Documento &gt; Strumenti segnalibri</p>
<ul>
<li><b>Ordina segnalibri per pagina</b>: in ordine di pagina, poi dall'alto in basso nella
pagina.</li>
<li><b>Ordina segnalibri per nome</b>: i numeri in ordine numerico (A-2 prima di A-10).</li>
</ul>
<p>I figli di ogni segnalibro si spostano con esso e vengono ordinati anch'essi.</p>
<h3 id="bookmarks-3">Espandi tutti i segnalibri</h3>
<p class="where">Documento &gt; Strumenti segnalibri</p>
<p><b>Espandi tutti i segnalibri</b> e <b>Comprimi tutti i segnalibri</b> aprono o chiudono
l'intero elenco. Cambia solo il pannello; il documento no.</p>
<h3 id="bookmarks-4">Segnalibro in grassetto (sì/no)</h3>
<p class="where">Documento &gt; Strumenti segnalibri</p>
<p><b>Segnalibro in grassetto (sì/no)</b>, <b>Segnalibro in corsivo (sì/no)</b> e <b>Colore
segnalibro...</b> applicano lo stile al segnalibro selezionato. Vengono salvati nel PDF, quindi li
mostrano anche Acrobat e gli altri lettori.</p>
<h3 id="bookmarks-make">Creare segnalibri dal documento</h3>
<p class="where">Documento &gt; Strumenti segnalibri; il pulsante ⋯ del pannello Segnalibri</p>
<ol>
<li>Scegli uno dei tre comandi qui sotto. Legge le pagine con una barra di avanzamento (Annulla lo
interrompe).</li>
<li>Controlla ciò che ha trovato, mostrato come un albero. Non è ancora cambiato nulla.</li>
<li>Fai clic su <b>Crea segnalibri</b>. Li crea tutti in un unico passaggio di annullamento.</li>
</ol>
<p>Nell'albero:</p>
<ul>
<li>deseleziona ciò che non deve essere un segnalibro;</li>
<li>fai doppio clic su un nome per cambiarlo;</li>
<li>seleziona i segnalibri e fai clic su <b>Livello su</b> o <b>Livello giù</b>;</li>
<li>scegli quanti <b>Livelli</b> tenere (da 1 a 3);</li>
<li>seleziona <b>Nomi in MAIUSCOLO: solo l'iniziale maiuscola</b> per scrivere PIANTA PRIMO PIANO
come Pianta Primo Piano.</li>
</ul>
<p>Se fai clic su un segnalibro lì, vedi il suo punto sulla pagina. Quando il documento ha già dei
segnalibri, scegli se i nuovi li sostituiscono o vengono dopo di essi.</p>
<h3 id="bookmarks-5">Crea segnalibri dai titoli...</h3>
<p class="where">Documento &gt; Strumenti segnalibri &gt; Crea segnalibri dai titoli...</p>
<p>Trova i titoli dal loro aspetto:</p>
<ul>
<li>testo chiaramente più grande del corpo del testo;</li>
<li>righe in grassetto isolate;</li>
<li>titoli numerati (1.2 Scope, SECTION 08 71 00, PART 2 - PRODUCTS, Chapter 3).</li>
</ul>
<p>I livelli sono gli stessi in tutto il documento: il testo più grande è un livello superiore, poi
il grassetto, poi la numerazione (SECTION sopra PART sopra 1.1 sopra 1.1.1). La finestra indica
quale aspetto è diventato quale livello.</p>
<p>Intestazioni, piè di pagina e numeri di pagina ripetuti pagina dopo pagina vengono esclusi, così
come le righe di una pagina di sommario. Una singola riga più grande di tutto il resto all'inizio
(il titolo del documento) viene elencata deselezionata.</p>
<p>È veloce anche sui documenti lunghi: un secondo o due per 500 pagine.</p>
<h3 id="bookmarks-6">Segnalibri dalla struttura con tag...</h3>
<p class="where">Documento &gt; Strumenti segnalibri &gt; Segnalibri dalla struttura con
tag...</p>
<p>Per i PDF con tag (la maggior parte dei PDF salvati da Word e i PDF accessibili): i loro titoli
sono marcati da H1 a H6, quindi i segnalibri sono esattamente i titoli e i livelli del documento.
Su un PDF senza tag lo segnala.</p>
<h3 id="bookmarks-7">Segnalibri dai numeri di tavola...</h3>
<p class="where">Documento &gt; Strumenti segnalibri &gt; Segnalibri dai numeri di tavola...</p>
<p>Per le serie di disegni: un segnalibro per ogni tavola, con il numero e il titolo della tavola
(A-101  PIANTA PRIMO PIANO), letti dai cartigli come li legge Collega i richiami alle tavole.</p>
<p>Seleziona <b>Raggruppa le tavole per disciplina</b> per metterle sotto G - Generale, A -
Architettonico, S - Strutturale, M - Meccanico e così via (le lettere del National CAD Standard
statunitense).</p>
<h3 id="bookmarks-toc">Inserisci sommario...</h3>
<p class="where">Documento &gt; Inserisci sommario...; Pagine &gt; Inserisci sommario...; il
pulsante ⋯ del pannello Segnalibri</p>
<ol>
<li>Scegli <b>Documento &gt; Inserisci sommario...</b>.</li>
<li>Scegli il titolo, quanti livelli elencare, dove va (all'inizio del documento o prima della
pagina corrente) e la dimensione della pagina (quella della pagina prima di cui va, Letter o
A4).</li>
<li>Fai clic su <b>Inserisci</b>.</li>
</ol>
<p>Aggiunge pagine che elencano i segnalibri: un titolo, ogni segnalibro con i puntini di
riempimento e il suo numero di pagina, i livelli rientrati e in caratteri più piccoli, e ogni riga
un collegamento alla sua pagina. I numeri di pagina sono quelli delle pagine dopo l'inserimento
delle nuove.</p>
<p>Il testo è scritto con font incorporati nelle pagine, così il sommario appare uguale in ogni
lettore e supera il controllo di Salva come PDF/A. Ogni titolo è un unico blocco di testo che
<b>Modifica testo</b> apre per intero (a capo come prima).</p>
<p>Eseguilo di nuovo dopo aver cambiato i segnalibri e scegli <b>Al posto del sommario creato
prima</b>: le vecchie pagine vengono sostituite da quelle nuove, invece di aggiungere un altro
sommario.</p>
<ul>
<li>I segnalibri che portano a una pagina web o a un altro file non vengono elencati.</li>
<li>I titoli sulle pagine del sommario non diventano mai segnalibri.</li>
<li>Il collegamento di ogni riga è descritto per i lettori di schermo ("Risultati, pagina 4") e i
puntini di riempimento sono marcati come decorazione. In un documento con tag il sommario riceve i
tag di un sommario: una voce per riga, ognuna un collegamento con le parole e il numero di pagina
della riga.</li>
</ul>
<p>È un unico passaggio di annullamento, e chiede di sbloccare l'ordine delle pagine quando
l'elenco delle pagine è bloccato.</p>


<h2 id="scan">Scansione</h2>
<p class="intro">Acquisisci pagine da uno scanner, o da una stampante che scansiona, in un PDF.
KanzonasPDF comunica con la maggior parte delle stampanti di rete senza installarne i driver.</p>
<h3 id="scan-start">Scansionare pagine</h3>
<p class="where">File &gt; Scansiona...; scheda Pagine &gt; Crea &gt; Scansiona; la tavolozza dei
comandi</p>
<ol>
<li>Scegli <b>File &gt; Scansiona...</b>.</li>
<li>Scegli uno scanner nell'elenco. L'ultimo scanner usato è elencato e già scelto per te.</li>
<li>Scegli l'<b>Origine</b>, il <b>Colore</b>, la <b>Risoluzione</b> e le <b>Dimensioni
pagina</b>.</li>
<li>Fai clic su <b>Scansiona</b>. Dall'alimentatore documenti viene scansionata ogni pagina
presente.</li>
<li>Fai clic su <b>Scansiona altre pagine</b> per aggiungerne altre (metti la pagina successiva sul
vetro, o la pila successiva nell'alimentatore), poi su <b>Fatto</b> per metterle tutte in un
PDF.</li>
</ol>
<p>La finestra elenca una volta ogni stampante e scanner trovati, con il loro indirizzo.
<b>Aggiorna</b> cerca di nuovo.</p>
<ul>
<li>Accanto a uno trovato in più modi, un elenco a discesa mostra i modi per raggiungerlo: Rete:
AirScan (eSCL), Rete: Windows (WSD), Driver di Windows (WIA), Driver di Linux (SANE). Una
stampante trovata in un solo modo mostra quel modo.</li>
<li><b>(consigliato)</b> indica il migliore: il modo usato dalla sua ultima scansione, altrimenti
AirScan, poi WSD, poi il driver.</li>
<li>Se un modo non funziona, scegline un altro lì (lo dice anche un errore).</li>
</ul>
<p>Le impostazioni vengono ricordate per la volta successiva:</p>
<ul>
<li><b>Origine</b>: Piano di scansione (vetro), Alimentatore documenti o Alimentatore documenti,
fronte-retro, quando lo scanner li ha.</li>
<li><b>Colore</b>: Colore, Scala di grigi, Bianco e nero.</li>
<li><b>Risoluzione</b>: quelle offerte dallo scanner; 300 dpi va bene per documenti e OCR.</li>
<li><b>Dimensioni pagina</b>: Letter, Legal, A4 o il massimo consentito dallo scanner.</li>
</ul>
<p>Mentre scansiona, la finestra mostra l'avanzamento (dopo qualche secondo su una pagina, anche da
quanto tempo dura: una pagina a 600 dpi a colori può richiedere qualche minuto), e <b>Annulla</b>
lo interrompe.</p>
<p>Raggiunge gli scanner in uno dei modi descritti sotto. Su macOS, per ora eSCL e WSD (gli scanner
USB non sono ancora supportati lì). Alla prima scansione su un Mac viene chiesto di permettere a
KanzonasPDF di trovare dispositivi sulla rete locale: scegli <b>Consenti</b> (per cambiarlo in
seguito: Impostazioni di Sistema &gt; Privacy e sicurezza &gt; Rete locale).</p>
<p class="tip">Quando non funziona, la finestra spiega il motivo con parole semplici, e cosa
provare. Gli ultimi argomenti di questo capitolo trattano i casi più comuni.</p>
<h3 id="scan-0">eSCL (AirScan)</h3>
<p>La scansione senza driver delle stampanti Mopria e Apple AirPrint (la maggior parte delle
stampanti prodotte negli ultimi dieci anni). Viene trovata in rete automaticamente.</p>
<h3 id="scan-1">WSD</h3>
<p>Web Services on Devices: la scansione di rete di Microsoft, offerta da molte stampanti (Dell,
Brother, Canon, Epson, HP, Kyocera, Xerox...). Viene trovata automaticamente.</p>
<p class="tip">Su molte stampanti WSD va prima attivato nella pagina web della stampante (WSD
impostato su Enable).</p>
<h3 id="scan-2">WIA</h3>
<p>Su Windows: gli scanner che Windows stesso conosce, compresi gli scanner USB e quelli di cui è
installato il driver del produttore.</p>
<h3 id="scan-3">SANE</h3>
<p>Su Linux: gli scanner che il comando scanimage conosce. Installa il pacchetto sane-utils;
sane-airscan vi aggiunge gli scanner di rete senza driver.</p>
<h3 id="scan-6">Aggiungi per indirizzo...</h3>
<p class="where">La finestra Scansiona</p>
<p>Quando la stampante non viene trovata (le reti Wi-Fi ospiti, alcuni router e le sottoreti
diverse bloccano il rilevamento), fai clic su <b>Aggiungi per indirizzo...</b> e digita il suo
indirizzo IP, mostrato sul suo pannello o nel rapporto di configurazione di rete (per esempio
192.168.1.20).</p>
<p>KanzonasPDF prova prima eSCL, poi WSD.</p>
<h3 id="scan-9">Avvia la scansione dalla stampante</h3>
<p>Mentre la finestra mostra una stampante WSD, KanzonasPDF le chiede di elencare questo computer
come destinazione di scansione ("KanzonasPDF - " e il nome del computer).</p>
<ol>
<li>Nella finestra Scansiona, scegli la stampante WSD e le impostazioni (prima l'origine).</li>
<li>Sul pannello della stampante scegli Scansione, poi Scansione su computer (WSD).</li>
<li>Scegli il nome di questo computer e premi Avvio.</li>
</ol>
<p>Le pagine arrivano nella finestra, con le impostazioni della finestra. La stampante dimentica
questo computer quando la finestra si chiude.</p>
<p class="tip">Windows chiede una volta se consentire KanzonasPDF sulle reti private: consentilo,
altrimenti la stampante non può raggiungere la finestra.</p>
<h3 id="scan-10">Inserisci le pagine in</h3>
<ul>
<li><b>Un nuovo documento</b>: una scheda non salvata; Salva chiede dove salvarlo.</li>
<li><b>Questo documento, dopo la pagina corrente</b>: Ctrl+Z le toglie di nuovo tutte in un solo
passaggio.</li>
</ul>
<p>Seleziona <b>Rendi le pagine ricercabili</b> per eseguire Riconosci testo (OCR) sulle nuove
pagine.</p>
<h3 id="scan-11">Monitora una cartella...</h3>
<p>Per una stampante che sa scansionare solo in una cartella di rete (Scansione su cartella di
rete, SMB) o via FTP.</p>
<ol>
<li>Nella finestra Scansiona, fai clic su <b>Monitora una cartella...</b> e scegli la cartella in
cui scansiona la stampante.</li>
<li>Scansiona dalla stampante. Ogni nuovo PDF o immagine (JPEG, PNG, TIFF) che vi arriva mentre la
finestra è aperta viene aggiunto come pagine scansionate.</li>
<li>Fai clic su <b>Fatto</b> quando sono arrivati tutti.</li>
</ol>
<ul>
<li>Un file viene aggiunto quando ha smesso di crescere e sembra completo; un file che resta
incompleto per un minuto viene segnalato come incompleto.</li>
<li>I collegamenti a file che si trovano altrove vengono ignorati.</li>
<li>Un PDF (dalla cartella o dallo scanner) porta solo il disegno e il testo delle sue pagine,
senza collegamenti, campi modulo o commenti.</li>
</ul>
<h3 id="scan-12">Nessuno scanner trovato</h3>
<p>Il computer e la stampante devono essere sulla stessa rete (non una rete Wi-Fi ospiti); prova
Aggiungi per indirizzo con l'indirizzo IP della stampante.</p>
<p>Se Windows chiede se consentire a KanzonasPDF di usare le reti private, consentilo: è così che
le risposte delle stampanti tornano indietro.</p>
<h3 id="scan-13">La scansione WSD è disattivata</h3>
<ol>
<li>Apri la pagina web della stampante: digita http:// e il suo indirizzo IP in un browser.</li>
<li>Trova WSD (spesso in Rete, Protocolli o Servizi) e impostalo su Enable.</li>
<li>Salva, poi fai clic su <b>Aggiorna</b> nella finestra Scansiona.</li>
</ol>
<h3 id="scan-14">Lo scanner non accetta scansioni dal computer</h3>
<p>Alcune stampanti scansionano solo quando la scansione viene avviata dal loro pannello: tieni
aperta la finestra Scansiona con la stampante scelta, poi sulla stampante scegli Scansione su
computer (WSD) e il nome di questo computer.</p>
<h3 id="scan-15">Una Dell E525w, o una stampante simile</h3>
<ol>
<li>Attiva WSD nella sua pagina web (vedi sopra).</li>
<li>Fai clic su Scansiona in KanzonasPDF (avvio dal computer).</li>
<li>Se la stampante non la accetta, avvia la scansione dal pannello della stampante con Scansione
su computer (WSD) e il nome di questo computer (avvio dalla stampante).</li>
</ol>
<p>Se nessuno dei due funziona, usa Copia dettagli.</p>
<h3 id="scan-16">Copia dettagli</h3>
<p>Copia ciò che è stato trovato e le risposte dello scanner stesso (niente di personale; i numeri
di serie vengono esclusi). Se lo scanner continua a non funzionare, incollali in una segnalazione
sulla pagina GitHub di KanzonasPDF, così potrà essere supportato.</p>
<h3 id="scan-safety">Sicurezza</h3>
<p>KanzonasPDF comunica solo con lo scanner che scegli (o con l'indirizzo che digiti), legge le sue
risposte con limiti rigidi di dimensione e di tempo, e non invia nulla altrove. Gli scanner di rete
usano propri certificati autofirmati per HTTPS; ognuno viene accettato solo per il suo
scanner.</p>
<p>Un file scansionato (per esempio un TIFF multipagina) può avere al massimo 6.000 megapixel in
totale, ben oltre 100 pagine Letter a colori a 600 dpi: scansiona meno pagine alla volta, o a una
risoluzione più bassa.</p>


<h2 id="printprod">Produzione di stampa (scheda Stampa)</h2>
<p class="intro">Ciò che serve a una tavola prima di andare a un plotter o in tipografia. La scheda
<b>Stampa</b> ha questi comandi accanto a Stampa e Ritaglia; si trovano anche in <b>Pagine &gt;
Produzione di stampa</b>.</p>
<h3 id="printprod-0">Imposta riquadri di pagina</h3>
<p class="where">Pagine &gt; Produzione di stampa &gt; Imposta riquadri di pagina...; scheda
Stampa &gt; Prepara &gt; Riquadri di pagina</p>
<ol>
<li>Scegli <b>Pagine &gt; Produzione di stampa &gt; Imposta riquadri di pagina...</b>.</li>
<li>Per ciascun riquadro scegli <b>Lascia invariato</b>, <b>Imposta</b> o <b>Rimuovi</b>.</li>
<li>Imposta un riquadro con i suoi margini verso l'interno rispetto alla pagina come viene
mostrata (i margini positivi vanno verso l'interno), in punti, pollici o millimetri.</li>
<li>Scegli le pagine: tutte le pagine, la pagina corrente o un elenco di pagine.</li>
</ol>
<p>Oltre al riquadro di ritaglio (ciò che viene mostrato), una pagina PDF può avere:</p>
<ul>
<li>un <b>riquadro di rifilo</b>: il formato finito, dove si taglia il foglio;</li>
<li>un <b>riquadro di abbondanza</b>: quanto il disegno prosegue oltre il rifilo, così dopo il
taglio non resta un bordo bianco;</li>
<li>un <b>riquadro grafico</b>: il contenuto significativo.</li>
</ul>
<p>Un riquadro deve restare entro l'intero foglio della pagina (il suo riquadro supporto), e il
riquadro di abbondanza deve contenere il riquadro di rifilo: altrimenti viene segnalato e non cambia
nulla. Ctrl+Z annulla l'operazione.</p>
<h3 id="printprod-1">Mostra riquadri di pagina</h3>
<p class="where">Pagine &gt; Produzione di stampa &gt; Mostra riquadri di pagina; Visualizza &gt;
Mostra riquadri di pagina; scheda Stampa &gt; Mostra</p>
<p>Traccia il contorno dei riquadri che ha una pagina, ciascuno con il suo nome in un angolo
(Rifilo, Abbondanza, Area grafica), solo sullo schermo:</p>
<ul>
<li>il rifilo in verde;</li>
<li>l'abbondanza in rosso;</li>
<li>l'area grafica in blu.</li>
</ul>
<h3 id="printprod-2">Correggi linee sottili</h3>
<p class="where">Pagine &gt; Produzione di stampa &gt; Correggi linee sottili...; scheda Stampa
&gt; Prepara</p>
<ol>
<li>Scegli <b>Pagine &gt; Produzione di stampa &gt; Correggi linee sottili...</b>.</li>
<li>Imposta <b>Linee più sottili di</b> e <b>Portale a</b> (0,25 pt per impostazione
predefinita).</li>
<li>Scegli le pagine: tutte le pagine, la pagina corrente o un elenco di pagine.</li>
</ol>
<p>Le linee disegnate più sottili dello spessore scelto vengono disegnate con lo spessore scelto.
È compreso lo spessore 0, che significa "il più sottile che il dispositivo può disegnare", spesso
troppo tenue su un plotter.</p>
<p>Agisce sul disegno della pagina stessa e sui gruppi di disegno che la pagina inserisce (anche un
gruppo inserito da altre pagine ha lì le linee ingrossate); per il resto ogni linea rimane uguale.
Le annotazioni mantengono il loro spessore. Ctrl+Z annulla l'operazione.</p>
<h3 id="printprod-3">Verifica per la stampa</h3>
<p class="where">Pagine &gt; Produzione di stampa &gt; Verifica per la stampa...; scheda Stampa
&gt; Prepara</p>
<p>Elenca ciò che spesso va storto in tipografia, per tipo, ciascuna voce con la sua pagina. Fai
doppio clic su una riga per andarci.</p>
<ul>
<li>Font non incorporati (la stampante ne mette un altro).</li>
<li>Immagini con meno di 150 pixel per pollice alla dimensione di stampa.</li>
<li>Immagini in colori RGB (una macchina da stampa in quadricromia le converte).</li>
<li>Formati di foglio misti.</li>
<li>Pagine senza riquadro di rifilo, o senza abbondanza oltre il rifilo.</li>
<li>Linee più sottili di 0,25 pt, con un pulsante per Correggi linee sottili.</li>
</ul>
<p class="tip">È una verifica rapida dei problemi comuni, non un controllo preliminare secondo uno
standard di stampa come PDF/X.</p>
<h3 id="printprod-4">Segni di taglio</h3>
<p class="where">File &gt; Stampa..., Segni di taglio</p>
<p>Segni agli angoli del riquadro di rifilo di ogni pagina, all'esterno, con il disegno stampato
fino al riquadro di abbondanza. Una pagina senza riquadro di rifilo riceve i segni ai suoi
bordi.</p>
<p>Sono solo sulla carta: il file non cambia. Il riquadro di rifilo, con lo spazio per i segni,
viene stampato alla dimensione impostata lì (Adatta alla carta, Dimensioni reali o Scala personalizzata).</p>


<h2 id="forms">Moduli</h2>
<p class="intro">Compila moduli e crea i tuoi: campi, calcoli, formati e controlli che rispettano
anche Acrobat e gli altri lettori.</p>
<h3 id="forms-0">Compilare</h3>
<ol>
<li>Scegli Seleziona o Mano.</li>
<li>Fai clic su un campo e compilalo.</li>
</ol>
<ul>
<li>I pulsanti di opzione con lo stesso nome di gruppo si escludono a vicenda: sceglierne uno
deseleziona gli altri del gruppo.</li>
<li>La lunghezza massima di un campo viene rispettata.</li>
<li>Un elenco a discesa che lo consente accetta anche un valore digitato (<b>Digita un
valore...</b>).</li>
</ul>
<p>KanzonasPDF non esegue mai il JavaScript di un modulo. Riconosce i calcoli, i formati e i
controlli standard che scrive Acrobat e li esegue da sé (vedi sotto). Qualsiasi altro script resta
nel file ma non viene eseguito, quindi ciò che calcolerebbe non si aggiorna: controllalo, oppure
compila quel modulo in Acrobat Reader.</p>
<h3 id="forms-1">Campo modulo successivo</h3>
<p class="shortcut">Tab / Shift+Tab</p>
<p class="where">Moduli &gt; Campo modulo successivo; Moduli &gt; Campo modulo precedente</p>
<p><b>Moduli &gt; Campo modulo successivo</b> (Tab) e <b>Moduli &gt; Campo modulo precedente</b>
(Shift+Tab) scorrono i campi nell'ordine di tabulazione della pagina. Se non è stato cambiato con
Imposta ordine di tabulazione..., è pagina dopo pagina, dall'alto in basso, da sinistra a destra
come viene mostrata la pagina, anche su una pagina ruotata.</p>
<ul>
<li>Il campo corrente riceve un contorno arancione. Esc toglie il contorno.</li>
<li>Un campo di testo si apre per la digitazione: Tab va avanti, Shift+Tab torna indietro.</li>
<li>Per una casella di controllo, un pulsante di opzione, un elenco a discesa, un campo firma o un
campo sigla premi <b>Spazio</b> o <b>Invio</b> per compilarlo.</li>
</ul>
<p>Tab scorre i campi con Seleziona o la Mano anche dopo un clic su un pulsante della barra degli
strumenti o della barra multifunzione.</p>
<h3 id="forms-2">Evidenzia campi modulo</h3>
<p class="where">Visualizza &gt; Evidenzia campi modulo; Moduli &gt; Evidenzia campi modulo;
scheda Moduli &gt; Mostra; Preferenze &gt; Pagine e visualizzazione</p>
<p>Attivo per impostazione predefinita. Ombreggia di blu ogni campo compilabile, con un contorno
blu; i campi obbligatori ricevono un contorno rosso. L'ombreggiatura è solo sullo schermo.</p>
<h3 id="forms-3">Creare</h3>
<p class="where">Menu Moduli; scheda Moduli &gt; Aggiungi campi; Strumenti &gt; Campi modulo</p>
<ol>
<li>Scegli uno strumento campo: <b>Moduli &gt; Campo di testo</b>, <b>Casella di controllo</b>,
<b>Pulsante di opzione</b>, <b>Elenco a discesa</b>, <b>Campo firma</b> o <b>Campo
sigla</b>.</li>
<li>Fai <b>clic</b> su ciò che il modulo ha stampato per la risposta: il campo ne prende la misura.
Oppure <b>trascina</b> per crearne uno esattamente della misura trascinata.</li>
</ol>
<p>Mentre punti, un riquadro verde tratteggiato mostra cosa creerebbe un clic. Un clic adatta:</p>
<ul>
<li>una casella di controllo o un pulsante di opzione su un quadratino stampato o un carattere
casella (anche le caselle di Word);</li>
<li>un campo di testo, elenco a discesa, firma o sigla su una riga vuota, disegnata o scritta con
trattini bassi (il campo vi si appoggia, per tutta la sua lunghezza, senza superare lo spazio che
ha sopra), o in un riquadro o una cella di tabella vuoti.</li>
</ul>
<p>Dove non c'è nulla di stampato, un clic crea un campo della misura solita. Fai doppio clic su un
campo (con uno strumento modulo), oppure fai clic su di esso con il tasto destro, per aprire le sue
Proprietà campo.</p>
<p class="tip">Nella scheda Moduli della barra multifunzione, il gruppo <b>Moduli intelligenti</b>
contiene Rileva campi, Proprietà del campo, Ordine di tabulazione e Verifica obbligatori (i comandi
descritti sotto).</p>
<h3 id="forms-sign">Campi firma e campi sigla</h3>
<p>Un <b>campo sigla</b> funziona come un campo firma: chi compila il modulo ci fa clic per
apporvi la propria sigla salvata.</p>
<ul>
<li>Con lo strumento Seleziona un clic seleziona un campo firma o sigla (Canc lo toglie) e un
doppio clic lo firma.</li>
<li>La Mano lo firma con un clic.</li>
</ul>
<p>Un campo si firma una volta: firmarlo di nuovo chiede se sostituire la firma (o la sigla) che
contiene. Sì toglie quella vecchia e mette la nuova (un Annulla riporta quella vecchia); No lo
lascia com'è.</p>
<h3 id="forms-select">Selezionare ed eliminare campi</h3>
<p class="shortcut">Canc</p>
<ul>
<li>Un campo appena inserito resta selezionato: <b>Canc</b> lo toglie di nuovo.</li>
<li>Anche Modifica oggetti e la modalità mouse CAD selezionano un campo con un clic, prima del
testo o del disegno della pagina sotto di esso: il campo sta sopra.</li>
<li>Un riquadro di selezione (Seleziona, Modifica oggetti, o un riquadro finestra o interseca CAD
o un lazo) prende i campi che contiene insieme al resto. Un riquadro o lazo CAD li evidenzia mentre
lo disegni, come il resto che prende. Canc li toglie tutti.</li>
<li><b>Ctrl+clic</b> su un altro campo (con uno strumento modulo, Modifica oggetti o la modalità
mouse CAD) seleziona anche quello, o lo toglie dalla selezione.</li>
</ul>
<p>Per <b>eliminare un campo</b>, fai clic su di esso con il tasto destro &gt; <b>Elimina
campo</b> (con qualsiasi strumento, anche un campo firma), oppure selezionalo con uno strumento
modulo e premi Canc.</p>
<h3 id="forms-arrange">Allineare, copiare e incollare campi</h3>
<p class="where">Scheda Disponi &gt; Allinea e Distribuisci; menu Modifica</p>
<p>Con più campi selezionati, <b>Allinea</b> e <b>Distribuisci</b> (Disponi) li allineano.</p>
<p><b>Copia</b> (Ctrl+C) e <b>Incolla</b> (Ctrl+V) creano campi nuovi degli stessi tipi e
impostazioni dove si trova il puntatore, ognuno con un nome suo (un pulsante di opzione incollato
entra nel suo gruppo). <b>Taglia</b> (Ctrl+X) toglie i campi.</p>
<h3 id="forms-4">Rileva campi modulo...</h3>
<p class="where">Moduli &gt; Rileva campi modulo...; clic con il tasto destro sulla pagina con uno
strumento modulo; scheda Moduli &gt; Moduli intelligenti &gt; Rileva campi</p>
<p>Trova dove vanno i campi in un modulo piatto: un PDF senza campi, o uno scansionato dopo
Riconosci testo (OCR).</p>
<ol>
<li>Scegli <b>Moduli &gt; Rileva campi modulo...</b>.</li>
<li>Controlla l'elenco di ciò che è stato trovato; ogni elemento è indicato anche sulla pagina con
un riquadro tratteggiato arancione. Togli la spunta a ciò che non vuoi (<b>Seleziona tutto</b> /
<b>Deseleziona tutto</b>), e cambia un nome o un tipo.</li>
<li>Fai clic su <b>Crea campi</b>. Li crea in un solo passaggio (Ctrl+Z annulla
l'operazione).</li>
</ol>
<p>Cerca:</p>
<ul>
<li>righe vuote dopo un'etichetta ("Nome: ____", disegnate o scritte con trattini bassi) o con
l'etichetta sotto;</li>
<li>riquadri vuoti e celle di tabella accanto a un'etichetta o sotto un'intestazione di colonna
(Q.tà 1, Q.tà 2, ...);</li>
<li>riquadri con una piccola etichetta all'interno;</li>
<li>piccoli quadrati con un'etichetta accanto: caselle di controllo, anche quelle di un modulo
fatto in Word, che sono lettere del font Wingdings;</li>
<li>righe senza un'etichetta propria subito sotto una riga che ha avuto un campo (la seconda riga
di un indirizzo, le righe sotto "Descrivi..."), che prendono il nome da questa.</li>
</ul>
<p>Ogni campo prende il nome dalla sua etichetta. Un'etichetta "Firma" o "Sigla" crea un campo
firma o un campo sigla, e un'etichetta "Data" un campo data.</p>
<p class="tip">È prudente più che zelante: una riga o un riquadro senza etichetta vicina, il testo
sottolineato (anche un titolo), i filetti tra i paragrafi e il bordo della pagina vengono lasciati
stare, quindi aggiungi con gli strumenti descritti sopra i campi che non ha trovato.</p>
<h3 id="forms-5">Proprietà campo...</h3>
<p class="where">Moduli &gt; Proprietà campo...; clic con il tasto destro su un campo; scheda
Moduli &gt; Moduli intelligenti</p>
<p>Prima seleziona il campo con uno strumento modulo, o raggiungilo con Tab. Ogni modifica è un
singolo passaggio di annullamento. Le schede:</p>
<ul>
<li><b>Generale</b>: nome, descrizione comando (mostrata quando il puntatore si ferma sul campo),
Obbligatorio, Sola lettura, le opzioni di un elenco a discesa e la sua Posizione nell'ordine di
tabulazione.</li>
<li><b>Formato</b> (campi di testo): Numero, Percentuale, Data o Speciale (sotto). Il valore viene
conservato senza formato (1234.5) e mostrato formattato ($1,234.50).</li>
<li><b>Convalida</b>: un intervallo in cui deve rientrare il valore (Da / A; per un campo
percentuale, della frazione conservata: da 0 a 1 per 0% a 100%, come in Acrobat).</li>
<li><b>Calcolo</b>: il valore del campo è la Somma, il Prodotto, la Media, il Minimo o il Massimo
dei campi che spunti, oppure una Formula (sotto).</li>
</ul>
<p>I formati:</p>
<ul>
<li><b>Numero</b>: cifre decimali, stile dei separatori come 1,234.56 o 1.234,56, un simbolo di
valuta prima o dopo il numero, numeri negativi con il segno meno o tra parentesi.</li>
<li><b>Percentuale</b>: un numero digitato è una percentuale, quindi 25 o 25% viene mostrato come
25.00%, e 0.5 come 0.50%. Il valore viene conservato come frazione, 0.25, così i calcoli
percentuali di Acrobat funzionano ancora; Acrobat stesso mostrerebbe un 25 senza simbolo come
2500.00%.</li>
<li><b>Data</b>: un formato come dd/mm/yyyy: d giorno, m mese, mmm Jan, mmmm January (i mesi in
inglese, come in Acrobat), yy o yyyy anno.</li>
<li><b>Speciale</b>: codice postale ZIP, codice ZIP+4, numero di telefono, numero di previdenza
sociale SSN.</li>
</ul>
<p>Una formula, come <b>Prezzo * Qta + Spedizione</b>, è fatta di nomi di campo, numeri, + - * /
e parentesi.</p>
<ul>
<li>Un nome con spazi richiede una barra rovesciata prima di ogni spazio: Articolo\\ 1.</li>
<li>Fino a 50 parentesi o segni annidati l'uno nell'altro e 250 termini di seguito. Una formula
più lunga in un modulo creato altrove viene mostrata come Calcolo personalizzato (non
eseguito).</li>
</ul>
<h3 id="forms-6">Campi calcolati</h3>
<p>Vengono calcolati appena viene compilato un campo che usano (Invio, Tab o un clic altrove),
ciascuno dopo i campi che usa, così un subtotale alimenta un totale.</p>
<ul>
<li>Un campo vuoto conta come 0, e una divisione per zero lascia vuoto il risultato.</li>
<li>Quando un campo (o la pagina in cui si trova) viene eliminato, i campi che lo usavano vengono
ricalcolati senza di esso.</li>
<li>In un campo calcolato non si digita.</li>
</ul>
<p>KanzonasPDF li calcola con un proprio piccolo lettore di formule e li salva come fa Acrobat
(con il suo AFSimple_Calculate standard e la notazione di campo semplificata, con l'ordine di
calcolo del modulo), così anche Acrobat e gli altri lettori li calcolano. Un modulo creato in
Acrobat con questi calcoli viene calcolato qui allo stesso modo. Qualsiasi altro script di calcolo
viene mostrato in Proprietà campo come Calcolo personalizzato (non eseguito).</p>
<h3 id="forms-7">Controllo di ciò che digiti</h3>
<p>Un campo numero, percentuale, telefono, ZIP o previdenza sociale accetta solo i caratteri
adatti mentre digiti. Un valore che non rispetta il formato del campo (una data che non esiste, un
numero di telefono con troppe poche cifre) o il suo intervallo viene rifiutato: un messaggio spiega
perché, il campo mantiene il valore precedente e si riapre con ciò che hai digitato, per
correggerlo.</p>
<p>Formati e controlli vengono salvati come quelli standard di Acrobat (AFNumber_Format,
AFDate_FormatEx, AFRange_Validate e simili), così anche gli altri lettori li applicano.</p>
<h3 id="forms-8">Campi obbligatori</h3>
<p class="where">Moduli &gt; Verifica campi obbligatori; scheda Moduli &gt; Moduli intelligenti
&gt; Verifica obbligatori</p>
<p>Con Salva e Stampa, i campi obbligatori ancora vuoti vengono segnalati in rosso ed elencati in
un avviso nella parte superiore del documento (<b>Vai al primo</b> ti porta lì). Il file viene
comunque salvato o stampato.</p>
<p><b>Moduli &gt; Verifica campi obbligatori</b> fa lo stesso in qualsiasi momento. Compilare un
campo segnalato ne toglie la segnalazione.</p>
<h3 id="forms-9">Imposta ordine di tabulazione...</h3>
<p class="where">Moduli &gt; Imposta ordine di tabulazione...; clic con il tasto destro con uno
strumento modulo; scheda Moduli &gt; Moduli intelligenti &gt; Ordine di tabulazione</p>
<p>L'ordine in cui Tab scorre i campi di una pagina:</p>
<ul>
<li><b>Per righe</b> o <b>Per colonne</b>, per questa pagina o per tutte;</li>
<li><b>Manuale</b>: trascina i campi nell'elenco, o usa Sposta su e Sposta giù.</li>
</ul>
<p>Viene salvato nella pagina, così anche gli altri lettori lo seguono. <b>Posizione nell'ordine
di tabulazione</b>, in Proprietà campo, sposta un solo campo.</p>


<h2 id="sign">Firme, password, oscuramento</h2>
<p class="intro">Firma a mano o con un certificato, metti la data, oscura ciò che non deve essere
visto e imposta le password. Tutto ciò che è descritto qui si trova nel menu <b>Proteggi</b> e
nella scheda Proteggi.</p>
<h3 id="sign-0">Firma autografa / sigla</h3>
<p class="shortcut">G / I</p>
<p class="where">Proteggi &gt; Firma; Proteggi &gt; Sigla; scheda Proteggi &gt; Firma; scheda
Home &gt; Firma (Sigla sotto la sua freccia)</p>
<ol>
<li>Scegli <b>Firma</b> (G) o <b>Sigla</b> (I).</li>
<li>La prima volta, configurala: disegnala o carica una sua immagine, con un PIN
facoltativo.</li>
<li>Fai clic dove va, oppure <b>trascina un riquadro</b> per sceglierne la dimensione: viene
posizionata larga quanto il trascinamento (l'altezza segue le sue proporzioni).</li>
</ol>
<p>Dopo, torna attivo lo strumento della modalità mouse (Mano, Seleziona, o Modifica oggetti in
modalità CAD), così non ne posizioni una seconda per sbaglio.</p>
<ul>
<li><b>Alt+rotellina</b> sulla pagina prima del clic ingrandisce o rimpicciolisce la firma o la
sigla semitrasparente, del 10% a scatto (da un quarto a quattro volte la dimensione abituale), e
la barra in basso ne mostra la dimensione. Ognuna mantiene la propria, in ogni documento, finché
non chiudi KanzonasPDF.</li>
<li>Per sostituire la firma o la sigla in seguito, usa File &gt; Preferenze &gt; Utente &gt; Configura la mia
firma... o Configura la mia sigla....</li>
<li>La dimensione usata con un clic si imposta in File &gt; Preferenze &gt; Utente (all'inizio 2
pollici per una firma e 0,75 pollici per la sigla).</li>
<li>Come qualsiasi immagine della pagina, una firma posizionata si può spostare o eliminare con
Modifica oggetti (oppure con Ctrl+Z subito dopo averla posizionata).</li>
</ul>
<p>La prima firma in un documento chiede se vuoi anche proteggerlo:</p>
<ul>
<li><b>Solo firma</b> (Invio) lo lascia com'è, ed è ciò che serve alla maggior parte dei
documenti firmati.</li>
<li><b>Proteggi con una password...</b> imposta una password dei permessi al salvataggio, come
fa in qualsiasi momento Proteggi &gt; Proprietà di sicurezza (password &amp; permessi)....</li>
<li><b>Non chiedere più</b>, selezionato, toglie la domanda per sempre; Proprietà di sicurezza
protegge comunque un documento quando vuoi.</li>
</ul>
<p><b>Cosa non dimostra una password:</b> una password dei permessi chiede ai programmi PDF di
non consentire modifiche, ma non dimostra che nulla sia cambiato. Una firma fatta con Proteggi
&gt; Firma digitalmente con certificato... sì.</p>
<h3 id="sign-1">Data</h3>
<p class="shortcut">Ctrl+;</p>
<p class="where">Proteggi &gt; Data; scheda Proteggi &gt; Firma</p>
<ol>
<li>Scegli <b>Data</b>.</li>
<li>Fai clic dove va la data di oggi, per esempio accanto a una firma o nel campo data del
documento stesso.</li>
</ol>
<p>Prima del clic, la data di oggi appare semitrasparente sotto il puntatore, esattamente dove il
clic la scrive: il puntatore indica dove iniziano le sue lettere, sulla riga su cui poggiano.</p>
<p>È separata dalla firma, così un modulo che stampa già una data non ne riceve due. Il formato
(come 08/10/2026 o 08 ottobre 2026) si imposta in File &gt; Preferenze &gt; Utente.</p>
<p>Inserire la data in un campo modulo (e firmare un campo firma o un campo sigla) funziona in un
modulo protetto che consente la compilazione dei campi modulo e la firma.</p>
<h3 id="sign-2">Firma o sigla in più punti</h3>
<p class="where">Proteggi &gt; Firma o sigla in più punti...; scheda Proteggi &gt; Firma</p>
<p>Mette la tua sigla (o la tua firma) su molte pagine in un solo passaggio:</p>
<ul>
<li>su tutte le pagine, su tutte tranne la prima o l'ultima, o sulle pagine che indichi;</li>
<li>nello stesso punto dell'ultima che hai posizionato, o in un angolo (o in basso al
centro).</li>
</ul>
<h3 id="sign-3">Firma come</h3>
<p class="where">Proteggi &gt; Firma come; scheda Proteggi &gt; Firma (il pulsante mostra il nome
di chi firma)</p>
<p>Quando su questo computer firma più di una persona (per esempio tu e il tuo coniuge), ognuna ha
la sua firma, la sua sigla e il suo PIN.</p>
<ul>
<li>Firma come elenca tutti: scegli chi firma ora. Firma, Sigla, i campi firma, Firma o sigla in
più punti e i segnaposto usano quelli di quella persona.</li>
<li><b>Aggiungi una persona...</b> chiede un nome e firma come lei; la sua firma e la sua sigla si
impostano la prima volta che firma.</li>
<li><b>Persone e le loro firme...</b> apre File &gt; Preferenze &gt; Utente.</li>
</ul>
<p>Il PIN di ogni persona viene chiesto una volta a ogni avvio dell'applicazione.</p>
<h3 id="sign-4">Aggiungi segnaposto firma</h3>
<p class="where">Proteggi &gt; Aggiungi segnaposto firma; scheda Proteggi &gt; Segnaposto</p>
<ol>
<li>Scegli <b>Aggiungi segnaposto firma</b>.</li>
<li>Trascina dei riquadri dove devono andare le firme o le sigle (scegli quale in
Proprietà).</li>
<li>Scegli <b>Proteggi &gt; Applica tutti i segnaposto firma</b>: li compila tutti con la firma o
la sigla salvata e la data.</li>
</ol>
<h3 id="sign-5">Firma digitalmente con certificato</h3>
<p class="where">Proteggi &gt; Firma digitalmente con certificato...; scheda Proteggi &gt; Firme
digitali</p>
<p>Firma il documento con un certificato, con un blocco facoltativo contro le modifiche
(certificazione). La copia firmata viene salvata come nuovo file e aperta. Scegli da dove proviene
il certificato:</p>
<ul>
<li><b>Certificato archiviato in Windows</b> (solo su Windows; non compare su Linux né su macOS):
l'elenco mostra i certificati di firma del tuo archivio Personale di Windows, gli stessi che usano
Adobe Acrobat e PDF-XChange Editor (apri certmgr.msc &gt; Personale &gt; Certificati per vederli).
La firma la esegue Windows, quindi funzionano anche i certificati la cui chiave non può essere
copiata, le smart card e i token USB; Windows chiede il PIN quando la chiave lo richiede. Per
aggiungere lì un file .pfx/.p12, fai doppio clic su di esso. KanzonasPDF ricorda il certificato che
hai usato l'ultima volta.</li>
<li><b>Il mio certificato personale</b>: un certificato che KanzonasPDF crea per te la prima
volta. Firma solo documenti. Non è un'autorità di certificazione e non può emettere altri
certificati.</li>
<li><b>File di certificato</b>: un file .pfx/.p12 di un'autorità di certificazione o della tua
azienda, con la sua password.</li>
</ul>
<p>I file firmati si aprono in sola lettura, così la firma resta valida (un file i cui campi firma
sono tutti vuoti non è firmato e si apre normalmente).</p>
<ul>
<li><b>Proteggi &gt; Dettagli firma digitale...</b> mostra chi ha firmato e se la firma è ancora
valida.</li>
<li><b>Proteggi &gt; Cancella tutte le firme digitali...</b> le rimuove (i campi vuoti
restano).</li>
</ul>
<h3 id="sign-6">Aggiungi marca temporale al documento</h3>
<p class="where">Proteggi &gt; Aggiungi marca temporale al documento...; scheda Proteggi &gt; Firme
digitali</p>
<ol>
<li>Prima salva le modifiche.</li>
<li>Scegli <b>Proteggi &gt; Aggiungi marca temporale al documento...</b> e un server orario
(gratuito; serve Internet).</li>
<li>Scegli dove salvare la copia con la marca temporale.</li>
</ol>
<p>Ottiene una marca temporale attendibile da un server orario gratuito su Internet, che prova che
il file esisteva, senza modifiche, in quel momento. Viene salvato come nuova copia, che poi si
apre.</p>
<h3 id="sign-7">Oscuramento</h3>
<p class="shortcut">Shift+R</p>
<p class="where">Proteggi &gt; Oscuramento (anche Documento &gt; Oscuramento); scheda Proteggi
&gt; Oscura</p>
<ol>
<li>Segna le aree con lo strumento <b>Oscura (segna testo o area)</b>, oppure trova il testo con
<b>Cerca e oscura...</b>.</li>
<li>Seleziona, sposta e ridimensiona i segni di oscuramento se serve.</li>
<li>Applicali: <b>Applica gli oscuramenti selezionati</b> applica solo quelli selezionati,
<b>Applica oscuramenti...</b> li applica tutti.</li>
</ol>
<p><b>L'applicazione rimuove, non si limita a coprire:</b></p>
<ul>
<li>il testo, le immagini e i tratti vettoriali sotto un segno;</li>
<li>qualsiasi <b>campo modulo o annotazione</b> che un segno sovrappone (contengono una propria
copia del testo). Un campo rimosso non lascia nulla di sé nel file, e un campo calcolato che lo
usava viene ricalcolato senza di esso (contato come vuoto), così un totale non rivela un prezzo
oscurato; un campo calcolato oscurato non viene ricalcolato dai campi rimasti;</li>
<li>un tracciato vettoriale che tocca un segno, anche oltre il riquadro, compresa la parte
esterna;</li>
<li>la miniatura di una pagina oscurata e la copia privata della pagina che alcuni programmi
(Illustrator) conservano nel file;</li>
<li>in un intervallo con tag (le parole conservate di nuovo come ActualText, per la lettura e la
copia) coperto da un segno anche solo in parte, quella copia delle sue parole.</li>
</ul>
<p>L'applicazione elimina anche metadati, allegati, testo nascosto, script e i dati privati di
quei programmi, a meno che tu non lo disattivi nella conferma (la casella è spuntata
all'inizio).</p>
<p><b>Cerca e oscura</b> segna il testo nelle pagine, anche dove si trova in un livello nascosto o
dove la pagina è ritagliata. Lo trova anche dove un riquadro non può arrivare:</p>
<ul>
<li>campi modulo (valori, opzioni degli elenchi, descrizioni comando e nomi, anche di campi che
non stanno in nessuna pagina);</li>
<li>collegamenti (indirizzi web e di posta elettronica) e le note dei collegamenti;</li>
<li>note delle annotazioni (anche il loro testo formattato);</li>
<li>titoli e indirizzi web dei segnalibri;</li>
<li>proprietà del documento (anche quelle proprie di un programma);</li>
<li>il testo alternativo dei PDF con tag, le etichette di pagina, i nomi dei livelli, i nomi delle
destinazioni e il titolo memorizzato da un sommario.</li>
</ul>
<p>Quando applichi, i campi, i collegamenti, i timbri e gli allegati che lo contengono vengono
eliminati (e un modulo XFA che lo contiene: i suoi campi normali restano). Nelle note e nei
commenti (che restano), nei segnalibri e nelle proprietà (e in quegli altri punti) viene
sostituito da [redacted].</p>
<p>Se il testo si trova solo in quei punti, Cerca e oscura indica dove l'ha trovato (i campi, le
note, i collegamenti, i segnalibri e le proprietà, e in quanti altri punti del file, come nomi dei
livelli, indirizzi web, dati dei moduli e testo alternativo) e propone di rimuoverlo subito.</p>
<p>Una <b>legenda</b> viene ridisegnata dalle annotazioni rimaste, nello stesso passaggio: le sue
righe non mostrano più ciò che è stato oscurato, e il testo del suo titolo viene sostituito da
[redacted] (un riquadro disegnato sopra una legenda la rimuove).</p>
<p class="tip">Controlla il risultato prima di condividerlo; Annulla funziona finché non chiudi il
file.</p>
<h3 id="sign-8">Sanifica documento</h3>
<p class="where">Proteggi &gt; Sanifica documento...; scheda Proteggi &gt; Sicurezza</p>
<p>Rimuove i dati nascosti che scegli:</p>
<ul>
<li>informazioni del documento (con i dati privati che alcuni programmi, come Illustrator,
conservano nel file);</li>
<li>script, compresi quelli di altre azioni (multimediali), i collegamenti javascript: e gli
script di un modulo XFA (i campi normali del modulo restano);</li>
<li>allegati, testo nascosto, collegamenti e commenti;</li>
<li><b>commenti e annotazioni fuori dalla pagina</b> (conservati nello spazio di lavoro: solo
KanzonasPDF li mostra, quindi sono già selezionati per la rimozione);</li>
<li>dati dei moduli (con un modulo XFA, che conserva di nuovo i dati; i suoi campi normali
restano);</li>
<li>miniature.</li>
</ul>
<h3 id="sign-9">Proprietà di sicurezza (password &amp; permessi)</h3>
<p class="where">Proteggi &gt; Proprietà di sicurezza (password &amp; permessi)...; scheda
Proteggi &gt; Sicurezza</p>
<p>Protegge il documento con la crittografia AES-256. Le modifiche diventano effettive al
salvataggio. Se fai clic su OK senza alcuna casella spuntata su un documento protetto, ti viene
chiesta conferma prima di rimuoverne la protezione.</p>
<ul>
<li><i>Password di apertura:</i> nessuno può leggere il file senza di essa. È una protezione
reale; se la dimentichi, il file non si può recuperare.</li>
<li><i>Password dei permessi:</i> scegli cosa possono fare gli altri (stampare, copiare,
commentare, compilare moduli, modificare il contenuto, modificare le pagine). Acrobat,
PDF-XChange, Bluebeam e questa app la rispettano, ma alcuni strumenti gratuiti la ignorano, quindi
non affidarti a essa per proteggere dati segreti.</li>
<li><i>Moduli compilati:</i> quando <b>Compilazione dei campi modulo e firma</b> non è consentita,
anche i campi del modulo diventano subito di sola lettura (Ctrl+Z annulla l'operazione), cosa che
ogni lettore PDF rispetta, browser web compresi, così le risposte non si possono cambiare. Su un
modulo già compilato, o quando proteggi un documento che hai appena firmato, questa casella è
inizialmente senza spunta; spuntala per distribuire un modulo che altri devono compilare.
Consentire di nuovo la compilazione dei moduli, o Rimuovi sicurezza, sblocca i campi bloccati in
questo modo (i campi che erano già di sola lettura restano tali). Nemmeno KanzonasPDF compila i
campi di sola lettura.</li>
<li><i>Criteri:</i> salva le tue impostazioni abituali come criterio con un nome (le password non
vengono mai salvate).</li>
</ul>
<p><b>Proteggi &gt; Rimuovi sicurezza</b> toglie la protezione (serve la password dei permessi).
<b>Proteggi &gt; Sblocca con password...</b> ti permette di modificare un file con restrizioni, e
accetta la password dei permessi di un file che già consente la modifica, così puoi cambiarne la
protezione. Proprietà di sicurezza e Rimuovi sicurezza chiedono prima quella password quando il
file ne ha una.</p>
<p>Un file protetto contro le modifiche si apre senza messaggi (il titolo della finestra riporta
[protetto] e la barra di stato spiega il motivo); se provi a modificarlo, ti viene spiegato e
indicato Sblocca con password.</p>
<p class="tip">Per ora non si possono aggiungere firme digitali e marche temporali a un PDF
protetto da password: rimuovi la sicurezza, firma la versione definitiva e non aggiungere una
password in seguito (renderebbe non valida la firma).</p>
<h3 id="sign-10">Il salvataggio mantiene la protezione</h3>
<p>Un file protetto da password resta protetto quando salvi le modifiche, esattamente com'era:
stessa crittografia, stessa password di apertura, stessa password dei permessi e stesse
restrizioni, anche se non conosci la password dei permessi. (Solo nel raro caso in cui la
protezione non possa essere mantenuta, KanzonasPDF chiede le password originali.)</p>
<p>Usa Proprietà di sicurezza (la nuova protezione usa AES-256) o Rimuovi sicurezza per cambiare
la protezione di proposito.</p>
<h3 id="sign-11">Il salvataggio mantiene le firme</h3>
<p>Un file con firma digitale che non hai modificato viene salvato come copia esatta (Salva o
Salva con nome), così le sue firme restano valide. Solo dopo "Modifica comunque" il salvataggio lo
modifica, e allora la firma non risulta più valida.</p>


<h2 id="audit-fixes">Protezione e modifica sicura</h2>
<p class="intro">Come l'oscuramento, il salvataggio, la stampa e le autorizzazioni di un documento
mantengono privato ciò che è privato.</p>
<h3 id="audit-fixes-redaction">Oscuramento e Cerca e oscura</h3>
<p class="where">Proteggi &gt; Oscuramento; Documento &gt; Oscuramento</p>
<p>Applica oscuramenti rimuove qualsiasi tracciato vettoriale che tocca un segno, anche la parte
del tracciato che si trova fuori dal riquadro. L'applicazione elimina anche metadati, allegati,
testo nascosto e script, a meno che tu non disattivi questa opzione.</p>
<p>Cerca e oscura sostituisce il testo con [redacted] in note e commenti (vengono riscritti da
capo, quindi nessuna copia del testo resta nel loro aspetto o nei loro dati privati) e rimuove
completamente i timbri, le immagini e i file allegati che lo contengono, compresi i dati privati e
l'aspetto dei timbri.</p>
<p>Cerca e oscura esamina solo il testo delle annotazioni visibili (commenti, etichette dei timbri,
nomi e date), non i loro colori o le loro forme, quindi oscurare una parola come "fill" non elimina
annotazioni che non c'entrano.</p>
<p class="tip">Controlla il risultato prima di condividerlo.</p>
<h3 id="audit-fixes-saving">Salvare un PDF protetto</h3>
<p>Quando salvi le modifiche a un PDF già protetto, la sua protezione resta esattamente com'era: la
stessa password di apertura, la stessa password delle autorizzazioni e le stesse autorizzazioni,
senza bisogno di alcuna password. Così un modulo bloccato con una password delle autorizzazioni
che non conosci si può comunque compilare e salvare, e resta bloccato. (Solo nel raro caso in cui
la protezione non si possa mantenere, KanzonasPDF chiede le password originali; se la richiesta
non va a buon fine o viene annullata, il file esistente resta intatto.)</p>
<ul>
<li>I documenti appena protetti vengono esclusi dai backup automatici, e una copia di recupero
esistente viene rimossa quando si aggiunge la protezione.</li>
<li>Ogni copia di recupero ha una propria identità univoca, anche per file con lo stesso
nome.</li>
</ul>
<h3 id="audit-fixes-print">Stampa</h3>
<p class="shortcut">Ctrl+P</p>
<p class="where">File &gt; Stampa...; scheda Stampa; la barra degli strumenti (le icone a sinistra
delle schede della barra multifunzione)</p>
<p><b>Stampa</b> apre la finestra di stampa di KanzonasPDF con un'anteprima di ogni foglio così
come verrà stampato. Usa le frecce sotto l'anteprima per vedere ogni foglio. Lì scegli:</p>
<ul>
<li>la stampante e le copie;</li>
<li>quali pagine: Tutte, Pagina corrente o un elenco come 1-3, 5;</li>
<li>l'orientamento: Automatico ruota ogni foglio per adattarlo alla sua pagina;</li>
<li>le dimensioni: Adatta alla carta, Dimensioni reali (che riduce solo le pagine troppo grandi)
oppure Scala personalizzata;</li>
<li><b>Scala personalizzata</b>: la pagina viene stampata esattamente alla percentuale scritta
accanto alle dimensioni, come 100% (le sue dimensioni reali), 99,5% o 101%, centrata e mai
adattata, così un disegno o un modello mantiene la sua scala. Ciò che non entra nel foglio viene
tagliato, come mostra l'anteprima;</li>
<li><b>Carta</b>: i formati di carta della stampante (senza stampante, i formati da ufficio e
quelli per disegni ANSI e Architettura); <b>Imposta pagina...</b> imposta i margini;</li>
<li>se stampare le annotazioni e i campi modulo;</li>
<li><b>Scurisci le linee sottili</b> (attivo a meno che tu non lo disattivi): ogni linea viene
stampata larga almeno 0,15 pt e continua, così le linee sottilissime dei disegni non risultano
sbiadite o interrotte; se è disattivato, le linee vengono stampate esattamente sottili come
sono;</li>
<li><b>Segni di taglio</b> (vedi <a href="#printprod">Produzione di stampa</a>);</li>
<li><b>Annotazioni fuori dalle pagine</b> (proposto solo quando una pagina ha annotazioni accanto,
nel grigio): <b>Escludile</b> (viene stampata solo la pagina, come in qualsiasi programma PDF),
<b>Sullo stesso foglio</b> (il foglio comprende la pagina e ciò che le sta accanto, quindi la
pagina viene stampata più piccola; con Scala personalizzata mantiene la sua scala e ciò che non entra viene tagliato) oppure <b>Su un foglio aggiuntivo dopo la pagina</b> (la pagina
viene stampata alla sua dimensione, così un disegno resta in scala, e il foglio successivo la
mostra sbiadita con ciò che le sta accanto al suo posto).</li>
</ul>
<p>Ogni documento ricorda con cosa è stato stampato l'ultima volta (stampante, carta, copie,
pagine e il resto) e apre la finestra Stampa così.</p>
<p class="tip"><b>Una stampante che stampa un po' più piccolo o più grande</b>: stampa un righello o
una lunghezza nota con Scala personalizzata al 100%, misurala e cambia la scala per compensare la
differenza (1% più corta: stampa al 101%).</p>
<p>Le pagine vengono stampate alla risoluzione della stampante fino a 600 dpi, elaborate una
striscia alla volta, così anche i disegni grandi escono nitidi senza usare molta memoria.
Annotazioni e campi modulo seguono la propria impostazione di stampa, come in Acrobat: quelli fatti
per comparire solo sullo schermo non vengono stampati, mentre quelli fatti per essere stampati ma
non mostrati sullo schermo sì.</p>
<p>Durante la stampa, una piccola finestra indica a quale pagina è arrivata; <b>Annulla</b> in
quella finestra interrompe il lavoro.</p>
<h3 id="audit-fixes-permissions">Cosa consentono le autorizzazioni</h3>
<ul>
<li>Copiare, estrarre ed esportare richiedono l'autorizzazione alla copia, e lo stesso vale per
Combina file e Inserisci pagine da file per ogni PDF da cui prendono le pagine: un PDF che non
consente la copia viene rifiutato, a meno che tu non digiti la sua password delle autorizzazioni
(del proprietario) quando ti viene chiesta.</li>
<li>Stampa richiede l'autorizzazione alla stampa e usa al massimo 150 dpi quando la stampa ad alta
qualità è vietata.</li>
<li>La compilazione dei moduli e l'aggiunta di annotazioni rispettano autorizzazioni separate:
firmare un campo modulo o inserirvi la data richiede solo <b>Compilazione dei campi modulo e
firma</b>, mentre mettere una firma o la data in qualsiasi altro punto della pagina modifica la
pagina.</li>
<li>Un modulo con soli campi firma vuoti non è firmato, quindi si apre per la compilazione anche se
è protetto.</li>
</ul>
<h3 id="audit-fixes-other">Appiattisci, esportazione in Excel e OCR</h3>
<ul>
<li>Appiattire le pagine selezionate mantiene le etichette di pagina, i collegamenti in uscita (e
ciò che lega un collegamento alla sua sottolineatura e alle sue parole) e la calibrazione del
disegno.</li>
<li>Appiattisci lascia come segni i segni di oscuramento non ancora applicati.</li>
<li>L'esportazione in Excel scrive il testo del PDF come testo letterale nelle celle, compreso il
testo che inizia con un segno di uguale.</li>
<li>L'OCR disattiva la telemetria di ONNX Runtime prima di creare le sessioni di
riconoscimento.</li>
</ul>


<h2 id="document">Strumenti per i documenti</h2>
<p class="intro">Riconosci il testo delle scansioni, metti intestazioni, filigrane e sfondi sulle
pagine, salva copie più piccole o d'archivio, confronta revisioni ed esporta.</p>
<h3 id="document-0">Riconosci testo (OCR)</h3>
<p class="where">Strumenti &gt; Riconosci testo (OCR)...; scheda Pagine &gt; Converti</p>
<ol>
<li>Scegli le <b>pagine</b>: Tutte, la pagina corrente o un elenco come 1-3, 7.</li>
<li>Scegli se <b>saltare le pagine che contengono già testo</b> (attivo per impostazione
predefinita, così il testo non viene duplicato).</li>
<li>Scegli la <b>precisione</b> (sotto).</li>
</ol>
<p>Rende le pagine scansionate ricercabili e selezionabili. Ogni lettera letta entra nella pagina, quindi Trova la trova.</p>
<p>Le precisioni:</p>
<ul>
<li><b>Veloce</b> (150 dpi): scansioni pulite con testo di dimensioni normali.</li>
<li><b>Normale</b> (300 dpi).</li>
<li><b>Alta</b> (400 dpi, e verifica ogni orientamento): caratteri piccoli, scansioni scadenti e
pagine di lato o capovolte; la più lenta.</li>
<li><b>Automatica</b> (l'impostazione predefinita): legge ogni pagina in modo veloce e la
rielabora ad alta risoluzione solo quando il testo risulta piccolo o poco chiaro.</li>
</ul>
<p>Una precisione maggiore richiede più tempo, e non rende mai una scansione più nitida di com'è
stata acquisita (aggiungerebbe solo sfocatura), quindi su una scansione a 200 dpi Normale e Alta
leggono a 200 dpi. La tua scelta viene ricordata.</p>
<p><b>Lingue:</b> legge le lingue scritte in lettere latine, con i loro accenti (inglese, spagnolo, francese, tedesco, italiano, portoghese, olandese, le lingue nordiche, polacco, ceco, ungherese...), il cinese e i kana giapponesi; il greco e il turco solo in parte, e non il cirillico, il coreano o l'arabo.</p>
<p>Una pagina viene letta una porzione alla volta, e ciascuna viene disegnata solo quando viene
letta, quindi anche una tavola di 42 x 30 pollici in Alta richiede circa la stessa memoria di una
pagina Letter. La memoria usata dall'OCR torna al sistema al termine, e quella del motore OCR
stesso (circa 65 MB) due minuti dopo l'ultima pagina letta.</p>
<p>Con qualsiasi precisione, una pagina scansionata capovolta viene riconosciuta e letta
raddrizzata, e le righe capovolte o in verticale sulla pagina ricevono il loro testo dove si
trovano le lettere, così Trova e Cerca e oscura coprono le parole giuste.</p>
<p>Le parole che il motore attacca tra loro (spesso legge una riga in maiuscolo come
GENERALNOTES) riprendono i loro spazi dai vuoti che le separano nella scansione, così Trova, la
copia ed Esporta in Word vedono parole separate. Gli spazi che il motore ha letto restano
sempre.</p>
<p class="tip">Modifica testo poi cambia le parole della scansione con un font corrispondente (vedi
<a href="#edittext">Modificare il testo del PDF</a>), ed Esporta in Word ne fa paragrafi e
tabelle (vedi <a href="#document-8">Esporta</a>).</p>
<h3 id="document-1">Oscuramento</h3>
<p class="shortcut">Shift+R</p>
<p class="where">Documento &gt; Oscuramento; Proteggi &gt; Oscuramento</p>
<p>Lo strumento Oscura (segna testo o area) o Cerca e oscura segnano le aree; Applica oscuramenti
rimuove in modo permanente ciò che c'è sotto. Un tracciato vettoriale che tocca un segno viene
rimosso anche oltre il riquadro. L'applicazione elimina metadati, allegati, testo nascosto e
script, a meno che tu non lo disattivi. I dettagli sono in <a href="#sign-7">Oscuramento</a>.</p>
<p class="tip">Controlla il risultato prima di condividerlo.</p>
<h3 id="document-2">Intestazione &amp; piè di pagina, numeri di pagina, Bates</h3>
<p class="where">Documento &gt; Intestazione &amp; piè di pagina, numeri di pagina, Bates...;
Documento &gt; Filigrana...; scheda Pagine &gt; Documento (Filigrana sotto la freccia di
Intestazione e piè di pagina)</p>
<p>Un'intestazione, un piè di pagina o una <b>Filigrana</b> può essere in qualsiasi lingua: arabo,
persiano o ebraico (scritti da destra a sinistra, con le lettere unite), cinese, greco, russo... I
loro caratteri sono incorporati nel PDF, e il testo si copia e si cerca così come è stato
scritto.</p>
<p>Lo stesso vale per i nomi e le note che Confronta documenti scrive sulle sue pagine e nel suo
riepilogo.</p>
<h3 id="document-compress">Comprimi (salva una copia più piccola)</h3>
<p class="where">Documento &gt; Comprimi (salva una copia più piccola)...; scheda Pagine &gt;
Documento</p>
<p><b>Comprimi (salva una copia più piccola)</b> chiede la qualità delle immagini:</p>
<ul>
<li><b>Stessa qualità (immagini non ridotte)</b> mantiene i pixel di ogni immagine così come
sono.</li>
<li>Le altre tre (150, 100 e 72 dpi) portano a quella risoluzione le immagini più nitide.</li>
</ul>
<p>Ogni scelta ritaglia un'immagine alla parte che si vede: un'immagine mostrata solo in parte (un
foglio scansionato incollato in un riquadro, come potevano esserlo le catture incollate con
versioni precedenti di KanzonasPDF) mantiene solo i pixel del riquadro, copiati esattamente, così
la copia è più piccola e si disegna più in fretta. Un'immagine usata anche da un'annotazione o da
un motivo resta intera.</p>
<p>La copia più piccola mantiene la protezione con password del documento (password di apertura,
permessi), oppure la protezione impostata in Proprietà di sicurezza e non ancora salvata.</p>
<p>Alla fine, il messaggio mostra le dimensioni prima e dopo e in cosa vanno i byte della copia:
immagini (le più grandi, con la dimensione in pixel e la risoluzione), caratteri, il disegno e il
testo delle pagine, allegati e tutto il resto, e chiede se aprire subito la copia più
piccola.</p>
<h3 id="document-flatten">Appiattisci</h3>
<p class="where">Documento &gt; Appiattisci...; Strumenti &gt; Appiattisci...; scheda Pagine &gt;
Converti</p>
<p><b>Appiattisci</b> rende le annotazioni, i campi modulo o entrambi parte permanente della
pagina. Hanno lo stesso aspetto, ma nessun programma PDF li riconosce più come annotazioni o
campi.</p>
<ul>
<li><b>Annotazioni e campi modulo</b>: tutti i commenti e le annotazioni, e ciò che è stato scritto,
spuntato o scelto nel modulo.</li>
<li><b>Solo campi modulo (le annotazioni restano annotazioni)</b>: le risposte del modulo diventano
parte della pagina, e commenti e annotazioni restano modificabili. Serve per inviare un modulo
compilato le cui risposte non si possono più cambiare nel modulo.</li>
<li><b>Pagine</b>: tutte le pagine o solo la pagina corrente. Con solo la pagina corrente, i campi
delle altre pagine restano compilabili.</li>
</ul>
<p><b>I segni di oscuramento</b> non ancora applicati non vengono mai appiattiti: chiede se
applicarli prima o lasciarli come segni.</p>
<p><b>Annulla</b> funziona finché non chiudi il file. Se potresti compilare di nuovo il modulo,
salvane prima una copia (File &gt; Salva con nome...).</p>
<p><b>Solo commenti e annotazioni</b>, con il modulo ancora compilabile: <a href="#review-10">Appiattisci
commenti</a>. Quella sezione spiega anche perché appiattire non è un blocco.</p>
<p><b>Molti file</b>: Strumenti &gt; Elaborazione batch..., passaggio Appiattisci campi modulo (vedi
<a href="#batch-1">Passaggi</a>).</p>
<h3 id="document-3">Salva come PDF/A</h3>
<p class="where">File &gt; Salva come PDF/A...</p>
<p>Salva una copia d'archivio conforme a PDF/A-2b (ISO 19005-2, livello B), lo standard per
mantenere un documento leggibile e con lo stesso aspetto per decenni, spesso richiesto da
tribunali, uffici pubblici e archivi. Nella copia:</p>
<ul>
<li>ogni font è incorporato (un font standard non incorporato, come Helvetica, Times, Courier,
Symbol e ZapfDingbats, o Arial, Times New Roman e Courier New, che vengono mostrati con questi,
viene incorporato dalle copie di KanzonasPDF, gli stessi font con cui li mostra, così il testo
appare e misura esattamente come prima);</li>
<li>i colori sono definiti da un profilo colore (un intento di output sRGB, e un profilo CMYK per i
colori CMYK);</li>
<li>i metadati dichiarano che è PDF/A, con titolo, autore, oggetto e parole chiave uguali nelle
proprietà del documento e nei metadati XMP;</li>
<li>non c'è JavaScript né alcuna azione che avvia un programma, riproduce contenuti multimediali o
si esegue da sola (i collegamenti a pagine e indirizzi web restano);</li>
<li>ogni commento e annotazione ha un proprio aspetto ed è impostato per la stampa, e quelli
nascosti vengono rimossi (PDF/A mostra ogni annotazione, quindi una nascosta apparirebbe);</li>
<li>i campi modulo vengono disegnati (invece di lasciarlo al visualizzatore) e perdono le loro
azioni;</li>
<li>le impostazioni dei livelli ricevono un nome;</li>
<li>funzioni di trasferimento, metodi di fusione sconosciuti, smussatura delle immagini ingrandite,
compressione LZW (anche delle immagini scritte nel contenuto di una pagina) e versioni PDF
successive alla 1.7 vengono sostituiti da ciò che PDF/A consente, senza cambiare l'aspetto delle
pagine.</li>
</ul>
<p>Gli <b>allegati</b> restano: quando sono tutti a loro volta file PDF/A, la copia è PDF/A-2b;
altrimenti è PDF/A-3b, la parte dello standard che consente qualsiasi file allegato (ciascuno
viene allora elencato come file associato al documento, con il suo tipo).</p>
<p>Le <b>firme digitali</b> vengono rimosse (i campi restano, vuoti): la copia è un nuovo file, nel
quale non potrebbero essere valide; firma la copia se serve una firma.</p>
<p>Un documento <b>protetto da password</b> non può essere salvato come PDF/A (un archivio deve
aprirsi senza password): rimuovi prima la sua sicurezza (Proteggi &gt; Rimuovi sicurezza).</p>
<p>Il nome proposto è quello del documento con l'aggiunta di _PDFA. Come dopo Salva con nome, la
scheda mostra poi la copia (le modifiche non salvate sono lì; il file originale resta com'era), e
una finestra indica cosa è stato cambiato ed elenca ciò che non è stato possibile correggere,
ciascuno con la sua pagina.</p>
<h3 id="document-4">Verifica PDF/A</h3>
<p class="where">File &gt; Verifica PDF/A...</p>
<p>Elenca ciò che impedisce al documento, così com'è ora, di essere PDF/A, per tipo, ciascuna voce
con la sua pagina (fai doppio clic su una riga per andarci) e se Salva come PDF/A la corregge; un
pulsante lì lo salva come PDF/A. Ciò che non si può correggere:</p>
<ul>
<li>un font non incorporato che non è uno dei font standard (ricrea il PDF con i font
incorporati);</li>
<li>un font standard le cui larghezze dei caratteri nel file differiscono da quelle del font
standard;</li>
<li>una pagina più grande di 200 pollici o più piccola di 3 punti;</li>
<li>PostScript, parti conservate in altri file o una compressione insolita;</li>
<li>un testo più lungo di 32.767 byte (un commento molto lungo);</li>
<li>istruzioni di disegno annidate per più di 28 livelli.</li>
</ul>
<p class="tip">Verifica i requisiti comuni di PDF/A-2b (e di PDF/A-3b per un file che dichiara di
esserlo), non tutti: per una convalida formale, usa <b>veraPDF</b>, gratuito, della PDF
Association (verapdf.org).</p>
<h3 id="document-props">Proprietà del documento...</h3>
<p class="where">File &gt; Proprietà del documento...</p>
<p>Mostra titolo, autore, oggetto e parole chiave del documento, che puoi cambiare, e che cos'è il
file.</p>
<p><b>Il titolo</b>, <b>l'autore</b>, <b>l'oggetto</b> e <b>le parole chiave</b> sono ciò che
archivi di documenti, gestori di file e motori di ricerca mostrano del file e in cui cercano.
Separa le parole chiave con virgole.</p>
<p><b>OK</b> li cambia in un solo passo, che Annulla annulla. Salva li scrive nel file, con la data
in cui sono stati cambiati.</p>
<p><b>Compila</b> suggerisce un titolo dall'intestazione della prima pagina (o dal nome del
file), il tuo nome come autore (quello di Modifica &gt; Nome dell'autore delle annotazioni) e il
tipo di documento come parola chiave. Niente viene salvato finché non fai clic su OK.</p>
<p><b>Che cosa cambia</b>:</p>
<ul>
<li><b>Una casella vuota</b>, o con un valore inutile messo da un programma (Untitled, "Microsoft
Word - Document1.docx", Administrator), riceve il suggerimento, indicato come Suggerito.</li>
<li><b>Una casella con un valore proprio</b> lo mantiene, con il suggerimento sotto: fai clic per
usarlo.</li>
<li><b>Parole chiave</b>: il tipo di documento si aggiunge alle parole chiave già presenti.</li>
</ul>
<p><b>Tipi di documento</b>: fattura, ricevuta, ordine d'acquisto, preventivo, estratto conto,
contratto, lettera, biglietto da visita, disegno e modulo, riconosciuti dalle parole delle prime
pagine e dalle dimensioni della pagina (un biglietto da visita dalle dimensioni, uno scontrino
dalla pagina stretta, un disegno dal foglio grande). Se non è chiaro, non ne viene suggerito
nessuno. Una scansione ha bisogno prima del suo testo (Strumenti &gt; Riconosci testo
(OCR)...).</p>
<p>Un file può contenere le sue proprietà due volte: nelle informazioni del documento e nei
metadati XMP (un file PDF/A deve farlo). Vengono cambiate entrambe, così dicono sempre la stessa
cosa.</p>
<p>Sotto: nome, cartella e dimensione del file, le sue pagine e le dimensioni della prima pagina,
la versione PDF, il programma con cui è stato creato (<b>Applicazione</b>) e quello che ha
scritto il PDF (<b>Produttore PDF</b>), quando è stato creato e modificato l'ultima volta, la sua
protezione, se dichiara di essere PDF/A e se ha i tag per i lettori di schermo.</p>
<p>Per cambiarle in molti file insieme, usa il passo Imposta proprietà documento di
<a href="#batch-properties">Elaborazione batch</a>.</p>
<p class="tip">Un PDF protetto dalle modifiche mostra le sue proprietà ma non si possono
cambiare.</p>
<h3 id="document-5">Confronta documenti...</h3>
<p class="where">File &gt; Confronta documenti...; Documento &gt; Confronta documenti...; scheda
Pagine &gt; Documento</p>
<ol>
<li>Scegli la revisione precedente (se è protetta da password, KanzonasPDF ne chiede la
password).</li>
<li>Scegli come confrontare. Il metodo adatto viene scelto per te (testo quando entrambi i
documenti hanno un livello di testo nella maggior parte delle pagine); puoi scegliere l'uno o
l'altro.</li>
</ol>
<p><b>Testo, parola per parola</b> è per tutto ciò che va a capo in modo variabile (lettere,
capitolati, permessi, relazioni): le parole dei due documenti vengono confrontate nell'ordine di
lettura, così il testo che si è solo spostato di una riga o di una pagina non è una modifica.</p>
<ul>
<li>Il risultato è una copia di questo documento con le parole aggiunte evidenziate in blu, un
segno rosso dove sono state rimosse parole del precedente (il commento del segno dice quali parole)
e un riquadro attorno a ogni immagine aggiunta, rimossa o ridimensionata.</li>
<li>Ogni modifica è un'annotazione il cui commento dice cosa è cambiato ("Prima: July 13  |  Ora:
draft"), elencata nell'Elenco annotazioni.</li>
<li>Una pagina di riepilogo alla fine le elenca tutte; una modifica ripetuta su ogni pagina
(un'intestazione) compare una sola volta con le sue pagine.</li>
<li>Un paragrafo spostato conta come rimosso in un punto e aggiunto nell'altro.</li>
<li>Una pagina scansionata senza livello di testo viene confrontata solo come immagine (esegui
prima l'OCR su entrambi i documenti per confrontarne le parole).</li>
</ul>
<p><b>Disegni, sovrapposti</b> è per piante e tavole: un nuovo documento sovrappone i due in ogni
pagina: rosso = solo nel precedente, blu = solo in questo, grigio = invariato, con ogni area
modificata racchiusa in una nuvola ed elencata nell'Elenco annotazioni.</p>
<ul>
<li>Se il disegno si è spostato sul foglio tra una revisione e l'altra (ristampato con un margine
diverso, per esempio), le pagine vengono prima allineate, così compaiono solo le modifiche reali;
la parte superiore della pagina indica di quanto si è spostato.</li>
<li>Una revisione stampata su un altro formato di carta (una tavola 24x36 e la sua stampa 11x17)
viene scalata alla dimensione della precedente, con una certa tolleranza per le linee più spesse
di una stampa ridotta, e la parte superiore della pagina lo indica.</li>
</ul>
<p class="tip">Due stampe dello stesso disegno non dovrebbero quindi mostrare modifiche; se un
risultato ha modifiche ovunque, i due file non sono lo stesso disegno alla stessa scala.</p>
<h3 id="document-6">Rimuovi filigrane...</h3>
<p class="where">Documento &gt; Rimuovi filigrane...</p>
<p>Toglie le filigrane dalla pagina corrente, da tutte le pagine o da pagine come 1-3, 7. Ctrl+Z
annulla l'operazione. Trova:</p>
<ul>
<li>le filigrane aggiunte con Documento &gt; Filigrana;</li>
<li>quelle aggiunte da app che le contrassegnano come filigrane (Adobe Acrobat, PDF-XChange e
altre);</li>
<li>le annotazioni filigrana.</li>
</ul>
<p class="tip">Una "filigrana" che è solo testo normale o un'immagine nella pagina non si può
distinguere dal resto della pagina; rimuovila con Cancella contenuto o Modifica oggetti.</p>
<h3 id="document-7">Sfondo...</h3>
<p class="where">Documento &gt; Sfondo...; scheda Pagine &gt; Documento, sotto la freccia di
Intestazione e piè di pagina</p>
<p>Mette una di queste cose dietro tutto ciò che si trova sulla pagina, con l'opacità che
scegli:</p>
<ul>
<li>una <b>tinta unita</b>;</li>
<li>una <b>sfumatura</b>: due colori, dall'alto in basso, dal basso in alto, da sinistra a destra
o in diagonale;</li>
<li>un'<b>immagine</b>: Adatta, Riempi, Estendi a tutta la pagina, o Centra alle dimensioni
originali.</li>
</ul>
<p>Applicalo alla pagina corrente, a tutte le pagine o a pagine come 1-3, 7. Viene salvato nel
file, così tutti lo vedono, e non viene riconosciuto come testo. Aggiungere uno sfondo a una pagina
che ne ha già uno lo sostituisce.</p>
<p><b>Documento &gt; Rimuovi sfondo...</b> lo toglie dalla pagina corrente, da tutte le pagine o
dalle pagine che indichi; Ctrl+Z annulla entrambe le operazioni.</p>
<p class="tip">Uno sfondo non può trasparire da una pagina scansionata, perché la scansione è
un'immagine che copre l'intera pagina; per queste usa una Filigrana.</p>
<h3 id="document-8">Esporta</h3>
<p class="where">File &gt; Esporta in</p>
<ul>
<li>Microsoft Word (.docx), Microsoft Excel (.xlsx), Microsoft PowerPoint (.pptx);</li>
<li>Disegno AutoCAD (.dxf);</li>
<li>Immagini (PNG), Immagini (JPEG);</li>
<li>Testo semplice (.txt).</li>
</ul>
<p>Word crea paragrafi, tabelle e immagini dalla pagina, da modificare in Word. Una pagina girata
con Ruota pagine esce come la vedi.</p>
<p><b>I disegni</b> di una pagina (un pezzo, uno schema elettrico, un logo) entrano come
immagini, con le loro etichette scritte sopra.</p>
<p><b>I segni</b> di un font di segni (un numero cerchiato, un simbolo di Wingdings) entrano
come piccole immagini, perché Word li mostrerebbe in un altro font, come lettere o quadratini.</p>
<p><b>Le tabelle a righe ombreggiate</b> (una riga grigia sì e una no, senza linee) diventano
tabelle di Word, con le colonne allineate.</p>
<p>Le <b>pagine scansionate</b> devono prima avere il testo riconosciuto (Strumenti &gt; Riconosci
testo (OCR)..., o l'OCR del tuo scanner). Allora:</p>
<ul>
<li>ogni riga è scritta come testo, nel font, nella dimensione e nel colore che corrispondono
alla scansione; le parole in grassetto e in corsivo restano in grassetto e in corsivo, parola
per parola, e un titolo sottolineato resta sottolineato;</li>
<li>le linee di una tabella o di un modulo diventano una tabella di Word;</li>
<li>le linee su cui scrivere di un modulo (accanto a un'etichetta, o sopra di essa come per una
firma) diventano trattini bassi (______) dove si trovano, e le sue caselle diventano caratteri
di casella (&#9744;, &#9746; se spuntate), così puoi compilare il modulo in Word;</li>
<li>il resto di ciò che è stampato (un logo, una firma, un timbro) entra come immagini.</li>
</ul>
<p>Confronta il testo con la scansione: il riconoscimento può leggere male qualche lettera. Una
pagina scansionata senza testo riconosciuto entra come un'unica immagine. Il messaggio alla fine
dell'esportazione elenca le pagine scansionate di ciascun tipo.</p>
<p>PowerPoint crea una diapositiva per pagina:</p>
<ul>
<li>il testo della pagina in caselle di testo che puoi modificare (una per riga), nel suo
carattere, dimensione e colore, dove si trova sulla pagina;</li>
<li>sopra un'immagine del resto della pagina: i suoi disegni, immagini e annotazioni, che non si
possono modificare come forme di PowerPoint;</li>
<li>il testo della pagina, di nuovo, nelle note del relatore della diapositiva.</li>
</ul>
<p>Il testo che non è orizzontale (ruotato, o scritto lungo un disegno) resta nell'immagine. Le
pagine scansionate con testo riconosciuto sono lette come per Word, quindi anche il loro testo
esce come testo. Un carattere che il computer non ha, PowerPoint lo mostra con uno simile.</p>
<p>Le immagini sono una per pagina, con il nome che scegli più il numero di pagina (plan_p1.png,
plan_p2.png...); se qualcuna esiste già, ti viene chiesto una sola volta prima di
sostituirle.</p>


<h2 id="accessibility">Accessibilità</h2>
<p class="intro">Le persone cieche o ipovedenti leggono i PDF con i lettori di schermo, che seguono
i <b>tag</b> del documento: la sua struttura (titoli, paragrafi, elenchi, tabelle, figure),
l'ordine in cui leggerli e le descrizioni delle immagini.</p>
<p>Le leggi chiedono sempre più spesso PDF accessibili (negli Stati Uniti, il Titolo II dell'ADA
per le amministrazioni statali e locali e la Section 508 per le agenzie federali; nell'UE, l'Atto
europeo sull'accessibilità); gli standard a cui rimandano sono le WCAG 2.1 e, per i PDF,
<b>PDF/UA</b> (ISO 14289-1).</p>
<p>I comandi si trovano in <b>Documento &gt; Accessibilità</b>; Verifica accessibilità, Tag
automatici e Testo alternativo si trovano anche nella scheda Pagine, sotto la freccia del gruppo
Documento, e la tavolozza dei comandi (Ctrl+Shift+P) li trova tutti per nome. Ogni modifica è un
unico passo che Ctrl+Z annulla, e le pagine restano identiche a prima.</p>
<h3 id="accessibility-0">Verifica accessibilità...</h3>
<p class="where">Documento &gt; Accessibilità &gt; Verifica accessibilità...; scheda Pagine &gt;
Documento, sotto la freccia del gruppo</p>
<ol>
<li>Seleziona una riga dell'elenco e fai clic su <b>Correggi...</b>.</li>
<li>La verifica viene eseguita di nuovo.</li>
</ol>
<p>Elenca ciò che impedisce al documento, così com'è ora, di essere accessibile, per tipo (il
documento, il contenuto delle pagine e i tag, i titoli, gli elenchi, le tabelle e le figure, i
collegamenti e i commenti, i campi modulo, i font), ognuno con la sua pagina (fai doppio clic su
una riga per andarci), la regola che viola (la clausola di PDF/UA e la condizione di errore del
<b>Matterhorn Protocol</b>, la lista di controllo di PDF/UA della PDF Association) e la correzione
disponibile qui.</p>
<p>Controlla ciò che un programma può controllare:</p>
<ul>
<li>il documento ha i tag, e ogni elemento di contenuto ha un tag o è contrassegnato come
artefatto (decorazione);</li>
<li>titolo e lingua;</li>
<li>figure e formule con testo alternativo;</li>
<li>tabelle con celle di intestazione che indicano a cosa fanno da intestazione;</li>
<li>titoli che partono da H1 senza saltare livelli;</li>
<li>elenchi e tabelle costruiti come prevede il formato PDF;</li>
<li>collegamenti, campi modulo e commenti con tag e descrizione;</li>
<li>ordine di tabulazione;</li>
<li>font incorporati e testo leggibile come lettere (Unicode);</li>
<li>impostazioni di sicurezza che consentono la lettura ai lettori di schermo;</li>
<li>segnalibri nei documenti di più di 20 pagine (la sua correzione, <b>Crea segnalibri</b>, li
crea dai titoli dei tag in un documento con tag, altrimenti dall'aspetto dei titoli, con la stessa
anteprima di Documento &gt; Strumenti segnalibri).</li>
</ul>
<p>L'ultimo gruppo elenca ciò che solo una persona può valutare: l'ordine di lettura ha senso, il
testo alternativo dice cosa mostra ogni immagine, i colori hanno un contrasto sufficiente (le WCAG
chiedono 4,5:1, 3:1 per il testo grande), intestazioni e piè di pagina sono artefatti, il testo
riconosciuto è corretto.</p>
<p class="tip">Per una convalida formale, usa <b>PAC 2024</b> (gratuito, per Windows,
pac.pdf-accessibility.org) o il profilo PDF/UA di <b>veraPDF</b> (verapdf.org).</p>
<h3 id="accessibility-1">Tag automatici...</h3>
<p class="where">Documento &gt; Accessibilità &gt; Tag automatici...; scheda Pagine &gt; Documento,
sotto la freccia del gruppo</p>
<p>Assegna i tag a un documento che non ne ha, ricavandoli da ciò che disegnano le pagine:</p>
<ul>
<li><b>titoli</b> (righe brevi più grandi o in grassetto; i livelli sono ordinati per dimensione in
tutto il documento, partono da H1 e non ne saltano mai uno);</li>
<li><b>paragrafi</b>;</li>
<li><b>elenchi</b> (righe che iniziano con un punto elenco o un numero come 1., a) o (iv): il punto
elenco o il numero diventa l'etichetta della voce);</li>
<li><b>tabelle</b> disegnate con linee attorno a ogni cella (la prima riga diventa l'intestazione
delle colonne quando si distingue: in grassetto, più grande, o parole sopra numeri);</li>
<li><b>figure</b> (immagini; una scansione con il testo riconosciuto sopra è una decorazione, e
viene letto il suo testo);</li>
<li><b>collegamenti</b> (con le parole che coprono), <b>campi modulo</b> e <b>commenti</b>;</li>
<li><b>artefatti</b>, che i lettori di schermo saltano: <b>intestazioni, piè di pagina e numeri di
pagina</b> (le stesse parole in alto o in basso su molte pagine) e linee, riquadri e altri
disegni.</li>
</ul>
<p>L'<b>ordine di lettura</b> va dall'alto in basso, con le colonne lette una dopo l'altra, da
sinistra a destra. Chiede il titolo e la lingua del documento (si impostano insieme).</p>
<p>È adatto a layout semplici ed è prudente: ciò che non riesce a riconoscere con certezza riceve
il tag di paragrafo. Non riconosce gli elenchi annidati (vengono letti come uno solo), le tabelle
senza linee o con celle unite (lette come paragrafi), le didascalie, le note a piè di pagina, le
formule e i grafici disegnati con linee (artefatti: descrivili nel testo o nel testo alternativo
di una figura).</p>
<ul>
<li>Un documento che ha già i tag resta com'è.</li>
<li>Una pagina i cui caratteri non si possono abbinare alle istruzioni di disegno (un font
insolito) riceve il tag di un unico paragrafo, e la finestra finale lo segnala.</li>
<li>Una pagina che ha già contenuto contrassegnato (un programma le aveva assegnato i tag, poi
rimossi, come fanno alcuni strumenti) riceve i tag in base a quei contrassegni: ogni parte
contrassegnata diventa un elemento del tipo indicato dal contrassegno (un paragrafo quando il tipo
non è standard), il resto come qualsiasi contenuto aggiunto a una pagina con tag; la finestra
indica quali pagine.</li>
</ul>
<p class="tip">Poi descrivi le figure (Testo alternativo) ed esegui Verifica accessibilità.</p>
<h3 id="accessibility-2">Testo alternativo...</h3>
<p class="where">Documento &gt; Accessibilità &gt; Testo alternativo...; scheda Pagine &gt;
Documento, sotto la freccia del gruppo</p>
<p>Elenca le figure del documento, ognuna con la sua immagine: scrivi una descrizione (cosa mostra
o a cosa serve, in una o due frasi), oppure seleziona <b>Decorativa</b> per un'immagine che ha solo
funzione decorativa: diventa un artefatto ed esce dai tag.</p>
<p>A un documento senza tag viene proposto prima Tag automatici (le descrizioni sono conservate
nei tag).</p>
<h3 id="accessibility-3">Ordine di lettura...</h3>
<p class="where">Documento &gt; Accessibilità &gt; Ordine di lettura...</p>
<ol>
<li>Trascina un tag nell'elenco (o usa Sposta su e Sposta giù) per cambiare l'ordine.</li>
<li>Fai clic su OK.</li>
</ol>
<p>Mostra i tag della pagina corrente, numerati nell'ordine in cui li leggono i lettori di
schermo, ognuno disegnato come un riquadro sopra un'immagine della pagina. I tag di sezioni
diverse del documento restano nelle loro sezioni.</p>
<h3 id="accessibility-4">Titolo e lingua...</h3>
<p class="where">Documento &gt; Accessibilità &gt; Titolo e lingua...</p>
<p>Il titolo che i lettori di schermo annunciano, scritto nelle proprietà del documento e nei
metadati XMP, e mostrato nella barra del titolo della finestra al posto del nome del file.</p>
<p>La lingua del documento (English (United States), Español (España)... o qualsiasi tag di lingua
digitato) determina la voce e la pronuncia. La lingua proposta è quella di KanzonasPDF.</p>
<h3 id="accessibility-5">Descrizioni comando dei campi...</h3>
<p class="where">Documento &gt; Accessibilità &gt; Descrizioni comando dei campi...</p>
<p>Il nome che i lettori di schermo pronunciano per ogni campo, proposto in base alle parole
subito a sinistra o sopra il campo (altrimenti in base al nome del campo, reso leggibile):
controllali e correggili nell'elenco, poi fai clic su OK.</p>
<h3 id="accessibility-6">Descrizioni dei collegamenti...</h3>
<p class="where">Documento &gt; Accessibilità &gt; Descrizioni dei collegamenti...</p>
<p>Ciò che i lettori di schermo pronunciano per ogni collegamento, proposto in base alle parole che
copre, altrimenti in base al suo indirizzo web o alla pagina a cui porta.</p>
<h3 id="accessibility-7">Ordine di tabulazione secondo i tag</h3>
<p class="where">Documento &gt; Accessibilità &gt; Ordine di tabulazione secondo i tag</p>
<p>Su ogni pagina, Tab passa da un collegamento o campo all'altro nell'ordine dei tag.</p>
<h3 id="accessibility-8">Segna come decorativo</h3>
<p class="where">Documento &gt; Accessibilità &gt; Segna come decorativo</p>
<p>Le immagini e le forme selezionate con Modifica oggetti diventano artefatti (un'immagine con un
proprio tag di figura esce dai tag). Un'immagine che condivide il tag con del testo non si può
separare da esso qui.</p>
<h3 id="accessibility-9">Incorpora font</h3>
<p class="where">Documento &gt; Accessibilità &gt; Incorpora font</p>
<p>Incorpora i font standard non ancora incorporati (Helvetica, Times, Courier, Symbol,
ZapfDingbats, e Arial, Times New Roman e Courier New, che vengono mostrati con essi) usando le
copie di KanzonasPDF, come fa Salva come PDF/A, così il testo ha lo stesso aspetto e le stesse
misure.</p>
<p class="tip">Gli altri font non si possono incorporare in un secondo momento: crea di nuovo il
PDF con i font incorporati.</p>
<h3 id="accessibility-10">Identifica come PDF/UA...</h3>
<p class="where">Documento &gt; Accessibilità &gt; Identifica come PDF/UA...</p>
<p>Dichiara nei metadati XMP del file che è conforme a PDF/UA-1; fallo quando Verifica
accessibilità non trova più nulla (altrimenti ti avvisa).</p>
<h3 id="accessibility-editing">Modificare un documento con tag</h3>
<p>Ogni modifica mantiene i tag allineati alle pagine, nello stesso passo di Ctrl+Z:</p>
<ul>
<li>il testo aggiunto, incollato o riscritto con Modifica testo riceve un tag (un paragrafo,
nell'ordine di lettura corrispondente al punto in cui compare sulla pagina; un titolo, una voce di
elenco o una cella di tabella riscritti restano ciò che erano);</li>
<li>un'immagine spostata con Modifica oggetti o in modalità CAD, anche su un'altra pagina,
conserva la sua figura e il suo testo alternativo, e un'immagine incollata è una nuova figura
(Verifica accessibilità ne chiede la descrizione);</li>
<li>le linee e le forme aggiunte sono artefatti;</li>
<li>le annotazioni, i collegamenti e i campi aggiunti ricevono un tag (il popup di una nota
insieme alla sua nota, descritto dal testo della nota, come richiede la verifica PDF/UA di
veraPDF), ed escono dai tag quando li elimini;</li>
<li>le pagine duplicate, inserite, sostituite (Sostituisci pagine: il nuovo disegno riceve nuovi
tag) o eliminate portano con sé i loro tag;</li>
<li>Intestazione e piè di pagina e i numeri Bates sono artefatti di impaginazione.</li>
</ul>
<p>Applica oscuramenti (e il testo nascosto di Sanifica documento) rimuove anche il testo
alternativo, l'ActualText e l'espansione del contenuto con tag toccato da un segno, e i tag del
contenuto rimosso del tutto, così nei tag non resta nulla che riveli ciò che è stato oscurato.</p>
<p>Quando un file modificato da un altro programma ha tag non allineati alle pagine (contenuto
senza tag, tag di contenuto che non esiste più, un albero padre che punta nel posto sbagliato),
Verifica accessibilità lo segnala e la sua correzione <b>Ripara tag</b> sistema tutto.</p>


<h2 id="batch">Elaborazione batch</h2>
<p class="intro">Applica gli stessi passaggi a molti PDF insieme. Non serve avere un documento
aperto, e la finestra resta aperta mentre continui a lavorare.</p>
<h3 id="batch-0">File</h3>
<p class="where">File &gt; Elaborazione batch...; Strumenti &gt; Elaborazione batch...</p>
<ol>
<li>Apri <b>Strumenti &gt; Elaborazione batch...</b>.</li>
<li>Aggiungi i PDF: <b>Aggiungi file...</b>, <b>Aggiungi cartella...</b>, oppure trascina file e
cartelle sull'elenco.</li>
<li>Aggiungi i passaggi, oppure scegli una sequenza (vedi <a href="#batch-1">Passaggi</a> e
<a href="#batch-2">Sequenze</a>).</li>
<li>Scegli dove vanno i risultati (vedi <a href="#batch-3">Risultato</a>), poi fai clic su
<b>Esegui</b>.</li>
</ol>
<p>Alcuni lavori che fa:</p>
<ul>
<li>un ufficio rende ricercabili 200 fatture scansionate e le archivia come PDF/A;</li>
<li>uno studio legale applica la numerazione Bates a un insieme di documenti da produrre in
causa;</li>
<li>RISERVATO finisce su ogni file di una cartella;</li>
<li>le annotazioni di 40 tavole vengono appiattite;</li>
<li>una cartella viene ridotta abbastanza da poterla inviare per email.</li>
</ul>
<p><b>L'elenco dei file:</b></p>
<ul>
<li><b>Aggiungi cartella...</b> aggiunge i PDF della cartella; seleziona <b>Includi
sottocartelle</b> per includere anche quelli delle sottocartelle.</li>
<li>L'elenco mostra il numero di pagine di ogni file, oppure "protetto" per un file che richiede
una password per aprirsi.</li>
<li>I file vengono elaborati nell'ordine dell'elenco. <b>Sposta su</b>, <b>Sposta giù</b> e
<b>Ordina per nome</b> (per cartella, poi per nome) lo stabiliscono, e i numeri Bates e Combina
lo seguono.</li>
<li><b>Rimuovi</b> toglie dall'elenco i file selezionati; <b>Cancella</b> lo svuota.</li>
<li>Un file aperto in una scheda viene letto com'era all'ultimo salvataggio.</li>
</ul>
<h3 id="batch-passwords">File protetti da password</h3>
<p>In <b>File protetti da password:</b>, scegli cosa succede a un file che richiede una password
per aprirsi:</p>
<ul>
<li><b>Chiedi la password</b>: viene chiesta una volta. Poi la password viene provata per prima
sui file protetti successivi, così per un gruppo di file con la stessa password viene chiesta
una sola volta. <b>Salta questo file</b> o <b>Salta tutti i file protetti</b> li escludono.</li>
<li><b>Saltali</b>: i file protetti vengono esclusi.</li>
</ul>
<p>Un file che si apre ma non consente modifiche richiede la sua password delle autorizzazioni,
chiesta allo stesso modo.</p>
<p class="tip">Un file con firma digitale viene saltato quando un passaggio lo modificherebbe: la
firma non sarebbe più valida.</p>
<h3 id="batch-1">Passaggi</h3>
<ol>
<li>Fai clic su <b>Aggiungi passaggio</b> e scegline uno.</li>
<li>Fai clic su un passaggio per vederne le opzioni, e impostale.</li>
<li>Metti in ordine i passaggi con <b>Sposta su</b> e <b>Sposta giù</b>; <b>Rimuovi</b> ne
toglie uno.</li>
</ol>
<p>I passaggi vengono eseguiti nell'ordine dell'elenco. Ognuno fa esattamente ciò che fa il
comando con lo stesso nome su un documento aperto:</p>
<ul>
<li><b>Riconosci testo (OCR)</b>: salta le pagine che hanno già testo, a meno che tu non
deselezioni l'opzione. Precisione come nella finestra dell'OCR. Le pagine vengono lette dallo
stesso OCR di Riconosci testo, negli stessi piccoli blocchi e con la stessa memoria.</li>
<li><b>Salva come PDF/A</b>: dopo i passaggi che modificano il documento; possono seguirlo solo
Esporta e Combina. Un file protetto da password richiede prima Rimuovi password.</li>
<li><b>Filigrana</b>: testo o immagine.</li>
<li><b>Intestazione e piè di pagina</b>: con i codici {page} {pages} {date} {file} {bates}.</li>
<li><b>Numeri di pagina</b>.</li>
<li><b>Numerazione Bates</b>: prefisso, primo numero, cifre, posizione. I numeri proseguono da un
file al successivo nell'ordine dell'elenco: il primo file parte dal primo numero, e ogni file
successivo da dove si è fermato il precedente. Un file non riuscito o saltato non usa numeri. Il
rapporto riporta il primo e l'ultimo numero di ogni file.</li>
<li><b>Appiattisci commenti</b>: i segni di oscuramento non ancora applicati restano segni, a
meno che tu non scelga Applicali prima.</li>
<li><b>Appiattisci campi modulo</b>: e, se selezionato, anche commenti e annotazioni.</li>
<li><b>Applica oscuramenti</b> e <b>Cerca e oscura</b>: vedi
<a href="#batch-redact">Oscurare molti file</a>.</li>
<li><b>Sanifica documento</b>: le stesse scelte di <b>Proteggi &gt; Sanifica documento</b>.</li>
<li><b>Riduci dimensioni file</b>: come Comprimi. Un file che non diventerebbe più piccolo resta
com'è.</li>
<li><b>Ruota pagine</b>: tutte, dispari, pari, orizzontali o verticali, o un elenco.</li>
<li><b>Elimina pagine vuote</b>: pagine senza testo e quasi senza inchiostro, come i retri bianchi
di una scansione fronte-retro. Una pagina con annotazioni, campi modulo, un numero di pagina o
poche parole scritte viene conservata, e un file non resta mai senza pagine. Il rapporto elenca
le pagine eliminate: controllale.</li>
<li><b>Aggiungi password</b> e <b>Rimuovi password</b>: come Proprietà di sicurezza. Per
rimuovere una password delle autorizzazioni, digitala.</li>
<li><b>Imposta proprietà documento</b>: titolo, autore, oggetto, parole chiave; {name} è il
nome del file. Vedi <a href="#batch-properties">Proprietà del documento in molti file</a>.</li>
<li><b>Esporta</b>: Word, Excel, PowerPoint, immagini PNG o JPEG, o testo, creati dal documento
così come l'hanno lasciato i passaggi precedenti, e salvati accanto al PDF. Deve venire dopo
Cerca e oscura e Applica oscuramenti, altrimenti la copia conterrebbe ancora le parole.</li>
<li><b>Combina tutto in un PDF</b>: l'ultimo passaggio. I file elaborati nell'ordine
dell'elenco, con un segnalibro per ciascuno; seleziona Salva anche i singoli file per conservarli
comunque. Un file saltato o non riuscito non viene incluso e non usa numeri Bates. Con Cerca e
oscura che segna soltanto, il file si chiama Combinato-segnato.</li>
</ul>
<p>Il PDF di ogni file viene scritto quando i passaggi modificano i documenti. Con soli passaggi
Esporta, vengono scritti solo i file esportati.</p>
<h3 id="batch-redact">Oscurare molti file</h3>
<p><b>Applica oscuramenti</b> applica i segni già presenti in ogni file, esattamente come fa
Applica oscuramenti. Le parole segnate da Cerca e oscura vengono rimosse anche dagli altri punti
del file, e nel file non resta nulla di ciò che stava sotto un segno: né nell'ActualText di un
elemento con tag, né nella miniatura della pagina, né nella copia privata della pagina salvata da
un programma.</p>
<p><b>Cerca e oscura</b> riceve un elenco di parole o frasi, una per riga:</p>
<ul>
<li>Ogni occorrenza viene segnata, anche nei livelli nascosti e dove una pagina è ritagliata, e
i segni vengono applicati.</li>
<li>Le parole vengono rimosse da campi, note, collegamenti, segnalibri, proprietà e dagli altri
punti del file, come nomi dei livelli, indirizzi web, dati dei moduli e testo alternativo, come
fanno Cerca e oscura e Applica oscuramenti. Una parola trovata solo in quei punti viene rimossa
da lì.</li>
<li><b>Applica gli oscuramenti</b> è selezionato all'inizio: gli originali restano com'erano e
le copie oscurate vanno nella cartella di destinazione. Il rapporto indica per ogni file cosa è
stato rimosso e da dove: le pagine, e quanti degli altri punti.</li>
<li>Deselezionalo per segnare soltanto le parole da rivedere. Non viene ancora rimosso nulla, e
il rapporto lo dice ("non è stato ancora rimosso nulla: apri il file e usa Applica
oscuramenti"). Ogni file che resta con dei segni riceve -segnato in fondo al nome, come
rapporto-segnato.pdf, a meno che tu non abbia scelto un tuo modello per il nome dei file.</li>
</ul>
<p>Con <b>Rimuovi le informazioni nascoste</b> selezionato (in tutti e due i passaggi, e
selezionato all'inizio), i metadati, gli allegati, il testo nascosto, gli script e le annotazioni
conservate del tutto fuori dalle loro pagine (vedi <a href="#start-12">Annotazioni fuori dalla
pagina</a>) di ogni file vengono rimossi, anche se non è stato trovato nulla da oscurare. Se è
deselezionato, gli allegati restano e non vengono analizzati, e il rapporto lo segnala.</p>
<h3 id="batch-properties">Proprietà del documento in molti file</h3>
<p>Il passo <b>Imposta proprietà documento</b> ha tre opzioni:</p>
<ul>
<li><b>Se il file ne ha già uno</b>: mantenerlo e compilare solo ciò che manca (un valore inutile
come Untitled conta come mancante), o sostituirlo.</li>
<li><b>Suggerisci...</b>: se spuntato, le caselle vuote ricevono i suggerimenti di
<a href="#document-props">Compila</a> in Proprietà del documento.</li>
<li><b>Mostra le modifiche prima di salvare</b>: prima compare l'elenco di tutte le modifiche.
Vengono salvate quelle spuntate, e un nuovo valore si cambia con un doppio clic.</li>
</ul>
<p><b>Le sequenze</b> salvate prima della versione 1.24 continuano a sostituire ciò che c'è,
senza suggerimenti né elenco.</p>
<h3 id="batch-2">Sequenze</h3>
<p>Una sequenza conserva un elenco di passaggi con le loro opzioni sotto un nome.</p>
<ul>
<li>Scegline una in <b>Sequenza</b>.</li>
<li><b>Salva sequenza...</b> conserva i passaggi attuali; <b>Elimina sequenza</b> rimuove una
delle tue.</li>
<li>Sequenze già pronte: <b>Rendi ricercabile (OCR)</b>, <b>Archivia (OCR + PDF/A)</b>,
<b>Riservato (filigrana + appiattimento)</b>, <b>Numerazione Bates per produzione
documentale</b> e <b>Riduci per email</b>.</li>
</ul>
<p>Gli ultimi passaggi e le ultime scelte di destinazione vengono ricordati per la volta
successiva.</p>
<p class="tip">Le password digitate nei passaggi non vengono mai salvate in una sequenza.</p>
<h3 id="batch-3">Risultato</h3>
<p>Dove vanno i risultati:</p>
<ul>
<li><b>Una cartella "Elaborati" accanto a ogni file</b> (l'impostazione predefinita).</li>
<li><b>Questa cartella</b>: una cartella per tutti. <b>Mantieni la struttura delle cartelle</b>
mette lì i file delle sottocartelle di una cartella nelle stesse sottocartelle.</li>
</ul>
<p><b>Nome file</b>: {name} (il nome del file stesso), {n} (il suo numero nell'elenco: 001,
002...), {date} (la data di oggi) e {bates} (il suo primo numero Bates), per esempio {name}_ocr.
Un nome indica sempre un file nella cartella di destinazione: barre, due punti, .. e lettere di
unità diventano parte del nome, i nomi di dispositivo di Windows (CON, NUL, LPT1...) ricevono un
_ davanti, e un nome troppo lungo viene accorciato.</p>
<p><b>Se il file esiste già:</b> Chiedi (Sostituisci, Sostituisci tutto, Salta, Salta tutti),
Aggiungi un numero (nome (2).pdf), Sostituiscilo o Salta il file.</p>
<p>Cosa non viene mai sovrascritto:</p>
<ul>
<li>I risultati non sostituiscono mai i file da cui sono stati creati, a meno che tu non
selezioni <b>Consenti di sostituire i file originali</b> (deselezionato ogni volta che apri la
finestra).</li>
<li>Due file con lo stesso nome non si sovrascrivono mai a vicenda.</li>
<li>Non viene mai scritto nulla fuori dalla cartella di destinazione: un file già presente che è
un collegamento viene sostituito, non scritto attraverso il collegamento, e una cartella presente
che è un collegamento a un altro percorso viene saltata.</li>
<li>Viene saltato un risultato il cui file è aperto in una scheda (chiudi la scheda per
sostituirlo).</li>
</ul>
<p class="tip">Una cartella "Elaborati" viene esclusa quando aggiungi di nuovo una cartella, e lo
stesso vale per i file della cartella di destinazione quando si trova dentro la cartella
aggiunta (i risultati di un'elaborazione precedente).</p>
<h3 id="batch-4">Esegui</h3>
<p>Fai clic su <b>Esegui</b>. La finestra mostra l'avanzamento del file in elaborazione e di
tutti i file.</p>
<ul>
<li><b>Annulla</b> completa il file in elaborazione, poi si ferma. Fai di nuovo clic
(<b>Interrompi subito</b>) per fermarti subito, escludendo quel file.</li>
<li>I risultati di un file compaiono tutti insieme o per niente: non resta mai nulla di scritto a
metà.</li>
<li>È aperto un solo documento alla volta e la sua memoria viene liberata prima del successivo,
così un'elaborazione lunga non usa sempre più memoria.</li>
</ul>
<h3 id="batch-report">Il rapporto</h3>
<p>Alla fine, il <b>rapporto</b> elenca ogni file come Fatto, Ignorato, Non riuscito o Annullato
(non elaborato perché l'elaborazione è stata fermata), con il motivo (una password errata, un
file che non è un PDF, un passaggio che non è stato possibile eseguire) e ciò che ha scritto.</p>
<ul>
<li><b>Salva rapporto...</b> lo salva come file CSV (si apre in Excel) o come testo.</li>
<li><b>Apri la cartella di destinazione</b> apre la cartella in cui sono stati scritti i
risultati.</li>
<li><b>Rapporto...</b>, nella finestra dell'elaborazione batch, lo mostra di nuovo.</li>
</ul>
<p class="tip">Dopo l'oscuramento, una parola ancora presente nel file viene segnalata come
avviso: controlla quel file.</p>


<h2 id="preferences">Preferenze</h2>
<p class="intro">Le opzioni che KanzonasPDF ricorda, riunite in una sola finestra, con le sezioni
elencate a sinistra.</p>
<h3 id="preferences-0">File &gt; Preferenze...</h3>
<p class="shortcut">Ctrl+K</p>
<p class="where">File &gt; Preferenze...; su un Mac, il menu KanzonasPDF</p>
<p><b>File &gt; Preferenze...</b> apre la finestra. Un'opzione che ha anche un comando di menu fa
esattamente la stessa cosa di quel comando, quindi puoi cambiarla in tutti e due i punti.</p>
<ul>
<li><b>OK</b> applica le modifiche e chiude la finestra.</li>
<li><b>Applica</b> le applica subito e lascia la finestra aperta, così puoi vederne l'effetto e
continuare a regolare.</li>
<li><b>Annulla</b> la chiude senza le modifiche fatte dopo l'ultimo Applica.</li>
</ul>
<h3 id="preferences-1">Generale</h3>
<ul>
<li><b>Tema</b>: Come Windows (Come il sistema su Linux e macOS), Chiaro o Scuro.</li>
<li><b>Lingua</b>: Automatica (la lingua di Windows, o del sistema su Linux e macOS), English,
Español, Italiano, 简体中文 (cinese semplificato), Deutsch o Français: menu, messaggi e questo
manuale. Automatica sceglie il cinese su un sistema in cinese con caratteri semplificati. La modifica vale
dal prossimo avvio di KanzonasPDF.</li>
<li><b>Barra multifunzione (al posto delle barre degli strumenti)</b>, <b>Mostra i nomi dei
gruppi sulla barra multifunzione</b>, <b>Mostra barra dei menu</b> (non su un Mac, dove la barra
dei menu è sempre in cima allo schermo), <b>Mostra etichette di testo sulle barre degli
strumenti</b> e <b>Verifica aggiornamenti automaticamente</b>.</li>
<li>Su Linux, <b>Aggiungi KanzonasPDF al menu delle applicazioni e usalo per aprire i PDF</b>
(vedi <a href="#linux">KanzonasPDF su Linux</a>).</li>
</ul>
<p>Indica anche dove vengono salvate le tue impostazioni: nel tuo profilo utente di Windows; su
Linux e macOS, il file delle impostazioni e la cartella di firme, timbri e altri file; oppure la
cartella data in modalità portatile.</p>
<p class="tip">Un'impostazione salvata che non si può usare (per esempio, modificata a mano) viene
sostituita dal suo valore predefinito. Se una impedisse comunque l'avvio di KanzonasPDF, il
programma si avvia con le impostazioni predefinite, lo segnala ed elenca quelle precedenti in
settings-before-reset.txt nella cartella data.</p>
<h3 id="preferences-2">Utente</h3>
<ul>
<li><b>Nome autore delle annotazioni</b>: registrato nelle nuove annotazioni e mostrato nei
timbri (lo stesso di Modifica &gt; Nome dell'autore delle annotazioni...).</li>
<li><b>Firma come</b>: la persona di cui le righe sotto mostrano firma e sigla. <b>Aggiungi...</b>
un'altra persona, <b>Rinomina...</b> quella scelta, o <b>Rimuovi...</b> quella persona con la
firma e la sigla salvate, dopo il suo PIN se ne ha uno. La prima persona si può rinominare ma non
rimuovere; finché non ha un nome, mostra il Nome autore.</li>
<li><b>La tua firma</b> e <b>La tua sigla</b>: se ciascuna è già salvata, con <b>Configura la
mia firma...</b> e <b>Configura la mia sigla...</b>.</li>
<li><b>Larghezza firma</b> e <b>Larghezza sigla</b>: la larghezza con cui vengono inserite quando
fai clic (in pollici). Trascina un riquadro quando ne inserisci una per darle esattamente quella
larghezza.</li>
<li><b>Formato data</b>: come lo strumento Data scrive la data di oggi.</li>
<li><b>PIN firma</b>: <b>Cambia PIN...</b> imposta, cambia o rimuove il PIN che protegge la tua
firma e la tua sigla. Lascia vuoto il nuovo PIN per rimuoverlo.</li>
</ul>
<p>La firma e la sigla vengono conservate solo su questo computer (nella cartella data in
modalità portatile).</p>
<h3 id="preferences-3">Stili annotazioni</h3>
<p>Scegli uno strumento a sinistra per impostarne i colori predefiniti, lo spessore della linea,
la dimensione del font, il riempimento, l'opacità e così via: le stesse impostazioni che mostra il
pannello Proprietà quando quello strumento è attivo. <b>Ripristina predefiniti</b> riporta uno
strumento alle impostazioni originali di KanzonasPDF.</p>
<h3 id="preferences-4">Avvio e apertura</h3>
<ul>
<li><b>Riapri i documenti che erano aperti alla chiusura di KanzonasPDF</b> (disattivato per
impostazione predefinita). Funziona anche quando un programma di installazione chiude
KanzonasPDF per aggiornarlo, o quando Windows lo chiude per spegnersi o disconnettersi.</li>
<li><b>Chiedi prima di chiudere KanzonasPDF con più documenti aperti</b> (attivato per
impostazione predefinita). Se uno di essi ha modifiche non salvate, KanzonasPDF chiede
sempre.</li>
<li><b>Zoom all'apertura</b>: Adatta alla larghezza (l'impostazione predefinita), Adatta alla pagina
(la pagina intera nella finestra), Dimensioni reali (100%), o Lo zoom che aveva alla
chiusura.</li>
<li><b>Riapri all'ultima pagina visualizzata</b> (attivato per impostazione predefinita).</li>
</ul>
<h3 id="preferences-5">Salvataggio</h3>
<ul>
<li><b>Backup delle modifiche non salvate ogni</b>: 5 minuti per impostazione predefinita, fino a
60; Disattivato lo disattiva.</li>
<li><b>Cartella di backup</b>: <b>Cambia...</b> sceglie un'altra cartella (se KanzonasPDF non può
scriverci, lo segnala); <b>Usa predefinita</b> torna a quella standard (nella cartella data in
modalità portatile); <b>Apri cartella di backup</b> la mostra.</li>
</ul>
<p>Una copia di ogni documento con modifiche non salvate viene conservata nella cartella di
backup ed eliminata quando lo salvi o lo chiudi. Se KanzonasPDF o il computer si arrestano in modo
imprevisto, all'avvio successivo ti viene proposto di aprire le copie.</p>
<p>Quando un programma di installazione o l'arresto di Windows (su Linux, la disconnessione o lo
spegnimento) chiude KanzonasPDF, non è possibile chiedere nulla. Quindi le ultime modifiche non
salvate di ogni documento vengono prima scritte nella sua copia, e all'avvio successivo vengono
proposte allo stesso modo.</p>
<p>Ogni copia si apre in una scheda con il nome del file originale seguito da "(recuperato)",
contrassegnata come non salvata. Salva chiede dove conservarla, proponendo il file originale (o
Senza titolo per un PDF che non è mai stato salvato). Le copie proposte restano nella cartella di
backup per 30 giorni.</p>
<p>I backup dei documenti aperti passano in una nuova cartella; le copie recuperate in precedenza
restano in quella vecchia. Dei documenti protetti da password non viene fatto il backup, perché la
copia non avrebbe la password.</p>
<p class="tip">Scegli una cartella di backup su questo computer. Funziona anche una cartella di
rete o sincronizzata con il cloud, ma allora le modifiche non salvate vengono copiate lì.</p>
<h3 id="preferences-6">Misurazione</h3>
<ul>
<li><b>Unità predefinite per una nuova scala</b>: le unità proposte per una pagina che non ha
ancora una scala (Piedi e pollici per impostazione predefinita).</li>
<li><b>Arrotonda piedi e pollici a</b>: da 1/2" a 1/64" (1/16" per impostazione
predefinita).</li>
<li><b>Cifre decimali</b> per le altre unità: Automatico (2, millimetri interi), l'impostazione
predefinita, o da 0 a 4.</li>
</ul>
<p>Le etichette di misura esistenti si aggiornano la prossima volta che le sposti o le
modifichi.</p>
<h3 id="preferences-7">Mouse</h3>
<p>Scegli la modalità del mouse: <b>Standard</b>, <b>Mano</b> o <b>CAD</b>. Lo strumento della
modalità è quello con cui si avvia KanzonasPDF e a cui si torna con Esc. Ogni modalità ha le sue
opzioni (attivate o disattivate all'inizio):</p>
<ul>
<li>Standard: Scorri di una pagina per ogni scatto della rotellina (attivato), Movimento libero
della pagina (disattivato).</li>
<li>Mano: Movimento libero della pagina (attivato), Scorri di una pagina per ogni scatto della
rotellina (attivato).</li>
<li>CAD: La rotellina esegue lo zoom sul cursore (Ctrl+rotellina scorre), Cursore a croce, Area
di lavoro libera attorno alle pagine, Selezione a finestra (blu) e intersecante (verde), Clic,
sposta, clic, senza mai tenere premuto il pulsante (riquadri di selezione, grip, spostare la
selezione, disegnare; disattivato: si trascinano), Tieni premuto il pulsante e trascina per
disegnare un lazo, Mostra la scheda CAD, Le lettere digitate sul disegno vanno alla riga di
comando. Sono tutte attivate tranne il lazo: la modalità CAD non tiene premuto alcun pulsante a
meno che tu non lo chieda.</li>
<li><b>Il clic centrale su un collegamento apre</b>: Chiedi ogni volta, Una nuova scheda o La
vista divisa (vedi <a href="#navigate-2">Il punto di un collegamento a parte</a>).</li>
</ul>
<p>Con Clic, sposta, clic disattivato, la modalità CAD trascina come le altre modalità: premere,
trascinare e rilasciare disegna un riquadro di selezione (o un lazo), sposta la selezione, un grip
o una forma.</p>
<p>La nota sotto Scorri di una pagina per ogni scatto della rotellina indica quando si applica:
solo mentre l'intera pagina sta nella finestra, come dopo Adatta alla pagina.</p>
<p class="tip">Chi usava il mouse in stile CAD prima della versione 1.5 ha disattivato Le lettere
digitate sul disegno vanno alla riga di comando, così le scorciatoie degli strumenti a una lettera
che usava continuano a funzionare.</p>
<h3 id="preferences-8">Pagine e visualizzazione</h3>
<ul>
<li><b>Blocca l'ordine delle pagine</b> (pannello Pagine).</li>
<li><b>Mostra caselle dei commenti</b>, <b>Evidenzia campi modulo</b>, <b>Modalità notturna
(linee bianche su nero)</b>, <b>Migliora linee sottili</b>, <b>Mostra spessori di linea</b> e
<b>Mostra barra della scala</b>.</li>
<li><b>Formato pagina del nuovo PDF</b>: il formato e l'orientamento (Verticale o Orizzontale)
usati da File &gt; Nuovo PDF, oppure Chiedi ogni volta. Una dimensione personalizzata si digita
in File &gt; Nuovo PDF stesso; l'ultima digitata viene offerta anche qui.</li>
</ul>
<p><b>Griglia e aggancio</b>, tutto in un unico punto (le stesse impostazioni di Visualizza &gt;
Impostazioni griglia...; vedi <a href="#snap">Griglia e aggancio</a>):</p>
<ul>
<li><b>Spaziatura griglia (sulla carta)</b> e le sue unità, e <b>Linea più scura ogni</b>:
l'intervallo della linea più scura.</li>
<li><b>Mostra griglia</b>, <b>Aggancia alla griglia</b>, <b>Aggancia agli oggetti</b> e
<b>Aggancia alla pagina</b>.</li>
</ul>
<p class="tip">Tieni premuto Alt mentre disegni o trascini per posizionare un punto senza
aggancio.</p>
<h3 id="preferences-9">Lettura</h3>
<ul>
<li><b>Voce per la lettura ad alta voce</b>: la voce con cui legge Leggi ad alta voce, tra le
voci installate sul computer (l'elenco viene riempito quando lo apri).</li>
<li><b>Velocità di lettura</b>: più lento a sinistra, più veloce a destra; il centro è la
velocità normale della voce. <b>Prova</b> ti fa ascoltare la voce e la velocità.</li>
<li><b>Velocità dello scorrimento automatico</b>: in pixel al secondo. Mentre lo Scorrimento
automatico è in corso, i tasti freccia su e giù la cambiano.</li>
</ul>
<p>La dimensione del testo della Modalità lettura si regola con i suoi pulsanti A+ e A&minus; o
con Ctrl+rotellina.</p>
<h3 id="preferences-10">OCR</h3>
<p><b>Precisione predefinita</b>: la precisione con cui si apre la finestra di dialogo Riconosci
testo. Automatica (veloce, ripete con più nitidezza se serve), l'impostazione predefinita; Veloce
(150 dpi: scansioni pulite, testo di dimensioni normali); Normale (300 dpi); oppure Alta (400 dpi,
verifica ogni orientamento: caratteri piccoli, scansioni scadenti).</p>


<h2 id="install">Installare, aggiornare e disinstallare</h2>
<p class="intro">Installa KanzonasPDF su Windows o usalo senza installarlo, tienilo aggiornato e
rimuovilo. Per gli altri sistemi, vedi <a href="#linux">KanzonasPDF su Linux</a> e
<a href="#macos">KanzonasPDF su macOS</a>.</p>
<h3 id="install-setup">Installare su Windows</h3>
<p class="where"><b>KanzonasPDF-v&lt;versione&gt;-setup.exe</b></p>
<ol>
<li>Esegui il programma di installazione. Ha un'icona blu; il programma vero e proprio è
rosso.</li>
<li>Nella prima pagina, lascia l'installazione per il tuo account Windows, oppure scegli "tutti
gli utenti" se sei un amministratore e lo preferisci.</li>
<li>Scegli se aggiungere un collegamento sul desktop (disattivato all'inizio) e se proporre
KanzonasPDF come app per aprire i PDF.</li>
</ol>
<p>Non servono diritti di amministratore: viene installato per il tuo account Windows, a meno che
tu non scelga tutti gli utenti. Aggiunge un collegamento nel menu Start.</p>
<h3 id="install-1">Impostarlo come app PDF predefinita</h3>
<ol>
<li>Fai clic destro su un PDF qualsiasi &gt; Apri con &gt; Scegli un'altra app.</li>
<li>Scegli KanzonasPDF e spunta "Usa sempre questa app".</li>
</ol>
<p>Windows non consente ai programmi di installazione di farlo in automatico.</p>
<p>Se apri un altro PDF mentre KanzonasPDF è in esecuzione, si apre in una nuova scheda della
stessa finestra.</p>
<h3 id="install-2">Miniature in Esplora file</h3>
<p>Quando KanzonasPDF è la tua app predefinita per i PDF, le cartelle di Esplora file mostrano la
prima pagina di ogni PDF al posto dell'icona di KanzonasPDF (nella visualizzazione Icone medie o
più grandi).</p>
<ul>
<li>Sono disegnate con lo stesso motore PDF di KanzonasPDF, e Windows le esegue fuori da Esplora
file stesso.</li>
<li>Un PDF con password mostra l'icona.</li>
<li>Le versioni portatili non le aggiungono (non cambiano nulla in Windows).</li>
</ul>
<p>Le anteprime (il riquadro di anteprima di Esplora file, Alt+P, e l'anteprima degli allegati
di Outlook) vengono dal visualizzatore PDF di Windows. Outlook usa solo visualizzatori installati
per tutto il computer, quindi KanzonasPDF non ne aggiunge uno suo (con uno, Outlook diceva
"nessun visualizzatore installato" per i PDF).</p>
<p class="tip">Se una cartella mostra ancora le icone, Windows sta mostrando le immagini che
aveva conservato: vengono ridisegnate quando i file cambiano, o subito dopo aver eliminato le
"Anteprime" con Pulizia disco.</p>
<h3 id="install-4">Aggiornare</h3>
<p class="where">Aggiorna ora, nell'avviso di aggiornamento o in Guida &gt; Verifica
aggiornamenti...</p>
<ol>
<li>Fai clic su <b>Aggiorna ora</b>.</li>
<li>Salva i documenti aperti quando ti viene chiesto.</li>
</ol>
<p>KanzonasPDF scarica il nuovo programma di installazione solo da GitHub, e lo esegue solo se lo
sha256 del file corrisponde all'impronta pubblicata con quella versione. Si chiude, installa la
nuova versione sopra quella attuale (per te, o per tutti gli utenti con la richiesta di
amministratore di Windows se era stato installato così) e si riavvia.</p>
<p>In alternativa esegui tu il nuovo programma di installazione sopra quello vecchio; non serve
disinstallare prima. In entrambi i casi viene installato nello stesso posto e mantiene
impostazioni, firme, timbri e cassetta degli attrezzi.</p>
<p><b>COM Surrogate:</b> dopo che Esplora file ha mostrato la miniatura di un PDF, Windows tiene
caricata la parte delle miniature in un COM Surrogate. Il programma di installazione lo chiude
(Windows lo riavvia quando serve). Se lo esegui tu, il programma di installazione lo elenca in
"Preparazione all'installazione", con <b>Chiudi automaticamente le applicazioni</b> scelto.</p>
<p class="tip">Se un aggiornamento non si completa, KanzonasPDF lo dice al successivo avvio, con
il registro del programma di installazione, e propone di eseguirlo con le sue finestre, che
mostrano cosa lo impedisce.</p>
<h3 id="install-uninstall">Disinstallare</h3>
<p class="where">Impostazioni di Windows &gt; App</p>
<p>Disinstalla KanzonasPDF da lì, oppure con il programma di disinstallazione nella cartella di
installazione.</p>
<h3 id="install-5">Versione portatile</h3>
<p class="where"><b>KanzonasPDF-portable.zip</b></p>
<ol>
<li>Estrai la cartella KanzonasPDF dove vuoi: una chiavetta USB, un'unità di rete, i tuoi
Documenti.</li>
<li>Esegui KanzonasPDF.exe.</li>
</ol>
<p>Nessuna installazione. Grazie al file portable.txt al suo interno, impostazioni, firme,
immagini dei timbri e certificato vengono conservati in una cartella <b>data</b> accanto al
programma anziché nel registro e nelle cartelle utente del computer, quindi viaggiano con la
cartella. Tieni insieme l'intera cartella. Il titolo della finestra e Guida &gt; Informazioni
riportano <b>(portatile)</b> quando questa copia è in esecuzione in modalità portatile.</p>
<p>Il download ha lo stesso nome per ogni versione (KanzonasPDF-portable.zip, con dentro una
cartella KanzonasPDF), quindi il percorso del programma non deve mai cambiare.</p>
<p><b>Per aggiornare</b>, usa <b>Aggiorna ora</b> nell'avviso di aggiornamento o in Guida &gt;
Verifica aggiornamenti...: KanzonasPDF scarica il nuovo zip portatile solo da GitHub e lo
installa solo se lo sha256 del file corrisponde all'impronta pubblicata con quella versione.
Chiede di salvare i documenti aperti, si chiude, sostituisce i propri file di programma nella
stessa cartella e si riavvia.</p>
<p>Oppure aggiorna a mano: chiudi KanzonasPDF ed estrai il nuovo download nella stessa cartella,
sovrascrivendo i file.</p>
<p>In entrambi i casi la cartella data viene mantenuta e, se hai impostato KanzonasPDF.exe come
app PDF predefinita (Impostazioni di Windows &gt; App &gt; App predefinite), resta quella
predefinita. L'apertura di un file allegato usa comunque la cartella temporanea di Windows.</p>
<p>Il download <b>KanzonasPDF-windows.zip</b> è lo stesso programma senza il file portable.txt:
funziona da qualsiasi cartella ma salva le impostazioni sul computer come la versione
installata.</p>
<p class="tip">Se Estrai tutto di Windows propone il nome di una nuova cartella, cambialo con
quello della cartella che usi già.</p>
<h3 id="install-6">Versione PortableApps.com</h3>
<p class="where">KanzonasPDF Portable, per la piattaforma PortableApps.com</p>
<p>Impostazioni e file vengono conservati nella cartella <b>Data</b> del pacchetto. È la
piattaforma PortableApps.com ad aggiornarlo, quindi KanzonasPDF non verifica gli aggiornamenti né
propone Aggiorna ora, a meno che tu non riattivi Guida &gt; Verifica aggiornamenti
automaticamente.</p>
<p>Entrambe le versioni portatili seguono la chiavetta USB su una nuova lettera di unità: se Apri
recenti elenca E:\\Docs\\plan.pdf e ora la chiavetta è F:, apre F:\\Docs\\plan.pdf.</p>
<h3 id="install-7">Guida &gt; Verifica aggiornamenti</h3>
<p class="where">Guida &gt; Verifica aggiornamenti...; Guida &gt; Verifica aggiornamenti
automaticamente</p>
<p><b>Guida &gt; Verifica aggiornamenti...</b> chiede a GitHub se è stata pubblicata una versione
più recente di KanzonasPDF, e una finestra ti mostra la risposta. Se c'è una versione più recente,
elenca <b>le novità rispetto alla tua versione</b>: le note brevi di ogni versione più recente
della tua, dalla più nuova (in italiano o in spagnolo quando KanzonasPDF è in quella lingua e le
note ci sono; altrimenti in inglese).</p>
<ul>
<li><b>Scarica</b> apre la pagina della versione nel browser.</li>
<li><b>Aggiorna ora</b> aggiorna questa copia sul posto (vedi
<a href="#install-4">Aggiornare</a>; non nella versione PortableApps.com, che viene aggiornata
dalla sua piattaforma).</li>
</ul>
<p><b>Guida &gt; Verifica aggiornamenti automaticamente</b>, spuntato (impostazione
predefinita), verifica in silenzio:</p>
<ul>
<li>la prima volta che apri KanzonasPDF ogni giorno, pochi secondi dopo l'avvio (riaprirlo lo
stesso giorno non verifica);</li>
<li>alle 8 del mattino, ora del tuo computer, se KanzonasPDF è aperto in quel momento (se il
computer è in sospensione alle 8: quando si riattiva).</li>
</ul>
<p>Non verifica mai in altri momenti. Quando c'è una versione più recente, un avviso in fondo
alla finestra propone <b>Novità</b> (le stesse note), <b>Aggiorna ora</b>, <b>Scarica</b>,
<b>Salta questa versione</b> e <b>Più tardi</b>. Quando non c'è nulla di più recente, la barra di
stato lo segnala per qualche secondo ("Verifica aggiornamenti: Hai già la versione più
recente").</p>
<p>Quando la verifica non riesce a raggiungere GitHub (nessuna connessione, GitHub non ha
risposto o è stato raggiunto il limite di GitHub per la tua rete), un avviso in fondo alla
finestra lo segnala, con <b>Riprova</b> e <b>Chiudi</b>. Puoi continuare a lavorare; non riprova
da sola.</p>
<p>Non viene scaricato né installato nulla finché non fai clic su un pulsante. Togli la spunta
alla verifica automatica e KanzonasPDF non contatta mai GitHub da solo; Guida &gt; Verifica
aggiornamenti lo contatta comunque quando la scegli.</p>
<h3 id="install-8">Guida &gt; Segnala un problema o suggerisci un'idea...</h3>
<p><b>Guida &gt; Segnala un problema o suggerisci un'idea...</b> apre la pagina di KanzonasPDF su
GitHub nel browser, con moduli per segnalare un bug o proporre un'idea (per inviarli serve un
account GitHub gratuito). Descrivi cosa hai fatto e cosa è successo.</p>
<p class="tip">Per favore non allegare PDF riservati. I problemi di sicurezza (oscuramento,
password, firme) hanno lì un loro modulo privato.</p>


<h2 id="linux">KanzonasPDF su Linux</h2>
<p class="intro">Su Linux, KanzonasPDF è disponibile in due forme, con lo stesso programma: un <b>pacchetto .deb</b> per Debian, Ubuntu e Linux Mint, che lo aggiunge al menu delle applicazioni, e un'<b>AppImage</b>, un unico file che funziona sulla maggior parte delle distribuzioni senza essere installato. Questo capitolo descrive ciò che è diverso da Windows.</p>
<h3 id="linux-0">Installare</h3>
<p><b>Il pacchetto .deb</b> è per Debian 12, Ubuntu 22.04, Linux Mint 21 o successivi, e i sistemi basati su di essi:</p>
<ol>
<li>Scarica <b>kanzonaspdf_&lt;versione&gt;_amd64.deb</b> dalla pagina Releases.</li>
<li>In un terminale, nella cartella in cui l'hai scaricato, esegui <code>sudo apt install ./kanzonaspdf_*_amd64.deb</code>. apt installa anche le librerie di sistema che gli servono.</li>
<li>Avvia KanzonasPDF dal menu delle applicazioni, oppure con <code>kanzonaspdf</code>.</li>
</ol>
<p><b>L'AppImage</b> funziona su qualsiasi distribuzione recente quanto Ubuntu 22.04 (glibc 2.35 o successiva), senza installazione né diritti di amministratore:</p>
<ol>
<li>Scarica <b>KanzonasPDF-x86_64.AppImage</b> dalla pagina Releases.</li>
<li>Rendilo eseguibile: clic destro &gt; Proprietà &gt; Permessi &gt; Consenti l'esecuzione del
file come programma, oppure <code>chmod +x KanzonasPDF-x86_64.AppImage</code>.</li>
<li>Fai doppio clic su di esso.</li>
</ol>
<p><b>Un errore di FUSE:</b> se l'AppImage non si avvia e dice che non può montarsi, installa FUSE 3 (<code>sudo apt install fuse3</code> su Debian e Ubuntu, <code>sudo dnf install fuse3</code> su Fedora), oppure avviala con <code>--appimage-extract-and-run</code>. Non le serve libfuse2.</p>
<h3 id="linux-1">Menu delle applicazioni e app PDF predefinita</h3>
<p class="where">File &gt; Preferenze... &gt; Generale</p>
<p><b>Il pacchetto .deb:</b> KanzonasPDF è già nel menu delle applicazioni, e l'opzione si chiama <b>Apri i PDF con KanzonasPDF</b>. Spuntala per rendere KanzonasPDF l'app che apre i file PDF per te; togli la spunta per restituirli all'app scelta dal tuo desktop.</p>
<p><b>Passando dall'AppImage al .deb:</b> togli prima la spunta all'opzione dell'AppImage, altrimenti il menu delle applicazioni mostra KanzonasPDF due volte.</p>
<p><b>L'AppImage:</b> spunta <b>Aggiungi KanzonasPDF al menu delle applicazioni e usalo per aprire i PDF</b>.
Aggiunge una voce di menu e un'icona solo per il tuo utente (in ~/.local/share) e rende
KanzonasPDF l'app che apre i file PDF.</p>
<ul>
<li>Togli la spunta per rimuoverle; l'app che apriva i PDF in precedenza torna a essere quella
predefinita.</li>
<li>Se avevi creato tu una voce di menu chiamata kanzonaspdf.desktop, viene messa da parte
finché c'è quella di KanzonasPDF e torna quando togli la spunta all'opzione.</li>
<li>Se sposti l'AppImage, avviala una volta dalla nuova posizione e la voce di menu la
segue.</li>
</ul>
<p class="tip">Alcuni desktop mostrano la nuova voce solo dopo aver chiuso e riaperto la
sessione.</p>
<p><b>La voce nascosta:</b> finché non è spuntata, l'AppImage tiene una voce nascosta con quel nome, con l'icona:
nessun menu la mostra e non apre nessun file. Su Wayland la barra delle applicazioni, il dock e
il selettore delle finestre prendono l'icona di una finestra solo da una voce così, e senza
mostrano un'icona vuota. Spuntando l'opzione, la voce viene sostituita.</p>
<h3 id="linux-2">Aggiornare</h3>
<p class="where">Aggiorna ora, nell'avviso di aggiornamento o in Guida &gt; Verifica
aggiornamenti...</p>
<p><b>Il pacchetto .deb:</b> Aggiorna ora scarica il nuovo .deb solo da GitHub e controlla che il suo sha256 corrisponda all'impronta pubblicata con la versione. Poi chiede di salvare i documenti aperti, si chiude, lo installa (il computer ti chiede la password) e avvia la nuova versione.</p>
<ul>
<li>Se l'installazione non termina (la password non è stata data, oppure un altro programma stava installando software), KanzonasPDF lo dice al prossimo avvio, con il comando per installarlo da te.</li>
<li>Se lasci un documento aperto, non viene installato nulla.</li>
<li>Se il computer non ha pkexec o apt-get, non c'è Aggiorna ora: l'avviso ti informa soltanto, e Scarica apre la pagina della versione.</li>
</ul>
<p><b>L'AppImage:</b> Aggiorna ora scarica la nuova AppImage solo da GitHub, controlla che il suo sha256
corrisponda all'impronta pubblicata con la versione e la mette al posto del vecchio file: stesso
nome e stessa posizione, così la voce di menu e l'app predefinita continuano a funzionare. Poi
chiede di salvare i documenti aperti, si chiude e avvia la nuova versione.</p>
<ul>
<li>Se tieni aperto un documento, la nuova versione parte alla successiva apertura di
KanzonasPDF.</li>
<li>Se l'AppImage si trova in una cartella che non puoi modificare, si apre invece la pagina
della versione: scarica il nuovo file e sostituisci tu quello vecchio.</li>
<li>Se avvii l'AppImage con --appimage-extract-and-run, la nuova versione viene avviata allo
stesso modo.</li>
</ul>
<p class="tip">Se lo esegui dal codice sorgente, KanzonasPDF si limita a segnalarti le nuove
versioni.</p>
<h3 id="linux-3">I tuoi file</h3>
<ul>
<li>Impostazioni: ~/.config/KanzonasPDF/KanzonasPDF.conf</li>
<li>Firme, immagini dei timbri, certificato e backup:
~/.local/share/KanzonasPDF/KanzonasPDF</li>
</ul>
<p>File &gt; Preferenze... &gt; Generale mostra entrambi i percorsi.</p>
<p>Se chiudi la sessione o spegni il computer (o premi Ctrl+C, o chiudi il terminale da cui è
stato avviato KanzonasPDF) con modifiche non salvate, vengono conservate copie di backup, che ti
vengono proposte all'avvio successivo, come su Windows.</p>
<h3 id="linux-4">Font</h3>
<p>Modifica testo usa i font installati per fontconfig (/usr/share/fonts, ~/.local/share/fonts,
~/.fonts...).</p>
<ul>
<li>I font TrueType e OpenType vengono incorporati, anche le raccolte TrueType (.ttc, come la
maggior parte dei font cinesi, giapponesi e coreani: il primo font del file).</li>
<li>Un font Type 1 no, e al suo posto si usa Helvetica.</li>
<li>Sans Serif, Serif e Monospace usano il font che il sistema mostra per ciascuno.</li>
</ul>
<h3 id="linux-5">Differenze rispetto a Windows</h3>
<ul>
<li>La prima scelta di Visualizza &gt; Tema è <b>Come il sistema</b> (l'impostazione chiara o
scura del desktop).</li>
<li>La firma digitale usa il tuo certificato personale o un file .pfx/.p12 (non c'è l'archivio
certificati di Windows).</li>
<li>Per stampare serve una stampante configurata nel sistema (CUPS).</li>
<li>Le finestre Apri e Salva sono quelle del desktop o quelle di Qt.</li>
</ul>
<h3 id="linux-6">Rimuovere</h3>
<p><b>Il pacchetto .deb:</b> esegui <code>sudo apt remove kanzonaspdf</code>.</p>
<p><b>L'AppImage</b> si rimuove in due passi:</p>
<ol>
<li>Togli la spunta all'opzione di File &gt; Preferenze... &gt; Generale (vedi
<a href="#linux-1">Menu delle applicazioni e app PDF predefinita</a>).</li>
<li>Elimina l'AppImage.</li>
</ol>
<p>Per rimuovere anche impostazioni e file, elimina ~/.config/KanzonasPDF e
~/.local/share/KanzonasPDF.</p>
<p><b>La voce nascosta</b> che l'AppImage tiene (~/.local/share/applications/kanzonaspdf.desktop,
con la sua icona in ~/.local/share/icons/hicolor/256x256/apps) non fa nulla una volta eliminato
l'AppImage: eliminala pure, se vuoi.</p>


<h2 id="macos">KanzonasPDF su macOS</h2>
<p class="intro">KanzonasPDF per i Mac con Apple silicon, come immagine disco. Questo capitolo
descrive ciò che è diverso da Windows.</p>
<h3 id="macos-0">Installare</h3>
<ol>
<li>Dalla pagina Releases, scarica <b>KanzonasPDF-macos-arm64.dmg</b>.</li>
<li>Apri l'immagine disco e trascina KanzonasPDF sulla cartella Applicazioni accanto.</li>
<li>Espelli l'immagine disco.</li>
</ol>
<p>È per i Mac con Apple silicon (M1 o successivi: menu Apple &gt; Informazioni su questo Mac
indica Chip Apple M...) e macOS 14.4 (Sonoma) o successivo. Non esiste ancora una versione per i
Mac con processore Intel; potrebbe arrivare più avanti se viene richiesta.</p>
<p class="tip">Avvia KanzonasPDF da Applicazioni, non dall'immagine disco.</p>
<h3 id="macos-1">La prima apertura (Apri comunque)</h3>
<ol>
<li>Apri KanzonasPDF. macOS lo blocca e avvisa che Apple non ha potuto verificare che sia privo
di malware: fai clic su <b>Fine</b> (non su Sposta nel Cestino).</li>
<li>Apri Impostazioni di Sistema &gt; <b>Privacy e sicurezza</b> e scorri fino a Sicurezza, dove
è indicato che KanzonasPDF è stato bloccato.</li>
<li>Fai clic su <b>Apri comunque</b> e conferma con la password o con Touch ID.</li>
<li>Fai clic ancora una volta su <b>Apri comunque</b>.</li>
</ol>
<p>macOS lo blocca perché KanzonasPDF non è ancora firmato e autenticato da Apple. Da quel
momento si apre come qualsiasi altra app. macOS lo chiede di nuovo dopo l'installazione di una
nuova versione.</p>
<p class="tip">Fallo solo con un'immagine disco presa dalla pagina Releases di questo progetto.
Puoi verificarla prima nel Terminale con <code>shasum -a 256 KanzonasPDF-macos-arm64.dmg</code>:
il risultato deve corrispondere alla riga del file in SHA256SUMS.txt della versione.</p>
<h3 id="macos-2">Aprire i PDF</h3>
<p>Fai doppio clic su un PDF, usa Apri con nel Finder, trascina i PDF su KanzonasPDF nel Dock
oppure usa <b>File &gt; Apri...</b>. Un PDF aperto mentre KanzonasPDF è in esecuzione si apre in
una nuova scheda della stessa finestra.</p>
<h3 id="macos-default">Aprire tutti i PDF con KanzonasPDF</h3>
<ol>
<li>Seleziona un PDF nel Finder e scegli File &gt; Ottieni informazioni.</li>
<li>Scegli KanzonasPDF in Apri con.</li>
<li>Fai clic su <b>Modifica tutto...</b>.</li>
</ol>
<h3 id="macos-3">Tasti</h3>
<p>Dove questo manuale dice Ctrl, premi Comando (&#8984;), e dove dice Alt, premi Opzione
(&#8997;):</p>
<ul>
<li>Ctrl+S è Comando-S, e Ctrl+rotellina è Comando con la rotellina del mouse.</li>
<li>Ctrl+clic è Comando-clic, e Alt+clic è Opzione-clic.</li>
</ul>
<p>I menu, le descrizioni comando e la tabella <a href="#shortcuts">Scorciatoie da tastiera</a>
di questo manuale mostrano i tasti del Mac. Informazioni, Preferenze ed <b>Esci</b> si trovano
nel menu KanzonasPDF, a sinistra di File.</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasti</th><th>Comando</th></tr>
<tr><td>Comando-K</td><td>Preferenze</td></tr>
<tr><td>Comando-Q</td><td>Esci: chiude tutte le finestre chiedendo delle modifiche non
salvate</td></tr>
<tr><td>Comando-Opzione-F</td><td>Sostituisci testo (Comando-H nasconde l'app su un
Mac)</td></tr>
</table>
<p>Per i tasti funzione (F1 questo manuale, F2 modalità CAD, F11 schermo intero, F12 modalità notturna...) tieni
premuto fn sulla maggior parte delle tastiere Mac. Se macOS usa un tasto per sé, cambialo in
<b>Visualizza &gt; Scorciatoie da tastiera...</b> o in Impostazioni di Sistema &gt; Tastiera.</p>
<p>Il tasto Elimina (&#9003;) elimina ciò che è selezionato.</p>
<h3 id="macos-4">Aggiornare</h3>
<p class="where">Guida &gt; Verifica aggiornamenti...</p>
<ol>
<li>Quando KanzonasPDF ti avvisa che c'è una nuova versione, fai clic su <b>Scarica</b>: apre la
pagina della versione.</li>
<li>Scarica la nuova immagine disco.</li>
<li>Trascina KanzonasPDF su Applicazioni e scegli Sostituisci.</li>
</ol>
<p>Su un Mac, KanzonasPDF non si sostituisce da solo. Le impostazioni vengono mantenute. Se macOS
blocca la nuova versione, consentila di nuovo con Apri comunque (vedi
<a href="#macos-1">La prima apertura</a>).</p>
<p class="tip">Ogni tanto una versione non ha il download per Mac (GitHub non aveva un Mac libero
per crearla). KanzonasPDF su un Mac ti avvisa solo delle versioni che lo hanno, quindi aspetta la
successiva.</p>
<h3 id="macos-5">I tuoi file</h3>
<ul>
<li>Impostazioni: ~/Library/Preferences/com.kanzonaspdf.KanzonasPDF.plist</li>
<li>Firme, immagini dei timbri, certificato e backup: ~/Library/Application
Support/KanzonasPDF/KanzonasPDF</li>
</ul>
<p>Preferenze &gt; Generale mostra entrambi i percorsi.</p>
<h3 id="macos-6">Font</h3>
<p>Modifica testo usa i font in /System/Library/Fonts, /Library/Fonts e nella tua
~/Library/Fonts.</p>
<ul>
<li>I font TrueType e OpenType e le raccolte TrueType (.ttc: il primo font del file) vengono
incorporati.</li>
<li>Gli altri tipi (.dfont, Type 1) no, e al loro posto si usa Helvetica.</li>
</ul>
<h3 id="macos-7">Differenze rispetto a Windows</h3>
<ul>
<li>La prima scelta di Visualizza &gt; Tema è <b>Come il sistema</b> (l'aspetto Chiaro o Scuro
del Mac).</li>
<li>La firma digitale usa il tuo certificato personale o un file .pfx/.p12 (non c'è l'archivio
certificati di Windows e il portachiavi di macOS non viene usato).</li>
<li>La barra dei menu è sempre in alto sullo schermo, quindi Visualizza &gt; Mostra barra dei menu
non è disponibile.</li>
<li>Non esiste una versione portatile.</li>
</ul>
<h3 id="macos-8">Rimuovere</h3>
<p>Trascina KanzonasPDF da Applicazioni al Cestino. Per rimuovere anche impostazioni e file,
elimina le due posizioni indicate in <a href="#macos-5">I tuoi file</a>.</p>


<h2 id="shortcuts">Scorciatoie da tastiera</h2>
<p class="intro">I tasti dei comandi e degli strumenti principali, e cosa fa il mouse con un tasto
premuto. Su un Mac, la tabella mostra i tasti del Mac.</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasti</th><th>Comando</th></tr>
<tr><td>V / H</td><td>Seleziona / Mano</td></tr>
<tr><td>Barra spaziatrice (tenuta premuta) e trascina</td><td>Sposta la pagina, con qualsiasi strumento</td></tr>
<tr><td>Ctrl+E</td><td>Modifica testo (clic: seleziona il paragrafo; doppio clic: modificalo; Alt+doppio clic: una riga; clic su un punto vuoto: testo nuovo)</td></tr>
<tr><td>Ctrl+B / Ctrl+I / Ctrl+U (durante la modifica del testo)</td><td>Grassetto / Corsivo / Sottolineato per le parole selezionate</td></tr>
<tr><td>Ctrl+] / Ctrl+[ (durante la modifica del testo)</td><td>Testo più grande / più piccolo (le parole selezionate, un punto alla volta)</td></tr>
<tr><td>Ctrl+B (fuori dalla modifica del testo)</td><td>Aggiungi segnalibro alla vista corrente</td></tr>
<tr><td>Ctrl+P</td><td>Stampa (con anteprima)</td></tr>
<tr><td>Ctrl+N</td><td>Nuovo PDF (pagina vuota)</td></tr>
<tr><td>Ctrl+O / Ctrl+S / Ctrl+Shift+S</td><td>Apri / Salva / Salva con nome</td></tr>
<tr><td>Ctrl+W (o Ctrl+F4)</td><td>Chiudi scheda (chiede prima se ci sono modifiche non salvate)</td></tr>
<tr><td>Ctrl+K</td><td>Preferenze</td></tr>
<tr><td>Ctrl+;</td><td>Data (la data di oggi dove fai clic)</td></tr>
<tr><td>Shift+O</td><td>Modifica oggetti (le immagini e le forme della pagina stessa)</td></tr>
<tr><td>Ctrl+Shift+H / U / X</td><td>Evidenzia / Sottolinea / Barrato</td></tr>
<tr><td>C / N / T / K</td><td>Commento / Nota / Casella di testo / Richiamo</td></tr>
<tr><td>B</td><td>Punto numerato</td></tr>
<tr><td>R / E / O / D / Y</td><td>Rettangolo / Ellisse / Cerchio / Nuvola / Poligono</td></tr>
<tr><td>L / A / Shift+L / P</td><td>Linea / Freccia / Polilinea / Penna</td></tr>
<tr><td>M / X</td><td>Timbro / Gomma</td></tr>
<tr><td>G / I</td><td>Firma / Sigla</td></tr>
<tr><td>Shift+M / Shift+A / Shift+C</td><td>Lunghezza / Area / Conteggio</td></tr>
<tr><td>Shift+D</td><td>Quota</td></tr>
<tr><td>Shift+R</td><td>Oscura</td></tr>
<tr><td>Shift+E</td><td>Cancella contenuto</td></tr>
<tr><td>Shift+P</td><td>Cattura area</td></tr>
<tr><td>Ctrl+rotellina</td><td>Zoom attorno al puntatore (scorrimento in su e in giù nella modalità mouse CAD)</td></tr>
<tr><td>Shift+rotellina</td><td>Scorrimento a sinistra e a destra</td></tr>
<tr><td>Alt+rotellina</td><td>Ingrandire o rimpicciolire una firma, una sigla o un timbro prima di posizionarli</td></tr>
<tr><td>Shift (mentre disegni)</td><td>Linee a 45&deg;, quadrati e cerchi</td></tr>
<tr><td>Shift+clic (strumento di disegno)</td><td>Inizia una nuova annotazione sopra una esistente</td></tr>
<tr><td>Ctrl+clic, Ctrl+trascinamento</td><td>Seleziona più annotazioni</td></tr>
<tr><td>Ctrl+clic su un collegamento (qualsiasi strumento, qualsiasi modalità del mouse)</td><td>Apre il collegamento, anche su un'annotazione trasformata in collegamento (un semplice clic con lo strumento Mano)</td></tr>
<tr><td>Ctrl+clic centrale su un collegamento</td><td>Il suo punto in una nuova scheda (di sola lettura) o nella vista divisa (un semplice clic centrale con lo strumento Mano)</td></tr>
<tr><td>Esc</td><td>Annulla la selezione / rilascia lo strumento (torna allo strumento della modalità del mouse: Mano, Seleziona, o Modifica oggetti in modalità CAD) / annulla un comando CAD o un riquadro di selezione iniziato</td></tr>
<tr><td>Canc</td><td>Elimina ciò che è selezionato: le annotazioni e, in modalità CAD, anche gli oggetti del disegno</td></tr>
<tr><td>Ctrl+Z / Ctrl+Shift+Z</td><td>Annulla / Ripeti</td></tr>
<tr><td>Ctrl+C / Ctrl+X / Ctrl+V</td><td>Copia / Taglia / Incolla (testo, annotazioni, immagini, pagine; con Modifica oggetti, le immagini, le forme e il testo della pagina stessa, su qualsiasi pagina o documento)</td></tr>
<tr><td>Ctrl+A</td><td>Seleziona tutto il testo della pagina (tutte le pagine nell'elenco delle pagine)</td></tr>
<tr><td>Ctrl+D</td><td>Duplica le annotazioni selezionate (con Modifica oggetti, il testo, le immagini e le forme selezionati; le pagine, nell'elenco delle pagine)</td></tr>
<tr><td>Canc (nell'elenco delle pagine)</td><td>Elimina le pagine selezionate</td></tr>
<tr><td>Ctrl+L</td><td>Blocca selezionate (le annotazioni selezionate)</td></tr>
<tr><td>Ctrl+G / Ctrl+Shift+G</td><td>Raggruppa / Separa le annotazioni selezionate, oppure le linee, forme e immagini della pagina selezionate</td></tr>
<tr><td>Ctrl+Shift+] / Ctrl+] / Ctrl+[ / Ctrl+Shift+[</td><td>Porta in primo piano / Porta avanti / Porta indietro / Porta in fondo</td></tr>
<tr><td>Left / Right, Page Up / Page Down</td><td>Pagina precedente / successiva</td></tr>
<tr><td>Home / End</td><td>Prima / ultima pagina</td></tr>
<tr><td>Ctrl+Alt+G</td><td>Vai a pagina (la casella della pagina)</td></tr>
<tr><td>Tab / Shift+Tab</td><td>Campo modulo successivo / precedente (Spazio o Invio lo compila)</td></tr>
<tr><td>Tasti freccia (con qualcosa selezionato)</td><td>Lo spostano di 1 pt; con Shift di 10 pt; con Ctrl di 0,1 pt</td></tr>
<tr><td>Ctrl+Shift+Più / Meno</td><td>Ruota pagina a destra / a sinistra</td></tr>
<tr><td>Ctrl+Shift+Up / Down</td><td>Sposta pagina su / giù</td></tr>
<tr><td>Ctrl+Più (o Ctrl+=) / Ctrl+Meno</td><td>Ingrandisci / Riduci</td></tr>
<tr><td>Ctrl+2 / Ctrl+0 / Ctrl+3 / Ctrl+1</td><td>Adatta alla larghezza / Adatta alla pagina / Adatta al contenuto / Dimensioni reali</td></tr>
<tr><td>Ctrl+F, Invio / F3, Shift+Invio / Shift+F3</td><td>Trova, risultato successivo, risultato precedente</td></tr>
<tr><td>Ctrl+H</td><td>Sostituisci testo</td></tr>
<tr><td>Ctrl+Shift+N</td><td>Sposta scheda in una nuova finestra</td></tr>
<tr><td>Ctrl+Tab / Ctrl+Shift+Tab</td><td>Scheda successiva / scheda precedente</td></tr>
<tr><td>Alt+Down / Alt+Up</td><td>Commento successivo / precedente</td></tr>
<tr><td>Alt+Left / Alt+Right</td><td>Indietro / Avanti (dov'eri prima di un salto)</td></tr>
<tr><td>F1</td><td>Questo manuale</td></tr>
<tr><td>Ctrl+Shift+P</td><td>Tavolozza dei comandi</td></tr>
<tr><td>Ctrl+F1</td><td>Comprimi barra multifunzione / espandila di nuovo</td></tr>
<tr><td>Ctrl+Shift+M</td><td>Mostra barra dei menu: attiva / disattiva (layout con barra multifunzione)</td></tr>
<tr><td>F2</td><td>Mouse: CAD, attiva / disattiva (disattivandolo si torna a Standard o Mano, quella che avevi)</td></tr>
<tr><td>Lettere, Invio (modalità CAD)</td><td>Digita un comando nella riga di comando (M Sposta, CO Copia, RO Ruota...); Invio lo esegue e, su una riga vuota, ripete l'ultimo. Le scorciatoie degli strumenti a una lettera non valgono in modalità CAD (quelle con Shift+lettera sì), a meno che Preferenze &gt; Mouse non disattivi la digitazione nella riga di comando.</td></tr>
<tr><td>F12</td><td>Attiva / disattiva la Modalità notturna (linee bianche su nero)</td></tr>
<tr><td>Ctrl+R</td><td>Attiva / disattiva i Righelli</td></tr>
<tr><td>F11 (o Ctrl+Shift+L) / F5</td><td>Schermo intero (Esc per uscire) / Presentazione</td></tr>
<tr><td>B / W / L (presentazione)</td><td>Schermo nero / schermo bianco / puntatore laser</td></tr>
<tr><td>Ctrl+rotellina / Ctrl+Più / Ctrl+Meno / Ctrl+0 (presentazione)</td><td>Zoom dove si trova il puntatore / ingrandisci / riduci / adatta la pagina</td></tr>
<tr><td>Alt+Sinistra / Alt+Destra (presentazione)</td><td>Torna alla pagina lasciata da un collegamento / di nuovo avanti</td></tr>
<tr><td>Ctrl+5 / Ctrl+6 / Ctrl+7 / Ctrl+8</td><td>Pagina singola / Continua / Due pagine / Due pagine continue</td></tr>
<tr><td>Ctrl+4</td><td>Modalità lettura (il testo della pagina reimpaginato)</td></tr>
<tr><td>Ctrl+Shift+V / Ctrl+Shift+B</td><td>Leggi questa pagina / Leggi tutto il documento ad alta voce</td></tr>
<tr><td>Ctrl+Shift+C / Ctrl+Shift+E</td><td>Sospendi o riprendi la lettura / Interrompi la lettura ad alta voce</td></tr>
<tr><td>Ctrl+Shift+A</td><td>Scorrimento automatico (Up / Down: più lento / più veloce)</td></tr>
<tr><td>Rotellina premuta + trascinamento</td><td>Panoramica (con qualsiasi strumento)</td></tr>
<tr><td>Alt (mentre disegni o trascini)</td><td>Nessun aggancio</td></tr>
<tr><td>Maiusc o Ctrl (clic su un punto di un comando CAD)</td><td>Esattamente in orizzontale o in verticale rispetto al punto precedente</td></tr>
<tr><td>F4 / F6 / F7 / F8 / F9 / F10</td><td>Miniature delle pagine / Pannello Proprietà / Elenco annotazioni / Cassetta degli attrezzi / Segnalibri / Vista divisa</td></tr>
</table>
<p>Su Windows e Linux, Ripeti è anche Ctrl+Y, e Alt+F4 è <b>File &gt; Esci</b>.</p>
<h3 id="shortcuts-change">Cambiare le scorciatoie</h3>
<p class="where">Visualizza &gt; Scorciatoie da tastiera...; scheda Visualizza &gt; Guida &gt;
Scorciatoie</p>
<ol>
<li>Apri <b>Visualizza &gt; Scorciatoie da tastiera...</b>. Scrivi in <b>Filtra</b> per trovare
un comando.</li>
<li>Fai clic sulla scorciatoia del comando e premi la nuova combinazione di tasti. Backspace la
cancella.</li>
<li>Fai clic su <b>OK</b>. Le modifiche valgono in tutte le finestre.</li>
</ol>
<ul>
<li>Un tasto può essere usato da un solo comando: se due comandi condividono lo stesso tasto, non
viene modificato nulla finché non risolvi il conflitto.</li>
<li>Un tasto che hai assegnato tu a un comando resta tuo: una nuova scorciatoia predefinita che
una versione successiva assegna a un altro comando non te lo toglie. Quel comando resta senza
scorciatoia; Ripristina tutte le impostazioni predefinite gliela restituisce.</li>
<li><b>Ripristina tutte le impostazioni predefinite</b> rimette subito le scorciatoie
originali.</li>
</ul>
<p class="tip">Ctrl+Shift+Più e Ctrl+Shift+Meno ruotano sempre la pagina, qualunque scorciatoia
sia impostata qui.</p>
"""
