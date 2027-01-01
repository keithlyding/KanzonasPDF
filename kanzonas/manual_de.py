"""The user manual in German: Help > User manual (F1) when the interface is in German
(manual.manual_html() picks it). 1.23 (the owner, 18 Dec 2026: "I want the manual too in both
German and French"), translated with AI and corrected as readers report what reads wrong.

A translation of manual.MANUAL with the same HTML: the same <h2 id="..."> chapters and
<h3 id="..."> topics (ids in English), tables, lists and links. Names from the interface are
written exactly as kanzonas/locale/de.po translates them (without the access key), so the
build's check that every menu command is in the manual also works in German, and keys as the
German menus show them (Strg, Umschalt, Entf). Keep it in step with the English.
"""

MANUAL = """
<h1>KanzonasPDF-Benutzerhandbuch</h1>
<p>Ein kostenloser PDF-Reader und -Editor. Wählen Sie unten ein Kapitel oder eines im Inhaltsverzeichnis links (die Themen jedes Kapitels stehen darunter). Oder suchen Sie: Geben Sie den Suchbegriff in das Feld oben ein; die Fundstellen werden links aufgelistet, Enter (oder F3) springt zur nächsten und Umschalt+Enter (Umschalt+F3) zur vorherigen. Wörter in Anführungszeichen werden nur als ganze Wörter gefunden: "linie" findet Linie, aber nicht Mittellinie oder Linien. Die Pfeile oben oder Alt+Links und Alt+Rechts gehen zurück und vorwärts durch die Stellen, die Sie geöffnet haben. Ist ein Werkzeug ausgewählt, öffnet F1 sein Thema. A&minus; und A+ (Strg+Minus, Strg+Plus) ändern die Textgröße. Das letzte Kapitel, <b>Alle Befehle</b>, listet jeden Befehl mit seiner Tastenkombination und seiner Funktion auf.</p>

<h2 id="start">Erste Schritte</h2>
<p class="intro">PDFs öffnen, neu beginnen und speichern, und sich im Fenster zurechtfinden: das
Menüband oben, die Bereiche an den Seiten und die Leiste unten.</p>
<h3 id="start-0">Ein PDF öffnen</h3>
<p class="shortcut">Strg+O</p>
<p class="where">Datei &gt; Öffnen...; Datei &gt; Zuletzt verwendet</p>
<ol>
<li>Wählen Sie <b>Datei &gt; Öffnen...</b>, oder ziehen Sie eine Datei auf das Fenster.</li>
<li>Wählen Sie das PDF aus.</li>
</ol>
<p>Jede Datei öffnet sich in einer eigenen Registerkarte, auf der Seite und mit dem Zoom, bei
denen Sie sie verlassen haben. Die vorderste Registerkarte hat oben eine blaue Linie; die Namen
der anderen sind etwas blasser.</p>
<p>Alle Registerkarten sind gleich breit: Ein langer Name wird in der Mitte gekürzt (sein Ende
bleibt erhalten), und wenn Sie auf eine Registerkarte zeigen, sehen Sie den ganzen Namen und den
Ordner.</p>
<p>Eine Registerkarte zeigt den Dateinamen ohne die Endung .pdf, damit mehr davon passt; die
Titelleiste zeigt den ganzen Namen.</p>
<p>Sind mehr Registerkarten geöffnet, als in dieser Breite Platz haben, werden alle gemeinsam
schmaler, bis sie ins Fenster passen. Erst wenn sie nicht schmaler werden können, erscheinen daneben
zwei kleine Pfeile, um durch die Registerkarten zu blättern.</p>
<p><b>Strg+Tab</b> wechselt zur nächsten Registerkarte und <b>Strg+Umschalt+Tab</b> zur
vorherigen, von der letzten wieder zur ersten, wie in Webbrowsern. Der Pfeil am rechten Ende der
Registerkarten listet alle geöffneten Dokumente auf: Wählen Sie eines aus, um es anzuzeigen, egal
wie viele geöffnet sind.</p>
<p>Ist KanzonasPDF bereits geöffnet, öffnet sich ein PDF, das Sie im Explorer, in einer E-Mail
oder in einem Browser öffnen, als neue Registerkarte darin, und das Fenster kommt in den
Vordergrund (wiederhergestellt, falls es minimiert war). Das Öffnen einer bereits geöffneten
Datei wechselt zu ihrer Registerkarte; wurde die Datei seit dem Öffnen auf dem Datenträger
geändert, zeigt die Registerkarte sie im aktuellen Zustand (mit vorheriger Rückfrage, falls die
Registerkarte ungespeicherte Änderungen hat).</p>
<h3 id="start-1">Ein neues PDF beginnen</h3>
<p class="shortcut">Strg+N</p>
<p class="where">Datei &gt; Neues PDF...; Registerkarte Seiten</p>
<ol>
<li>Wählen Sie <b>Datei &gt; Neues PDF...</b>.</li>
<li>Wählen Sie das Seitenformat (Letter, Legal, Tabloid, ANSI C bis E, ARCH A bis E, A4 bis A0)
und Hochformat oder Querformat, oder geben Sie eigene Werte für <b>Breite</b> und <b>Höhe</b> ein
(in Zoll, Millimetern oder Punkt: Das Format wird dann zu <b>Benutzerdefiniert</b>).</li>
</ol>
<p>Eine Registerkarte namens Unbenannt 1 öffnet sich mit einer leeren Seite. Fügen Sie Seiten mit
<b>Seiten &gt; Leere Seite nach aktueller einfügen</b> oder <b>Seiten &gt; Seiten aus Datei
einfügen...</b> (PDFs und Bilder) hinzu, und zeichnen, schreiben oder unterschreiben Sie darauf
wie auf jedem PDF. Es wird nirgends gespeichert, bis Sie es speichern: Speichern fragt wie
Speichern unter nach dem Speicherort, und wenn Sie es nach Änderungen schließen, werden Sie
gefragt, ob Sie speichern möchten.</p>
<p class="tip">Aktivieren Sie <b>Nicht mehr fragen</b>, um immer das gewählte Format zu verwenden.
Ändern Sie es, oder lassen Sie sich wieder fragen, unter Einstellungen &gt; Seiten und Anzeige
&gt; Seitengröße für neue PDFs.</p>
<p>Ist kein Dokument geöffnet, beginnt Leere Seite nach aktueller einfügen auf dieselbe Weise ein
neues PDF, und Seiten aus Datei einfügen erstellt aus den gewählten Dateien ein neues,
ungespeichertes PDF. Sind Bilder unter den Dateien, bietet Seiten aus Datei einfügen <b>Bilder
durchsuchbar machen (Text erkennen, OCR)</b> an, wie PDF aus Bildern erstellen (dieselbe Option,
die gespeichert wird): Auf den aus Bildern erstellten Seiten wird der Text erkannt, sobald sie
eingefügt sind.</p>
<h3 id="start-2">Speichern</h3>
<p class="shortcut">Strg+S</p>
<p class="where">Datei &gt; Speichern; Datei &gt; Speichern unter...</p>
<p><b>Speichern unter...</b> (Strg+Umschalt+S) speichert unter einem anderen Namen oder in einem anderen Ordner. Speichern ist ausgegraut, solange es nichts zu speichern gibt (keine Änderungen seit dem letzten Speichern). Für eine
Archivkopie siehe <b>Als PDF/A speichern</b> unter <a href="#document">Dokumentwerkzeuge</a>.</p>
<p>Eine Datei, die in einer Registerkarte geöffnet ist, wird nie überschrieben: Speichern unter,
Als PDF/A speichern, Seiten extrahieren, Dateien kombinieren, die von Komprimieren, Zeitstempel
und digitaler Signatur gespeicherten Kopien sowie eine gespeicherte Anlage melden, dass die Datei
geöffnet ist, und schreiben nichts. Schließen Sie zuerst ihre Registerkarte, oder speichern Sie
unter einem anderen Namen. (Speichern unter mit dem eigenen Namen des Dokuments speichert es.)</p>
<h3 id="start-undo">Rückgängig und Wiederholen</h3>
<p class="shortcut">Strg+Z</p>
<p class="where">Bearbeiten &gt; Rückgängig; Bearbeiten &gt; Wiederholen; die Pfeile links neben den Registerkarten des Menübands</p>
<p><b>Wiederholen</b> ist Strg+Y oder Strg+Umschalt+Z. Was ausgewählt war, bleibt beim Rückgängigmachen oder Wiederholen ausgewählt (sofern der Schritt es nicht entfernt hat). Bis
zu 100 Schritte werden aufbewahrt. Jeder Schritt speichert nur, was die Bearbeitung geändert hat,
daher sind Rückgängig und Wiederholen schnell, und alle 100 Schritte passen selbst bei sehr großen
PDFs hinein. Der Verlauf bleibt dennoch innerhalb eines Speicherbudgets (256 MB pro Dokument,
512 MB für alle geöffneten Dokumente zusammen; die ältesten Schritte werden zuerst verworfen).</p>
<p>Gehen Sie mit Rückgängig oder Wiederholen bis zu dem Stand zurück, an dem Sie das Dokument
zuletzt gespeichert (oder geöffnet) haben, und das * auf seiner Registerkarte verschwindet: Es
gibt nichts zu speichern. Ein weiterer Schritt in eine der beiden Richtungen bringt es zurück.</p>
<p class="tip">Wird Rückgängig grau, bevor Sie wieder am Ausgangspunkt sind, liegen die Schritte
davor jenseits der 100 aufbewahrten (oder des Speicherbudgets) und können nicht rückgängig gemacht
werden. Die Datei, wie sie geöffnet wurde, bleibt auf dem Datenträger, bis Sie darüber
speichern.</p>
<h3 id="start-5">KanzonasPDF beenden</h3>
<p class="shortcut">Alt+F4</p>
<p class="where">Datei &gt; Beenden</p>
<p>Ist ein Dokument geöffnet, werden Sie gefragt, ob Sie es speichern möchten, falls es
ungespeicherte Änderungen hat. Sind mehrere Dokumente geöffnet, erhalten Sie eine einzige Frage:
Sie listet die Dokumente mit ungespeicherten Änderungen auf und bietet <b>Alle
speichern</b>, <b>Nicht speichern</b> oder <b>Abbrechen</b> an (Abbrechen lässt alles geöffnet).
Hat keines ungespeicherte Änderungen, lautet die Frage „Alle schließen und beenden?“; schalten Sie
das unter Einstellungen &gt; Start und Öffnen
&gt; <b>Vor dem Beenden von KanzonasPDF mit mehreren geöffneten Dokumenten fragen</b> aus. Das
Schließen einer Registerkarte (<b>Datei &gt; Registerkarte schließen</b>, Strg+W) fragt nur nach
diesem Dokument.</p>
<h3 id="start-6">Menüband</h3>
<p>Die Befehle sind auf Registerkarten gruppiert: Start, Markierungen, Zeichnen, Messen, Anordnen,
Überprüfen, Schützen, Formulare, Seiten, Drucken, Ansicht, Lesen und CAD. Öffnen, Speichern,
Drucken, Rückgängig, Wiederholen, Zurück und Vorwärts befinden sich links neben den
Registerkarten, das Suchfeld (mit der Trefferzahl und Pfeilen nach oben und unten) rechts
davon.</p>
<p align="center"><img src="kz:ribbon/Home/Tools"><br><span class="cap">Die Gruppe Werkzeuge der
Registerkarte Start</span></p>
<p>Die Registerkarte <b>Markierungen</b> enthält nur Markierungen: Kommentare, Notizen, Textfelder,
Legendenfelder, Stempel, Legenden, Formen und Symbole angehängter Dateien. Markierungen bleiben in
jedem PDF-Viewer (Adobe Reader, Browser) bearbeitbar, bis Sie sie reduzieren. Alles andere, was
Sie hinzufügen (Bilder, mit Text bearbeiten eingegebener Text, Unterschriften, Initialen, Datumsangaben),
wird in die Seite selbst geschrieben, sodass es in einem Viewer wie reduziert aussieht und sich so
verhält; Text bearbeiten und Objekte bearbeiten (Registerkarte Start) können es hier trotzdem
ändern, wie Acrobat und PDF-XChange.</p>
<p>Das Menüband ist kompakt: zwei Reihen Schaltflächen, und jede Registerkarte passt auf einen
1366 Pixel breiten Bildschirm, auf Englisch, Spanisch und Italienisch. Seltener verwendete Befehle
teilen sich eine Schaltfläche mit einem Pfeil daneben: Klicken Sie auf die Schaltfläche für den
angezeigten Befehl oder auf den Pfeil für die anderen (die Schaltfläche zeigt dann den zuletzt
verwendeten).</p>
<ul>
<li>Registerkarte Start: Der Pfeil von Hervorheben enthält Flächenhervorhebung, Unterstreichen und
Durchstreichen, der von Kommentar enthält Notiz, der von Textfeld enthält Legendenfeld, der von
Unterschrift enthält Initialen. Verkleinern und Vergrößern sind Symbole unter
Originalgröße.</li>
<li>Registerkarte Markieren: Der Pfeil von Hervorheben enthält Flächenhervorhebung, der von
Kommentar enthält Notiz, der von Legendenfeld enthält Textfeld.</li>
<li>Registerkarte Seiten: Der Pfeil von Kopf-/Fußzeile enthält Wasserzeichen und Hintergrund, der
von Extrahieren enthält Ersetzen.</li>
</ul>
<p>Weitere stehen unter dem schmalen Pfeil am rechten Ende einer Gruppe: Rastereinstellungen neben
den Fang-Schaltern, Nach oben und Nach unten in der Gruppe Organisieren der Registerkarte Seiten,
Anlagen und Blattverweise in deren Gruppe Dokument, Einklappen und Gruppennamen in der Gruppe
Menüband der Registerkarte Ansicht, Ausrichten in der Gruppe Ändern der Registerkarte CAD. Ist das
Fenster für eine Registerkarte zu schmal, scrollen Sie sie mit dem Mausrad oder der dünnen Leiste
darunter seitwärts.</p>
<p><b>Das Menüband anpassen</b> (Menü Ansicht):</p>
<ul>
<li><b>Ansicht &gt; Gruppennamen im Menüband anzeigen</b> fügt unter jeder Schaltflächengruppe
einen Namen hinzu (etwas höher, wie in Microsoft Office).</li>
<li><b>Ansicht &gt; Menüleiste anzeigen</b> (Strg+Umschalt+M) blendet die Menüleiste mit Datei,
Bearbeiten, Ansicht... aus oder ein. Ist sie ausgeblendet, enthält die Schaltfläche &#9776; rechts
neben den Registerkarten des Menübands alle Menüs, und alle Tastenkombinationen funktionieren
weiterhin.</li>
<li><b>Ansicht &gt; Menüband reduzieren</b> (Strg+F1 oder Doppelklick auf eine Registerkarte)
zeigt nur die Namen der Registerkarten. Klicken Sie auf eine Registerkarte, um sie kurz zu öffnen:
Sie schließt sich wieder, wenn Sie einen Befehl verwenden, an eine andere Stelle im Fenster
klicken oder Esc drücken (dieser Klick bewirkt sonst nichts). Doppelklicken Sie auf eine
Registerkarte, um das Menüband geöffnet zu lassen.</li>
<li>Deaktivieren Sie <b>Ansicht &gt; Menüband (statt Symbolleisten)</b> für die klassischen
kompakten Symbolleisten (Zoom, Seitenzahl und Suchen wandern dann zurück in die obere
Symbolleiste).</li>
</ul>
<p>Die Menüs enthalten immer alle Befehle. Das Menü <b>Werkzeuge</b> listet alle Werkzeuge auf:
zuerst Auswählen, Hand, Text bearbeiten und Objekte bearbeiten, die anderen in Untermenüs nach
Art: Markierungen, Formen, Messen, Unterschreiben, Formularfelder, Seitenwerkzeuge und
Zeichnen.</p>
<h3 id="start-statusbar">Untere Leiste</h3>
<p>Unten rechts: Seitennavigation (erste, vorherige Seite, Seitenzahl, nächste, letzte Seite),
Ganze Seite, Seitenbreite, Originalgröße, ein Zoomregler und das Zoomfeld mit Verkleinern und
Vergrößern, wie in PDF-XChange Editor. Die Liste des Zoomfelds enthält nach den Prozentwerten
Seitenbreite, An Inhalt anpassen, Ganze Seite und Seite und Markierungen einpassen. Dann folgen
die Größe der Seite und die Position des Zeigers darauf („8.50 &times; 11.00
in&nbsp;&nbsp;(1.25, 3.40)“: gemessen von der linken oberen Ecke der Seite, wie sie angezeigt wird,
in den Einheiten der Lineale), <b>Wiederverwenden</b> und der Zeichnungsmaßstab der aktuellen
Seite (in einfachem Grau „nicht festgelegt“, wenn sie keinen hat; klicken Sie darauf, um ihn
festzulegen).</p>
<p>In einem schmalen Fenster (etwa an die halbe Bildschirmbreite angedockt) behält die Leiste die
Seitennavigation und das Zoomfeld und blendet den Rest aus, bis alles passt: zuerst die
Zeigerposition, dann den Zoomregler, die drei Zoomschaltflächen (Ganze Seite, Seitenbreite,
Originalgröße), Wiederverwenden und den Maßstab. Sie erscheinen wieder, sobald das Fenster breit genug ist.</p>
<p><b>Wiederverwenden</b> eingeschaltet (Standard): Nachdem Sie eine Markierung gezeichnet haben,
bleibt ihr Werkzeug für die nächste ausgewählt. Ausgeschaltet: Es wird wieder das Werkzeug des
Mausmodus gewählt (Auswählen, Hand oder Objekte bearbeiten), wie bei der Schaltfläche Reuse in
Bluebeam. In beiden Fällen bleibt das Gezeichnete ausgewählt, sodass Eigenschaften es
ändert.</p>
<p class="tip">Eine Meldung in der unteren Leiste, die zu lang für den Platz links der
Seitensteuerung ist, endet mit „...“: Zeigen Sie mit der Maus darauf, um sie ganz zu lesen.</p>
<h3 id="start-3">Bereiche</h3>
<p class="where">Menü Ansicht; die Bereichsleiste am linken Rand</p>
<p>Tasten: F4 Seiten, F9 Lesezeichen, F6 Eigenschaften, F8 Werkzeugkasten, F7 Markierungsliste, F10 Geteilte Ansicht.</p>
<p>Seiten, Lesezeichen, Ebenen, Objekte und Sets befinden sich anfangs links, Eigenschaften und der
Werkzeugkasten rechts, die Markierungsliste unten. <b>Ansicht &gt; Ebenenbereich</b>,
<b>Objektbereich</b> und <b>Sets-Bereich</b> öffnen und schließen die anderen drei (unter Ansicht
&gt; Tastenkombinationen... können Sie ihnen Tasten zuweisen). Jede Taste, jeder Menübefehl und
jedes Symbol der Bereichsleiste öffnet seinen Bereich oder schließt ihn, wenn er angezeigt
wird.</p>
<p><b>Mehrere Bereiche gleichzeitig:</b> Geöffnete Bereiche auf derselben Fensterseite werden
übereinander gestapelt. Ziehen Sie den Griff zwischen zwei Bereichen, um einem mehr Höhe zu geben,
und den Griff zwischen den Bereichen und der Dokumentansicht, um diese Fensterseite breiter zu
machen.</p>
<p><b>Einen Bereich verschieben:</b> Ziehen Sie ihn an seinem Titel auf die andere Fensterseite
oder an einen eigenen Platz (über oder unter den dortigen Bereichen) oder auf einen anderen
Bereich, um aus beiden zwei Registerkarten eines Bereichs zu machen. Oder klicken Sie mit der
rechten Maustaste auf seinen Titel &gt; <b>Auf die linke Seite verschieben</b> oder <b>Auf die
rechte Seite verschieben</b>; der Rest dieses Menüs listet die Bereiche und Symbolleisten auf, die
Sie ein- oder ausblenden können.</p>
<p>Die Bereiche, die beim Beenden von KanzonasPDF geöffnet waren (ihre Fensterseiten, ihre Größen
und welcher vorne liegt, wo Bereiche Registerkarten sind), sind beim nächsten Start wieder da. Ein
Fenster, in das eine Registerkarte herausgezogen wird, beginnt mit den Bereichen des Fensters, aus
dem sie kam. Die geteilte Ansicht ist beim Start immer geschlossen.</p>
<h3 id="start-7">Bereichsleiste</h3>
<p class="where">Die Symbole am linken Rand</p>
<p>Sie öffnen die Bereiche Seiten, Lesezeichen, Ebenen, Objekte, Sets, Eigenschaften,
Werkzeugkasten und Markierungsliste, beliebig viele gleichzeitig; ein hervorgehobenes Symbol steht
für einen angezeigten Bereich. Klicken Sie erneut auf ein hervorgehobenes Symbol, um seinen Bereich
zu schließen und mehr Platz für die Seite zu bekommen (ein Bereich, der als Registerkarte hinter
einem anderen liegt, kommt zuerst nach vorne). Auch das Symbol für Anlagen befindet sich dort.</p>
<p class="tip"><b>Ansicht &gt; Bereichsleiste anzeigen (linker Rand)</b> blendet die Leiste aus;
das Menü Ansicht und die Schließen-Schaltfläche jedes Bereichs öffnen und schließen die Bereiche
weiterhin.</p>
<h3 id="start-4">Ein Dokument in einem eigenen Fenster</h3>
<p class="shortcut">Strg+Umschalt+N</p>
<p class="where">Ansicht &gt; Registerkarte in neues Fenster verschieben; Rechtsklick auf eine Registerkarte &gt; In neues Fenster verschieben</p>
<p>Für einen zweiten Monitor: Ziehen Sie eine Registerkarte nach oben oder unten aus der
Registerkartenleiste und lassen Sie sie los, oder verwenden Sie einen der obigen Befehle. Das
Dokument wird nicht neu geöffnet: Ungespeicherte Änderungen und der Rückgängig-Verlauf kommen mit.
Legen Sie eine Registerkarte auf den Registerkarten eines anderen KanzonasPDF-Fensters ab (oder
Rechtsklick darauf &gt; <b>In Fenster verschieben</b>), um sie dorthin zu verschieben.</p>
<p>Jedes Fenster hat eigene Bereiche, Werkzeuge und ein eigenes Suchfeld, mit denselben
Einstellungen. Ansichtsoptionen (Raster, Fang, Kommentarfelder, Formularfelder hervorheben,
Markierungen anzeigen, Rechtschreibung prüfen, Design, Mausmodus) sind in jedem Fenster gleich:
Ändern Sie eine, und das Menü jedes Fensters folgt.</p>
<p>Das Schließen der letzten Registerkarte eines herausgezogenen Fensters schließt dieses Fenster.
Das Schließen des Hauptfensters (des ersten) schließt alle, und das erneute Öffnen der zuletzt
verwendeten Dateien beim Start bringt die Dokumente aus allen Fenstern zurück, im Hauptfenster.
Das Schließen eines herausgezogenen Fensters mit mehreren Dokumenten fragt nur nach den
Dokumenten dieses Fensters.</p>
<h3 id="start-8">Befehlspalette</h3>
<p class="shortcut">Strg+Umschalt+P</p>
<p class="where">Hilfe &gt; Befehlspalette...; Registerkarte Ansicht</p>
<ol>
<li>Öffnen Sie die Befehlspalette.</li>
<li>Geben Sie einige Buchstaben dessen ein, was Sie tun möchten.</li>
<li>Wählen Sie den Befehl in der Liste aus; Enter führt den obersten aus.</li>
</ol>
<p>Jeder Menübefehl und jedes Werkzeug ist dort mit seinem Menü und seiner Tastenkombination
aufgeführt, sodass Sie nichts im Menüband suchen müssen. Die Buchstaben müssen nur in der richtigen
Reihenfolge vorkommen („sp un“ findet Speichern unter, „seit li“ findet Seite nach links drehen),
und die Befehle, die Sie zuletzt aus der Palette ausgeführt haben, stehen oben.</p>
<h3 id="start-13">Design</h3>
<p class="where">Ansicht &gt; Design</p>
<p>Wie Windows (Wie System unter Linux und macOS), Hell oder Dunkel. Die Menüs, einschließlich der
Kontextmenüs, folgen dem Design; das Grau um die Seiten bleibt grau.</p>
<p><b>Ansicht &gt; Textbeschriftungen in Symbolleisten anzeigen</b> fügt Namen unter den Symbolen
hinzu. Zeigen Sie auf eine Schaltfläche oder ein Feld einer Symbolleiste oder des Menübands, um
eine QuickInfo mit ihrer Funktion und ihrer Tastenkombination zu sehen (der unter
Tastenkombinationen festgelegten); eine Schaltfläche mit mehreren Werkzeugen (Formen, Messen) nennt
das angezeigte Werkzeug und seine Taste. Auf der Registerkarte CAD nennt die QuickInfo die
Buchstaben, die Sie in die Befehlszeile eingeben (Verschieben: M eingeben und Enter drücken).</p>
<h3 id="start-9">Nachtmodus (weiße Linien auf Schwarz)</h3>
<p class="shortcut">F12</p>
<p class="where">Menü Ansicht; Registerkarte Ansicht; Einstellungen &gt; Seiten und Anzeige</p>
<p>Stellt die Seiten wie einen CAD-Bildschirm dar. Die Helligkeit wird umgekehrt, die Farben
bleiben erhalten, sodass schwarze Linien und Text auf einem schwarzen Blatt weiß werden, während
eine rote Linie rot und eine gelbe Hervorhebung gelb bleibt. Bilder und Scans werden ebenfalls
umgekehrt, wie ein Negativ.</p>
<p>Nur die Bildschirmanzeige ändert sich: Drucken, Export, Bereich aufnehmen und die gespeicherte
Datei bleiben wie immer. Ihre Auswahl wird gespeichert.</p>
<h3 id="start-10">Dünne Linien verbessern</h3>
<p class="where">Menü Ansicht; Einstellungen &gt; Seiten und Anzeige; standardmäßig eingeschaltet</p>
<p>Jede Linie wird mindestens ein Bildschirmpixel breit gezeichnet, wie bei der gleichnamigen
Option in Acrobat. CAD-Zeichnungen verwenden sehr dünne Linien (ein Zehntel Punkt oder weniger); in
ihrer tatsächlichen Breite bedecken sie verkleinert nur einen Teil eines Bildschirmpixels und
erscheinen blassgrau. Mit dieser Option bleiben sie bei jedem Zoom dunkel und gut lesbar.</p>
<p>Nur die Bildschirmanzeige ändert sich: Drucken, Export, OCR, Vergleichen und die gespeicherte
Datei verwenden die tatsächlichen Linienbreiten. Ihre Auswahl wird gespeichert.</p>
<h3 id="start-11">Linienstärken anzeigen</h3>
<p class="where">Menü Ansicht; der Pfeil der Gruppe Darstellung auf der Registerkarte Ansicht; Einstellungen &gt; Seiten und
Anzeige; standardmäßig eingeschaltet</p>
<p>Linien werden in den Breiten gezeichnet, die die Zeichnung ihnen gibt. Schalten Sie die Option
aus, um jede Linie der Zeichnung auf der Seite dünn zu zeichnen, ein Bildschirmpixel breit, wie
CAD-Programme es bei ausgeblendeten Linienstärken tun: Eine kräftige Umrisslinie und eine dünne
Maßlinie sehen gleich aus, und dicht beieinanderliegende Linien bleiben verkleinert getrennt.
Markierungen behalten ihre eigenen Breiten.</p>
<p>Nur die Bildschirmanzeige ändert sich: Drucken, Export, OCR, Vergleichen und die gespeicherte
Datei verwenden die tatsächlichen Linienbreiten. Ihre Auswahl wird gespeichert.</p>
<h3 id="start-12">Markierungen außerhalb der Seite</h3>
<p>Platzieren Sie Markierungen, Bilder und aufgenommene Blätter an beliebiger Stelle im Grau um
eine Seite: neben einer Zeichnung, oder fügen Sie andere Blätter daneben ein, um einen über
mehrere Blätter verteilten Plan wieder zusammenzusetzen (Bereich aufnehmen, Umschalt+P, hält sie
scharf). Eine Seite mit Markierungen daneben erhält genau den Platz, den diese brauchen, an den
betreffenden Rändern (links und rechts gleich viel, damit die Seiten bündig bleiben; bei zwei
Seiten nebeneinander rückt die nächste Seite zur Seite, damit nichts verdeckt wird). Ein Klick
oder Ziehen im Grau wirkt auf die nächstgelegene Seite.</p>
<p>Solche Markierungen werden in der Datei gespeichert, aber <b>nicht gedruckt</b>, sofern Sie das
nicht im Fenster Drucken wählen (Markierungen außerhalb der Seiten), und andere PDF-Programme wie
Acrobat zeigen sie nicht an (in Acrobat sehen Sie sie höchstens durch Verkleinern), verwenden Sie
sie also für Ihre eigenen Notizen.</p>
<p class="tip">Um allen den Platz zu geben, verwenden Sie stattdessen <b>Seiten &gt; Platz um
Seite hinzufügen...</b>: Dieser Platz ist Teil der Seite.</p>
<ul>
<li><b>Ansicht &gt; Seite und Markierungen einpassen</b> (auch in der Liste des Zoomfelds) zeigt
eine Seite mit allem daneben; Ganze Seite und Seitenbreite passen die Seiten wie immer ein.</li>
<li><b>Überprüfen &gt; Markierungen anzeigen</b> blendet alle aus oder ein; <b>Markierungen auf
der Seite anzeigen</b> und <b>Markierungen außerhalb der Seiten anzeigen</b> blenden die eine oder
die andere Art aus (sind die außerhalb ausgeblendet, schließt sich der Platz um die Seiten).</li>
<li>Dokument bereinigen und Ausgeblendete Informationen entfernen (beim Anwenden von Schwärzungen)
entfernen die Markierungen, die ganz außerhalb einer Seite liegen.</li>
</ul>
<p>Wenn in einem Dokument zum ersten Mal etwas, das Sie zeichnen, einfügen oder verschieben, über
die Seite hinausreicht, fragt KanzonasPDF, wie solche Markierungen gedruckt werden: <b>Nicht
drucken</b>, <b>Selbes Blatt</b> oder <b>Zusätzliches Blatt</b>. Ihre Antwort ist die
Voreinstellung im Fenster Drucken (Sie können sie dort noch ändern). Aktivieren Sie <b>Nicht mehr
fragen</b>, um die Frage abzustellen.</p>


<h2 id="free">Kostenlos</h2>
<p class="intro">Offizielle Versionen von KanzonasPDF bleiben kostenlos, für private und
kommerzielle Nutzung.</p>
<ul>
<li>Keine Abonnements und kein Ablauf einer Testphase.</li>
<li>Keine kostenpflichtigen Funktionsstufen: Freiwillige Spenden schalten nie Funktionen frei.</li>
<li>Kein Konto erforderlich und kein kostenpflichtiger Cloud-Dienst erforderlich.</li>
</ul>
<p>Der Quellcode ist unter der GNU AGPL-3.0 verfügbar.</p>


<h2 id="navigate">Im Dokument bewegen</h2>
<p class="intro">Blättern, springen und zurückkehren, zoomen und verschieben, Links folgen und
erstellen, Text suchen und ersetzen, und zwei Stellen gleichzeitig sehen.</p>
<h3 id="navigate-0">Nächste / vorherige Seite</h3>
<p class="where">Ansicht &gt; Gehe zu; die Schaltflächen &#9664; &#9654; neben der Seitenzahl in der unteren
Leiste</p>
<ul><li>Nächste oder vorherige Seite: Pfeiltaste Rechts oder Links, Bild ab oder Bild auf.</li><li>Erste oder letzte Seite: Pos1 oder Ende.</li><li>Gehe zu Seite: Strg+Alt+G.</li></ul>
<p>Geben Sie eine Seitenzahl in das Seitenfeld ein und drücken Sie Enter, um dorthin zu springen.
<b>Ansicht &gt; Gehe zu &gt; Gehe zu Seite...</b> (Strg+Alt+G) setzt den Cursor in das Seitenfeld,
bereit für eine Zahl. Bei den klassischen Symbolleisten befinden sich die Schaltflächen und das
Seitenfeld in der Symbolleiste.</p>
<p>Ansicht &gt; Gehe zu enthält auch <b>Nächste Seite</b>, <b>Vorherige Seite</b>, <b>Erste
Seite</b> und <b>Letzte Seite</b>, sodass die Befehlspalette und die CAD-Befehlszeile sie
ebenfalls finden („nächste seite“, „letzte seite“).</p>
<h3 id="navigate-1">Zurück / Vorwärts</h3>
<p class="shortcut">Alt+Links / Alt+Rechts</p>
<p class="where">Ansicht &gt; Gehe zu &gt; Zurück und Vorwärts; die Pfeile neben Rückgängig und Wiederholen, links neben
den Registerkarten des Menübands; die ersten beiden Einträge beim Rechtsklick auf die Seite</p>
<p><b>Zurück</b> kehrt an die Stelle zurück, an der Sie vor einem Sprung waren, mit demselben
Ausschnitt und Zoom, und <b>Vorwärts</b> geht nach Zurück wieder vorwärts. Ein Sprung ist:</p>
<ul><li>das Folgen eines Links, auch eines Links zu einem anderen PDF (Zurück kehrt zu dem Dokument
zurück, in dem Sie waren, und öffnet es erneut, falls Sie seine Registerkarte geschlossen
haben);</li><li>ein Lesezeichen, Gehe zu Seite, Erste Seite oder Letzte Seite oder eine im Bereich
Seiten angeklickte Seite;</li><li>eine in der Markierungsliste oder mit Nächster / Vorheriger
Kommentar ausgewählte Markierung oder ein in einem Set ausgewähltes Blatt;</li><li>der erste
Treffer einer Suche (die weiteren Treffer fügen keine Schritte hinzu).</li></ul>
<p>Scrollen und die nächste oder vorherige Seite sind keine Sprünge. Bis zu 100 Schritte werden in
jede Richtung aufbewahrt; ein neuer Sprung nach Zurück beginnt von dort aus neu. Ein Link zu einer
Seite zeigt diese Seite ab der Stelle, die der Link angibt, auch auf um eine Vierteldrehung
gedrehten Blättern, und nie so weit unten, dass die Seite das Fenster verlässt.</p>
<h3 id="navigate-2">Das Ziel eines Links nebenbei ansehen</h3>
<p class="where">Mittelklick auf einen Link; Einstellungen &gt; Maus &gt; Mittelklick auf einen Link
öffnet</p>
<ol><li>Klicken Sie mit der mittleren Maustaste auf einen Link zu einer Seite desselben Dokuments
(mit gedrückter Strg-Taste, wie bei einem Linksklick, außer mit dem Werkzeug Hand).</li><li>Beim
ersten Mal wählen Sie, wo er sich öffnet: in einer <b>neuen Registerkarte</b> des Dokuments, rechts
neben seiner eigenen Registerkarte, oder in der <b>geteilten Ansicht</b>. Aktivieren Sie <b>Meine
Auswahl merken</b>, um die Frage abzustellen.</li></ol>
<p>Sie sehen, wohin der Link führt, ohne Ihre Stelle zu verlassen. Die neue Registerkarte ist
schreibgeschützt, und ihr Name sagt es: „(schreibgeschützt)“. Sie folgt jeder Bearbeitung in der
eigenen Registerkarte des Dokuments, aber bearbeiten, markieren, speichern und rückgängig machen
Sie dort (Speichern und Rückgängig in der schreibgeschützten Registerkarte wirken auf diese). Das
Schließen der schreibgeschützten Registerkarte lässt das Dokument geöffnet, und das Schließen des
Dokuments schließt seine schreibgeschützten Registerkarten. Die geteilte Ansicht ist ebenfalls
schreibgeschützt.</p>
<p class="tip">Ziehen mit gedrücktem Mausrad verschiebt die Seite weiterhin: Nur ein Klick mit der
mittleren Taste öffnet den Link.</p>
<h3 id="navigate-3">Vergrößern / Verkleinern</h3>
<p class="shortcut">Strg+Plus / Strg+Minus</p>
<p class="where">Menü Ansicht; Registerkarte Start &gt; Zoom; der Zoomregler und das Zoomfeld in der unteren
Leiste</p>
<p>Strg+Mausrad zoomt ebenfalls, und <b>Strg+=</b> vergrößert auch (ohne Umschalt). <b>Seitenbreite</b> ist Strg+2, <b>Ganze Seite</b> Strg+0, <b>An Inhalt anpassen</b> Strg+3 und <b>Originalgröße</b> Strg+1. Die vier Einpassungsbefehle stehen auch am Ende der Liste des Zoomfelds.</p>
<p><b>Ansicht &gt; An Inhalt anpassen</b> zoomt so, dass das auf der Seite Gezeichnete die Breite
des Fensters ausfüllt, ohne die leeren seitlichen Ränder, und behält Ihre Stelle auf der Seite bei,
wie Seitenbreite: Ein Buch mit breiten Rändern ist auf einem Laptop größer zu lesen, und eine
kleine Zeichnung auf einem großen Blatt füllt das Fenster in der Breite aus.</p>
<p>Angezeigte Markierungen zählen zur Zeichnung; eine leere Seite verwendet Ganze Seite.</p>
<p>Geben Sie in das Zoomfeld einen Prozentwert von 10% bis 6400% ein: 25.5 und 25,5 funktionieren
beide, ebenso 1,000 für 1000%. Ein Zoom, der kein ganzzahliger Prozentwert ist, wird mit einer
Dezimalstelle angezeigt.</p>
<p>Mit dem Mausrad folgt die Seite sofort, etwas unscharf, und wird scharf gezeichnet, sobald das
Rad stillsteht. Umfangreiche Zeichnungen und große Scans bauen sich nach jedem Zoomen oder Scrollen
auf dieselbe Weise auf, die Fenstermitte zuerst, sodass das Fenster nie auf sie wartet.</p>
<p><b>Seitenbreite</b>, <b>Ganze Seite</b> und <b>An Inhalt anpassen</b> passen weiterhin ein, wenn sich die Größe des Fensters oder eines
Bereichs ändert, bis Sie selbst einen Zoom wählen. Dokumente öffnen sich mit Seitenbreite auf der Seite, auf der Sie
zuletzt waren; ändern Sie beides unter Einstellungen &gt; Start und Öffnen (<b>Zoom beim Öffnen</b> und
<b>Auf der zuletzt angezeigten Seite wieder öffnen</b>).</p>
<p class="tip">Ein sehr langes Dokument lässt sich nicht ganz so stark vergrößern: Alle seine
Seiten untereinander müssen innerhalb der größten Fläche bleiben, die ein Fenster darstellen
kann.</p>
<h3 id="navigate-4">Seitenminiaturen</h3>
<p class="shortcut">F4</p>
<p class="where">Ansicht &gt; Seitenminiaturen; Registerkarte Ansicht &gt; Bereiche; die Bereichsleiste</p>
<p>Blendet den Bereich Seiten ein oder aus, ein kleines Bild jeder Seite. Klicken Sie auf eines, um
zu dieser Seite zu springen (Zurück kehrt zurück). Unter <a href="#pages">Seiten</a> erfahren Sie,
wie Sie dort Seiten verschieben, hinzufügen und löschen.</p>
<h3 id="navigate-5">Links im PDF</h3>

<p>Zeigen Sie auf einen Link, um zu sehen, wohin er führt. Mit dem Werkzeug <b>Hand</b> klicken Sie
darauf (der Zeiger wird zur Hand). Mit jedem anderen Werkzeug, in jedem Mausmodus, verwenden Sie
<b>Strg+Klick</b> (wenn Sie Strg über einem Link gedrückt halten, erscheinen eine Hand und das
Ziel).</p>
<ul><li>Ein Link zu einer Seite im Dokument springt dorthin.</li><li>Bei einer Web- oder
E-Mail-Adresse wird zuerst nachgefragt, dann öffnet sie sich in Ihrem Browser oder E-Mail-Programm
(aktivieren Sie <b>Nicht mehr fragen</b>, um die Frage künftig zu überspringen).</li><li>Ein Link
zu einem anderen PDF öffnet es in einer neuen Registerkarte; einer zu einer benannten Stelle darin
öffnet es an dieser Stelle.</li><li>Bei einem Link zu einer anderen Art von Datei wird vor dem
Öffnen nachgefragt. Nur gängige Dokumente, Bilder, Medien und Zeichnungen werden geöffnet: Links,
die ein Programm, ein Skript oder eine Datei mit Makros starten würden, werden abgelehnt.</li><li>Bei einem Link zu einer Datei auf einem anderen Computer (einer Netzwerkfreigabe) wird zuerst nachgefragt; unter Windows sendet das Öffnen Ihre Windows-Anmeldung an diesen Computer.</li></ul>
<p>Links, die AutoCAD und andere CAD-Programme beim Plotten eines Plansatzes schreiben, funktionieren
auf diese Weise, auch Links zu Dateien mit Leerzeichen im Namen.</p>
<p><b>Wenn die verlinkte Datei nicht dort ist, wo der Link angibt</b> (ein auf dem Computer einer
anderen Person erstelltes Verzeichnis verweist in deren eigenen Benutzerordner, C:\\Users\\<i>ihr Name</i>\\...,
oder die Ordner wurden verschoben oder an einen anderen Ort synchronisiert), sucht KanzonasPDF sie
ausgehend vom Ordner des Dokuments, das Sie gerade lesen: den Dateinamen des Links in diesem Ordner
oder seine letzten Ordner und den Dateinamen (Zeichnungen\\14854940.pdf) in diesem Ordner oder
einigen Ordnern darüber. Findet es die Datei, öffnet es sie, und die Statusleiste nennt die
geöffnete Datei; andernfalls nennt die Meldung, wohin der Link zeigt und, unter Windows, ob das
der Benutzerordner einer anderen Person ist.</p>
<p class="tip">Warum Strg: Ein einfacher Klick wählt aus, zeichnet auf oder bearbeitet, worauf der
Link liegt, sodass die Arbeit an verlinktem Text, Bildern oder Markierungen den Link nie
versehentlich öffnet.</p>
<h3 id="navigate-6">Alles zu einem Link machen</h3>
<p class="where">Rechtsklick auf die Auswahl &gt; Link hinzufügen...</p>
<ol><li>Wählen Sie aus, was anklickbar sein soll: <b>Wörter</b> mit dem Werkzeug Auswählen,
<b>Markierungen</b> (Stempel, Textfelder, Formen, Bilder, Unterschriften) oder die eigenen
<b>Bilder, Formen und Texte</b> der Seite mit Objekte bearbeiten.</li><li>Klicken Sie mit der
rechten Maustaste darauf und wählen Sie <b>Link hinzufügen...</b>.</li><li>Geben Sie eine Web-
oder E-Mail-Adresse ein (www.example.com genügt; https:// wird ergänzt), oder wählen Sie eine Seite
in diesem Dokument.</li><li>Wählen Sie das <b>Aussehen</b>.</li></ol>
<p>Nur die ausgewählten Wörter werden anklickbar; eine Auswahl über mehrere Zeilen ergibt einen
Link. Die Darstellungsarten:</p>
<ul><li><b>Unterstreichen</b>: eine dünne blaue Linie, die in die Seite gezeichnet wird (Standard
für Wörter).</li>
<li><b>Rahmen darum</b>.</li><li><b>Nichts</b> (Standard für Bilder, Formen und Markierungen; der
Zeiger findet den Link trotzdem).</li></ul>
<p>Die Wörter, das Bild oder die Markierung selbst ändern sich nicht.</p>
<h3 id="navigate-7">Links bleiben bei ihrem Element</h3>
<p>Verschieben, skalieren oder drehen Sie eine verlinkte Markierung, ein Bild, eine Form oder einen
Absatz, oder verschieben Sie eine verlinkte Zeile mit Text bearbeiten, und der Link (samt
Unterstreichung) wandert mit; löschen Sie das Element, und sein Link wird ebenfalls gelöscht. Beim
Bearbeiten verlinkter Wörter mit Text bearbeiten bleibt ihr Link erhalten, auch die Links, die
AutoCAD in einen Plansatz schreibt.</p>
<p>Ein Link merkt sich, worauf er erstellt wurde, und nur dieses nimmt ihn mit: Eine Wolke oder ein
Rahmen, der um verlinkte Wörter gezeichnet wurde, nimmt den Link der Wörter nicht mit, wenn er
verschoben oder gelöscht wird. Wo sich Links überlappen, wirken Link entfernen und Link bearbeiten
auf den kleinsten unter dem Zeiger (den Link der Wörter, nicht den Link einer Wolke um sie
herum).</p>
<h3 id="navigate-8">Neuer Linktext</h3>
<p class="where">Registerkarte Start &gt; Einfügen &gt; Links; Werkzeuge &gt; Seitenwerkzeuge &gt; Links</p>
<ol><li>Wählen Sie das Werkzeug <b>Links</b>.</li><li>Klicken Sie auf eine leere Stelle des
Papiers, oder ziehen Sie dort einen Rahmen auf.</li><li>Geben Sie die Adresse ein oder wählen Sie
eine Seite. <b>Diesen Text auf die Seite schreiben</b> ist aktiviert, und der Text zeigt die
Adresse, während Sie sie eingeben; geben Sie stattdessen eigene Wörter ein, wenn Sie möchten
(„Unsere Website“).</li></ol>
<p>Der Text wird blau und unterstrichen in die Seite geschrieben, in der Größe, die Text bearbeiten
für neuen Text verwendet (oder passend zum Rahmen), und der Link deckt genau ihn ab.</p>
<p class="tip">Ziehen Sie einen Rahmen über etwas, das bereits auf der Seite ist (eine Zeichnung,
einen Scan), um diesen Bereich anklickbar zu machen, ohne etwas zu schreiben.</p>
<h3 id="navigate-9">Einen Link ändern oder entfernen</h3>
<p class="where">Rechtsklick auf einen Link &gt; Link bearbeiten... oder Link entfernen; mit dem Werkzeug Links
darauf klicken</p>
<p><b>Link bearbeiten...</b> ändert das Ziel, das Aussehen und die Wörter, die er geschrieben hat.
<b>Link entfernen</b> entfernt den Link und seine Unterstreichung; die Wörter oder das Bild, auf
denen er lag, bleiben, und Wörter, die der Link selbst geschrieben hat, werden mit entfernt. Ein
Klick auf einen Link mit dem Werkzeug Links öffnet ihn ebenfalls zum Ändern, mit <b>Link
löschen</b>.</p>
<p>Das Werkzeug Links zeigt die Links der Seite als blau gestrichelte Rahmen. Alle Teile eines
Links (mehrere Zeilen) werden gemeinsam geändert und entfernt. Strg+Z macht alles davon
rückgängig.</p>
<p class="tip">Für einen ganzen Plansatz erstellt <b>Seiten &gt; Blattverweise verknüpfen...</b> die
Links anhand der Blattnummern für Sie.</p>
<h3 id="navigate-10">Ansicht verschieben</h3>
<p class="shortcut">H</p>
<p class="where">Werkzeuge &gt; Hand; die Bildlaufleisten</p>
<p>Wählen Sie das Werkzeug Hand und ziehen Sie die Seite, oder verwenden Sie die Bildlaufleisten. Mit jedem Werkzeug können Sie <b>die Leertaste gedrückt halten und ziehen</b> oder <b>das Mausrad gedrückt halten und ziehen</b>: Der Zeiger ist eine Hand, solange
die Leertaste gedrückt ist, und das Loslassen der Leertaste gibt das Werkzeug zurück (ein in ein
Textfeld oder Formularfeld eingegebenes Leerzeichen bleibt ein Leerzeichen). <b>Umschalt+Mausrad</b> (oder Umschalt+Links und Umschalt+Rechts) scrollt immer nach links und rechts, in jedem Mausmodus, auch dort, wo ein Mausradschritt sonst umblättern würde. KanzonasPDF startet mit dem Werkzeug Hand im
Mausmodus Hand.</p>
<p class="tip">Über einer Dropdownliste oder einem Zahlenfeld mit Pfeilen nach oben und unten, in
einem Fenster, einem Bereich oder dem Menüband, scrollt das Mausrad den umgebenden Inhalt und lässt
den Wert unverändert: Klicken Sie darauf, oder verwenden Sie die Pfeiltasten oder seine Pfeile, um
ihn zu ändern.</p>
<h3 id="navigate-11">Mausmodus</h3>
<p class="shortcut">F2</p>
<p class="where">Registerkarte Start &gt; Maus (Auswählen, Hand und CAD); das Menü Ansicht; Einstellungen &gt;
Maus</p>
<p>Drei Arbeitsweisen, jede mit eigenen Optionen (siehe <a href="#preferences">Einstellungen</a>).
Ihre Auswahl wird gespeichert.</p>
<ul><li><b>Maus: Standard (Pfeil, Mausrad blättert)</b>: KanzonasPDF startet mit dem Werkzeug
Auswählen (dem Pfeil), und Esc kehrt zu ihm zurück; das Mausrad scrollt, und Strg+Mausrad zoomt.
In diesem Modus zieht nichts die Seite: Die Wahl des Werkzeugs Hand (H) ergibt Auswählen, halten
Sie also das Mausrad (oder die Leertaste) gedrückt und ziehen Sie, um die Seite zu verschieben,
oder wechseln Sie in den Mausmodus Hand.</li>
<li><b>Maus: Hand (Seite ziehen)</b>: startet mit dem Werkzeug Hand, das nur zum Ansehen dient: Es
zieht die Seite, folgt Links und füllt Formularfelder aus, wählt aber nie Text, Markierungen oder
Objekte aus (wählen Sie dafür Auswählen, V). Die freie Seitenbewegung ist in diesem Modus
eingeschaltet, sodass die Hand die Seite überallhin zieht, auch wenn sie ins Fenster passt. So
startet KanzonasPDF anfangs.</li>
<li><b>Maus: CAD (Mausrad zoomt, Mausrad gedrückt halten zum Verschieben)</b>: Wie in AutoCAD zoomt
das Mausrad um den Cursor herum hinein und heraus, und das gedrückte Mausrad verschiebt das Blatt,
sodass Sie sich bei jedem aktiven Werkzeug in einer Zeichnung bewegen können. Wie in Bluebeam
halten Sie <b>Strg</b> gedrückt und drehen das Mausrad, um nach oben und unten zu scrollen. Die
Seiten liegen auf einer offenen Arbeitsfläche, der Zeiger ist ein <b>Plus</b> (außer bei der Hand),
die Auswahl funktioniert wie in CAD, und die Registerkarte <b>CAD</b> erscheint im Vordergrund, mit
Verschieben, Kopieren, Drehen und den anderen CAD-Befehlen (siehe <a href="#cad">CAD-Modus</a>). F2
schaltet ihn ein und wieder aus, zurück zum vorherigen Modus.</li></ul>
<h3 id="navigate-12">Freie Seitenbewegung (Seite über ihre Ränder hinaus ziehen)</h3>
<p class="where">Menü Ansicht; unter dem Pfeil von Registerkarte Ansicht &gt; Darstellung</p>
<p>Eine offene Arbeitsfläche um die Seiten, sodass das Werkzeug Hand (oder das gedrückte Mausrad)
die Seite überallhin zieht, nach oben, unten und seitwärts, selbst wenn die ganze Seite ins Fenster
passt, zum Beispiel nach Ganze Seite.</p>
<p>Das Menü schaltet sie für den aktuellen Mausmodus um; jeder Modus merkt sich seine eigene
Einstellung (eingeschaltet im Modus Hand, ausgeschaltet im Modus Standard, eingeschaltet im Modus
CAD).</p>
<h3 id="navigate-13">Eine Seite pro Mausradschritt blättern</h3>
<p class="where">Menü Ansicht; standardmäßig eingeschaltet</p>
<p>Wenn die ganze Seite von oben bis unten und von links bis rechts ins Fenster passt (zum Beispiel
nach <b>Ganze Seite</b>), springt jeder Schritt des Mausrads zur nächsten oder vorherigen Seite,
zentriert, statt ein Stück zu scrollen. Sobald Sie so weit vergrößern, dass ein Rand der Seite
außerhalb des Fensters liegt, scrollt das Mausrad normal. Schalten Sie die Option für
gleichmäßiges Scrollen aus. Jeder Mausmodus merkt sich seine eigene Einstellung; im CAD-Modus
zoomt das Mausrad stattdessen.</p>
<p class="tip">Halten Sie <b>Umschalt</b> gedrückt, um nach links und rechts zu scrollen, statt
umzublättern.</p>
<h3 id="navigate-14">Text suchen</h3>
<p class="shortcut">Strg+F</p>
<p class="where">Bearbeiten &gt; Suchen; das Suchfeld rechts neben den Registerkarten des Menübands</p>
<ol><li>Drücken Sie Strg+F.</li><li>Geben Sie den Suchbegriff ein.</li><li>Drücken Sie Enter (oder F3, <b>Weitersuchen</b>) für den nächsten Treffer und Umschalt+Enter (oder Umschalt+F3, <b>Rückwärts suchen</b>) für den vorherigen, oder verwenden Sie die Pfeile nach oben und unten neben dem Feld.</li></ol>
<p>Die Zahl neben dem Feld zeigt, bei welchem Treffer Sie sind und wie viele es gibt („3 von 120“;
„Keine Treffer“, wenn es keine gibt). Ein am Zeilenende durch Bindestrich getrenntes Wort zählt
als ein Treffer.</p>
<p>Die Suche beginnt auf der aktuellen Seite und zeigt den ersten Treffer, sobald sie ihn findet.
Bei langen Dokumenten durchsucht sie den Rest im Hintergrund (die Zahl lautet „3 von 120+“, und die
Statusleiste zeigt, wie viele Seiten fertig sind), während Sie weiterarbeiten. Eine Änderung des
Suchtexts oder eine Bearbeitung des Dokuments startet eine neue Suche.</p>
<p>Der aktuelle Treffer ist orange hinterlegt, mit einem kräftigen orangen Rahmen, der groß genug
bleibt, um ihn auch verkleinert bei winzigem Text zu erkennen. In der Ansicht <b>Ganze Seite</b>
holt jeder Treffer seine ganze Seite zentriert nach vorne.</p>
<h3 id="navigate-15">Text ersetzen...</h3>
<p class="shortcut">Strg+H</p>
<p class="where">Bearbeiten &gt; Text ersetzen...</p>
<ol><li>Geben Sie den Suchbegriff und den Ersatztext ein.</li><li>Aktivieren Sie bei Bedarf
<b>Groß-/Kleinschreibung beachten</b> oder <b>Nur ganze Wörter</b>.</li><li>Wählen Sie <b>Alle
Seiten</b> oder diese Seite.</li><li>Klicken Sie auf <b>Alle ersetzen</b>.</li></ol>
<p>Dies ändert den eigenen Text des PDFs (keine Kommentare). Jede geänderte Zeile wird so neu
geschrieben, wie Text bearbeiten es tut, in der eigenen Schriftart der Zeile, sofern diese die
Zeichen enthält, wobei jedes Wort seinen eigenen Stil behält (fett, kursiv, Farbe...). Seiten mit
noch nicht angewendeten Schwärzungsmarkierungen werden übersprungen (mit Angabe, welche). Strg+Z
macht die gesamte Ersetzung rückgängig.</p>
<p class="tip">Eine Zeile wird an Ort und Stelle neu geschrieben und nicht neu umbrochen: Läuft der
neue Text in anderen Text oder über den Seitenrand hinaus, nennt Text ersetzen die betroffenen
Seiten. Machen Sie es rückgängig, oder brechen Sie den Absatz mit Text bearbeiten neu um.</p>
<h3 id="navigate-16">Geteilte Ansicht</h3>
<p class="shortcut">F10</p>
<p class="where">Ansicht &gt; Geteilte Ansicht; Registerkarte Ansicht &gt; Bereiche</p>
<p>Eine zweite Ansicht, die unabhängig scrollt, unter den Dokumenten oder, mit <b>Nebeneinander</b>
in ihrer Leiste, daneben (wird gespeichert). Ziehen Sie die Leiste zwischen beiden, um den Platz
aufzuteilen. Sie dient nur zum Ansehen: Nehmen Sie Änderungen in der Hauptansicht vor (sie
erscheinen in beiden).</p>
<p>Ihre Liste zeigt <b>Das vorderste Dokument</b> (es folgt den Registerkarten) oder jedes andere
geöffnete Dokument, um einen Plan mit einem Detailblatt oder eine Revision mit einer anderen zu
vergleichen. Wird dieses Dokument geschlossen, zeigt sie das vorderste.</p>
<p>Aktivieren Sie <b>Synchronisieren</b>, um beide Ansichten gemeinsam zu verschieben und zu
zoomen, wie Sync in Bluebeam:</p>
<ul><li><b>Nach Seitenzahl</b> hält in beiden dieselbe Seite (zwei Revisionen eines
Plansatzes).</li><li><b>Nach den angezeigten Seiten</b> hält die beiden Seiten, die beim
Aktivieren angezeigt wurden, als Paar zusammen, jede mit ihrem Zoom (ein Plan und sein Detail);
das Bewegen einer Ansicht bewegt die andere.</li></ul>
<h3 id="navigate-17">Lineale</h3>
<p class="shortcut">Strg+R</p>
<p class="where">Ansicht &gt; Lineale; Registerkarte Ansicht &gt; Darstellung</p>
<p>Lineale oben und links am Dokument. Sie messen die Seite unter dem Zeiger (oder die angezeigte
Seite) von ihrer linken oberen Ecke aus, wie sie angezeigt wird, in Papiereinheiten: Die Länge der
Seite selbst ist das hellere Band, und eine Linie markiert die Position des Zeigers.</p>
<p>Klicken Sie mit der rechten Maustaste auf ein Lineal (oder auf das Quadrat, wo sie sich
treffen), um Zoll, Millimeter oder Punkt zu wählen; die Zeigerposition in der unteren Leiste
verwendet dieselben Einheiten. Beim ersten Mal sind es Zoll, wo der Computer in Zoll misst, sonst
Millimeter. Sie bleiben für alle Dokumente eingeschaltet, bis Sie sie ausschalten.</p>


<h2 id="reading">Angenehm lesen</h2>
<p class="intro">Lesen Sie auf dem ganzen Bildschirm, mit einer Seite oder zwei nebeneinander, als
großen reinen Text oder laut vorgelesen. Diese Funktionen finden Sie im Menü Ansicht und auf der
Registerkarte <b>Lesen</b> des Menübands.</p>
<h3 id="reading-0">Vollbild</h3>
<p class="shortcut">F11</p>
<p class="where">Ansicht &gt; Vollbild; Registerkarte Lesen &gt; Bildschirm</p>
<p>Nur die Seiten, auf dem ganzen Bildschirm: Symbolleisten oder Menüband, Menüleiste, Bereiche,
Registerkarten und Statusleiste werden ausgeblendet. Bewegen Sie den Zeiger ganz an den oberen
Bildschirmrand, und eine schmale Leiste wird eingeblendet, mit vorheriger und nächster Seite,
Zoom, den Seitenlayouts, Leseansicht, Diese Seite vorlesen und <b>Vollbild beenden</b>; sie
verschwindet wieder, wenn der Zeiger nach unten bewegt wird.</p>
<p><b>Esc</b> beendet das Vollbild, ebenso erneutes Drücken von F11; alles erscheint wieder wie
zuvor. Ist ein Werkzeug gewählt, legt das erste Esc es wie üblich ab, und das nächste beendet das
Vollbild (auch in der Leseansicht).</p>
<p class="tip">F11 schaltet wie in den meisten Programmen das Vollbild ein; Strg+Umschalt+L
funktioniert ebenfalls. Der CAD-Mausmodus liegt auf F2.</p>
<h3 id="reading-1">Präsentation</h3>
<p class="shortcut">F5</p>
<p class="where">Ansicht &gt; Präsentation; Registerkarte Lesen &gt; Bildschirm</p>
<p>Die Seiten einzeln, jede auf den ganzen Bildschirm vor schwarzem Hintergrund eingepasst, um sie
einem Publikum zu zeigen.</p>
<ul><li><b>Nächste Seite</b>: Klick, Leertaste, Pfeiltaste Rechts oder Runter, Bild ab, Enter oder N
(oder das Mausrad drehen).</li><li><b>Vorherige Seite</b>: Rechtsklick, Rücktaste, Pfeiltaste Links
oder Hoch, Bild auf oder P.</li><li><b>Pos1</b> und <b>Ende</b>: die erste und die letzte Seite;
geben Sie eine Seitenzahl ein und drücken Sie Enter, um dorthin zu springen.</li><li><b>B</b> (oder
die Punkttaste) schaltet den Bildschirm schwarz und <b>W</b> (oder die Kommataste) weiß, um die
Blicke des Publikums von der Folie zu lenken; jede Taste holt die Seite
zurück.</li><li><b>L</b> zeigt einen <b>Laserpointer</b>: einen roten Punkt, der der Maus folgt.</li>
<li><b>Links</b> funktionieren: Klicken Sie auf einen, um ihm zu folgen (über einem Link wird der
Zeiger zur Hand). <b>Alt+Links</b> kehrt zur Seite zurück, von der Sie kamen, und <b>Alt+Rechts</b>
geht wieder vorwärts. Eine Webadresse fragt zuerst nach und öffnet sich dann in Ihrem Browser; ein
Link zu einer anderen Datei beendet die Präsentation und öffnet die Datei im Fenster.</li><li><b>Zoom</b>:
<b>Strg+Mausrad</b> zoomt an der Zeigerposition hinein oder heraus, <b>Strg+Plus</b> und
<b>Strg+Minus</b> in der Bildschirmmitte, und <b>Strg+0</b> passt die Seite wieder ein (ebenso das
Umblättern). Im vergrößerten Zustand ziehen Sie, um sich auf der Seite zu bewegen; ein Klick ohne
Ziehen blättert weiterhin um oder folgt einem Link.</li></ul>
<p>Der Mauszeiger blendet sich nach zwei Sekunden ohne Bewegung aus. <b>Esc</b> beendet die
Präsentation, und das Fenster zeigt die Seite, auf der Sie aufgehört haben. Erneutes Drücken von
F5 holt die Präsentation wieder in den Vordergrund.</p>
<p>Markierungen werden so angezeigt, wie sie auf der Seite stehen (sofern Markierungen anzeigen
nicht ausgeschaltet ist). Die Präsentation zeigt das Dokument nur an: Nichts darin ändert die Datei.
Eine Änderung, die währenddessen im Fenster vorgenommen wird (mit der Präsentation auf einem zweiten
Bildschirm), ist sofort zu sehen, auch Schwärzungen anwenden und Rückgängig.</p>
<h3 id="reading-2">Seitenlayout</h3>
<p class="where">Ansicht &gt; Seitenlayout; Registerkarte Lesen &gt; Seitenlayout</p>
<p>Wird für jedes Dokument gespeichert, wie seine Seite und sein Zoom.</p>
<ul><li><b>Einzelne Seite</b> (Strg+5): eine Seite nach der anderen. Blättern Sie bis zu ihrem Ende
(Mausrad, Bild ab oder Pfeiltaste Runter am unteren Seitenrand), und die nächste Seite tritt an ihre
Stelle; oben führt Bild auf oder Pfeiltaste Hoch zurück zum Ende der vorherigen Seite.</li>
<li><b>Fortlaufend</b> (Strg+6): die Seiten untereinander (so, wie KanzonasPDF sie schon immer
angezeigt hat).</li>
<li><b>Zwei Seiten</b> (Strg+7): zwei Seiten nebeneinander, jeweils eine Doppelseite, umgeblättert
wie bei Einzelne Seite.</li>
<li><b>Zwei Seiten fortlaufend</b> (Strg+8): zwei Seiten nebeneinander, die Doppelseiten untereinander.</li>
<li><b>Deckblatt separat anzeigen</b>: Bei zwei Seiten nebeneinander steht die erste Seite (das
Deckblatt eines Buchs) allein rechts, sodass linke und rechte Buchseiten zusammenpassen: 2 und 3,
4 und 5 und so weiter. Ohne diese Option werden die Seiten als 1 und 2, 3 und 4 gepaart.</li></ul>
<p>Bei zwei Seiten nebeneinander bewegen die Pfeiltasten Links und Rechts, Nächste Seite und
Vorherige Seite um eine ganze Doppelseite; Seitenbreite passt die beiden Seiten in die Fensterbreite
ein und Ganze Seite die ganze Doppelseite.</p>
<p>Jedes Werkzeug funktioniert in jedem Layout, auch im Vollbild (jede Änderung ist ein Schritt, den
Rückgängig zurücknimmt). Bei zwei Seiten nebeneinander fügt <b>Einfügen</b> (Strg+V) unter Objekte
bearbeiten das Kopierte auf der Seite unter dem Zeiger ein, eine Auswahl, die von einer Seite auf
die daneben gezogen wird, wandert dorthin, und <b>Verschieben</b> und <b>Kopieren</b> im CAD-Modus
bringen sie auf die andere Seite, wenn der zweite Punkt dort angeklickt wird.</p>
<h3 id="reading-3">Leseansicht</h3>
<p class="shortcut">Strg+4</p>
<p class="where">Ansicht &gt; Leseansicht; Registerkarte Lesen &gt; Lesen</p>
<p>Der Text der Seite in einem Bereich an der Seite, neu umbrochen als einfache Absätze in großer
Schrift, die sich der Breite des Bereichs anpasst, für einen kleinen Bildschirm oder müde Augen.
Überschriften sind größer, wie auf der Seite; Bilder werden weggelassen. Spalten werden der Reihe
nach gelesen (die linke Spalte, dann die rechte), soweit der Text der Seite es zulässt.</p>
<p>Vergrößern oder verkleinern Sie die Schrift mit <b>A+</b> und <b>A&minus;</b> oder mit
Strg+Mausrad im Bereich (wird gespeichert). Der Bereich folgt der Seite, auf der Sie sich befinden,
und das PDF wird nicht geändert.</p>
<p class="tip">Eine gescannte Seite hat keinen Text zum Anzeigen, bis sie Text erkennen (OCR)
durchlaufen hat.</p>
<h3 id="reading-4">Vorlesen</h3>
<p class="where">Ansicht &gt; Vorlesen; Registerkarte Lesen &gt; Vorlesen; Datei &gt; Einstellungen &gt;
Lesen</p>
<p>Liest mit den eigenen Stimmen des Computers vor: Windows-Stimmen unter Windows, die
Systemstimmen unter macOS, Speech Dispatcher unter Linux.</p>
<ul><li><b>Diese Seite vorlesen</b> (Strg+Umschalt+V) liest die Seite vor, auf der Sie sich befinden.</li>
<li><b>Ab markiertem Text vorlesen</b> liest ab dem Text, den Sie mit dem Werkzeug Auswählen markiert
haben (oder ab dem Seitenanfang), bis zum Ende des Dokuments.</li>
<li><b>Ganzes Dokument vorlesen</b> (Strg+Umschalt+B) liest von der ersten bis zur letzten Seite.</li>
<li><b>Vorlesen anhalten oder fortsetzen</b> (Strg+Umschalt+C) und <b>Vorlesen beenden</b> (Strg+Umschalt+E).</li></ul>
<p>Der Text wird Satz für Satz in der Reihenfolge vorgelesen, in der ein Leser ihn liest
(Überschriften, dann die Spalten nacheinander). Der vorgelesene Satz ist auf der Seite hellblau
hinterlegt und das gesprochene Wort dunkler blau (bei Stimmen, die mitteilen, bei welchem Wort sie
sind), und die Seite blättert mit. Wählen Sie Stimme und Geschwindigkeit unter Datei &gt;
Einstellungen &gt; Lesen.</p>
<p class="tip">Installieren Sie unter Linux Speech Dispatcher (das Paket speech-dispatcher, mit
einer Stimme wie espeak-ng), wenn beim Vorlesen gemeldet wird, dass keine Sprachausgabe verfügbar
ist.</p>
<h3 id="reading-5">Automatischer Bildlauf</h3>
<p class="shortcut">Strg+Umschalt+A</p>
<p class="where">Ansicht &gt; Automatischer Bildlauf; Registerkarte Lesen &gt; Lesen</p>
<p>Das Dokument läuft langsam von selbst weiter. Die Pfeiltasten Hoch und Runter machen es
langsamer oder schneller (die Geschwindigkeit wird gespeichert), und Esc oder erneut Automatischer
Bildlauf hält es an. Bei Einzelne Seite und Zwei Seiten blättert es auch die Seiten um.</p>


<h2 id="cad">CAD-Modus: Auswählen und die Registerkarte CAD</h2>
<p class="intro">Im CAD-Modus wählt KanzonasPDF aus und bearbeitet wie ein CAD-Programm: Klicken,
Bewegen, Klicken statt Ziehen, eine Befehlszeile zum Eintippen und Verschieben, Kopieren, Drehen
und die anderen Befehle der Registerkarte CAD.</p>
<h3 id="cad-mode">CAD-Modus einschalten</h3>
<p class="shortcut">F2</p>
<p class="where">Ansicht &gt; Maus: CAD; Registerkarte Start &gt; Maus; Einstellungen &gt; Maus</p>
<p>Der CAD-Modus beginnt mit <b>Objekte bearbeiten</b>, das alles auf einmal auswählt: die eigenen
Linien, Texte und Bilder der Zeichnung und die darauf gezeichneten Markierungen (Wolken, Linien,
Notizen...) in einer Auswahl. Verschieben, Kopieren, Drehen, Skalieren, Spiegeln, Ausrichten, Reihe
und Löschen wirken dann auf alles zusammen, und ein Strg+Z macht es rückgängig. Der Text der
Zeichnung wird verschoben und kopiert, aber nicht gedreht, skaliert oder gespiegelt.</p>
<p><b>Auswählen</b> (Registerkarte CAD, oder V, wenn Buchstaben nicht an die Befehlszeile gehen)
wählt auf dieselbe Weise nur Ihre Markierungen oder die Zeichen des Seitentexts aus.</p>
<h3 id="cad-clicks">Nur Klicks, wie in AutoCAD</h3>
<ol>
<li>Klicken Sie, um zu beginnen: die erste Ecke eines Auswahlrahmens, ein Griff, das Ausgewählte,
der erste Punkt einer Form.</li>
<li>Bewegen Sie die Maus, ohne eine Taste zu halten. Was Sie gerade tun, folgt dem Zeiger, sodass
Sie es sehen, bevor es entsteht.</li>
<li>Klicken Sie erneut, um abzuschließen.</li>
</ol>
<p>Im CAD-Modus halten Sie die Maustaste nie gedrückt: Was andere Programme durch Ziehen erledigen,
ist hier <b>Klicken, Bewegen, Klicken</b>.</p>
<ul>
<li><b>Esc</b> oder ein <b>Rechtsklick</b> bricht ab und stellt alles wieder her, wie es war.</li>
<li>Drücken, Ziehen und Loslassen zählt als Klick und Bewegung: Beim Loslassen entsteht nichts,
der nächste Klick schließt ab.</li>
<li>Jedes Klicken, Bewegen, Klicken ist ein Strg+Z.</li>
<li>Gedrücktes <b>Mausrad</b> und Ziehen verschiebt weiterhin die Ansicht, auch mittendrin.</li>
</ul>
<p class="tip">Um stattdessen zu ziehen, schalten Sie <b>Klicken, bewegen, klicken</b> unter
Einstellungen &gt; Maus &gt; Optionen für CAD aus.</p>
<h3 id="cad-0">Klicken</h3>
<p>Klicken Sie auf etwas, um es zur Auswahl hinzuzufügen; <b>Umschalt+Klick</b> nimmt es heraus.
<b>Esc</b> hebt die ganze Auswahl auf, auch direkt nach einem für die Befehlszeile getippten
Buchstaben oder einem Klick, der einen Auswahlrahmen begonnen hat.</p>
<ul>
<li>Ein Klick auf leeres Papier behält die Auswahl bei.</li>
<li>Eine Markierung liegt über der Zeichnung, daher erfasst ein Klick darauf die Markierung. Eine
gesperrte Markierung wird nicht erfasst.</li>
<li>Das Ausgewählte wird <b>gestrichelt</b> gezeichnet (blaue Striche über Weiß, damit es auch auf
einer blauen Linie sichtbar ist), mit kleinen blauen <b>Griffen</b> an Enden und Ecken, wie in
AutoCAD.</li>
<li>Die <b>Pfeiltasten</b> verschieben die ganze Auswahl schrittweise, die Objekte der Zeichnung und
die Markierungen zusammen.</li>
<li>Ein Rechtsklick auf eine Markierung öffnet ihr eigenes Menü, auf die Objekte der Zeichnung
deren Menü.</li>
<li><b>Doppelklicken</b> Sie auf Text, um ihn zu bearbeiten: Der eigene Text der Seite öffnet sich in
Text bearbeiten, der Text einer Markierung (ein Textfeld, eine Notiz, der Kommentar einer Form) in
ihrem Editor.</li>
</ul>
<p><b>Vor dem Klicken</b> zeigt der Zeiger, was ein Klick erfassen würde. Über etwas, das er
erfassen kann (eine Markierung oder, mit Objekte bearbeiten, eine Linie, ein Text oder ein Bild der
Zeichnung selbst), erhält das Fadenkreuz in der Mitte ein kleines <b>Auswahlfeld</b>, wie in
AutoCAD, und dieses Element wird <b>abgeblendet</b> (heller gezeichnet), solange der Zeiger darüber
steht, sodass Sie sehen, was Verschieben, Kopieren, Spiegeln, Skalieren und die anderen Befehle
erfassen. Bereits Ausgewähltes wird nicht abgeblendet (es ist gestrichelt gezeichnet), eine
gesperrte Markierung erhält keines von beiden, und beides erscheint nicht, während ein Befehl nach
Punkten fragt.</p>
<p><b>Über mehrere Seiten:</b> Was auf einer Seite ausgewählt ist, bleibt ausgewählt (blau
gestrichelt umrandet), während Sie auf einer anderen Seite weitere Elemente zur Auswahl hinzufügen.
Löschen löscht alles in einem Schritt (ein Rückgängig stellt alles wieder her); die anderen Befehle
(Verschieben, die Pfeiltasten, Kopieren, Eigenschaften...) wirken auf das, was auf der aktuellen
Seite ausgewählt ist.</p>
<h3 id="cad-3">Klicken, Bewegen, Klicken</h3>
<ol>
<li>Klicken Sie auf leeres Papier.</li>
<li>Bewegen Sie den Zeiger: Der Rahmen folgt ihm.</li>
<li>Klicken Sie erneut.</li>
</ol>
<ul>
<li>Von links nach rechts ist es ein durchgezogenes <b>blaues Fenster</b>: Es erfasst, was ganz
darin liegt.</li>
<li>Von rechts nach links ist es ein gestrichelter <b>grüner Kreuzen-Rahmen</b>: Er erfasst alles,
was er berührt, auch eine Linie, die durch ihn hindurchläuft.</li>
<li>Halten Sie beim zweiten Klick Umschalt gedrückt, um stattdessen Elemente herauszunehmen.</li>
<li>Ein Fensterrahmen erfasst eine Kurve, wenn die gezeichnete Kurve darin liegt (ihre
Kontrollpunkte dürfen herausragen).</li>
</ul>
<p>Die erste Ecke wird markiert, sobald Sie klicken, und die Statusleiste fragt nach der anderen
Ecke. Ein schneller Klick zählt als Klick, auch wenn sich die Maus beim Drücken etwas bewegt hat,
und ein erneuter Klick auf die erste Ecke behält den Rahmen bei. Drücken auf leerem Papier, Ziehen
und Loslassen beginnt ebenfalls einen Rahmen: Seine andere Ecke ist der nächste Klick. Esc verwirft
einen begonnenen Rahmen.</p>
<p>Ein Rahmen (oder ein Lasso) kann auch auf dem <b>grauen Bereich um die Seite</b> beginnen und
enden, praktisch, wenn das Blatt voll ist. Eine gefüllte Form oder ein Bild, das das ganze Blatt
bedeckt (ein Hintergrund, ein Scan), zählt hier als leeres Papier: Ein Klick darauf beginnt einen
Rahmen, und nur ein Fenster um das ganze Blatt erfasst es (eine gefüllte Form auch ein Klick genau
auf ihren Rand).</p>
<p>Während Sie einen Rahmen oder ein Lasso aufziehen, <b>leuchtet</b> auf, was erfasst würde (blau
bei einem Fenster, grün bei einem Kreuzen-Rahmen), sodass Sie vor dem zweiten Klick (oder beim
Lasso vor dem Loslassen) sehen, was Sie erhalten; einmal erfasst, wird es gestrichelt mit Griffen
gezeichnet. Bei einer sehr großen Zeichnung baut sich die Anzeige während der Bewegung nach und nach
auf.</p>
<p>Mit Auswählen markiert ein Rahmen oder Lasso, der keine Markierungen erfasst, Text: die Zeichen
innerhalb eines Fensters oder die, die ein Kreuzen-Rahmen berührt (Strg+C kopiert sie).</p>
<h3 id="cad-4">Lasso</h3>
<p class="where">Einstellungen &gt; Maus &gt; Optionen für CAD</p>
<p>Das Lasso ist das Einzige im CAD-Modus, bei dem die Taste gehalten wird, daher ist es
ausgeschaltet, solange Sie nicht <b>Maustaste gedrückt halten und ziehen, um ein Lasso zu
zeichnen</b> einschalten. Dann zeichnet Halten der Taste und Ziehen von leerem Papier aus ein Lasso,
das dem Zeiger folgt.</p>
<ul>
<li>Zunächst nach rechts gezogen, ist es ein blaues Fensterlasso (was ganz darin liegt).</li>
<li>Nach links ist es ein grünes Kreuzen-Lasso (was es berührt).</li>
<li>Umschalt+Lasso nimmt Elemente heraus.</li>
</ul>
<h3 id="cad-7">Verschieben</h3>
<ol>
<li>Klicken Sie auf das Ausgewählte, um es aufzunehmen. Über einem ausgewählten Element ist der
Zeiger der Vierfachpfeil.</li>
<li>Bewegen Sie den Zeiger: Die ganze Auswahl (Markierungen und die eigenen Linien, Texte und Bilder
der Seite zusammen) folgt ihm, gestrichelt umrandet, ohne gehaltene Taste.</li>
<li>Klicken Sie auf das Ziel, um sie abzulegen (mit Fang wie beim Zeichnen; auch draußen auf dem
Grau neben der Seite).</li>
</ol>
<p>Oder geben Sie statt des letzten Klicks einen Abstand in die Befehlszeile ein und drücken Sie
Enter: Die Auswahl wird um diesen Abstand in Richtung Zeiger verschoben, in der Maßeinheit der Seite
(12'-6" funktioniert auch), wie bei der direkten Abstandseingabe in AutoCAD.</p>
<ul>
<li>Es ist ein Rückgängig-Schritt; Esc oder ein Rechtsklick setzt es zurück.</li>
<li>Ein Klick an einer anderen Stelle wählt aus oder beginnt einen Rahmen und verschiebt nichts.</li>
<li>Ein Doppelklick auf eine ausgewählte Markierung bearbeitet weiterhin ihren Text.</li>
</ul>
<p><b>Verschieben</b> auf der Registerkarte CAD verschiebt über einen Basispunkt (siehe <a href="#cad-17">Verschieben</a>).</p>
<h3 id="cad-8">Griffe</h3>
<p>Griffe funktionieren genauso: Klicken Sie auf einen, um ihn zu aktivieren, bewegen Sie, und
klicken Sie auf das Ziel. Die Statusleiste sagt, was der nächste Klick bewirkt. Die Griffe sind:</p>
<ul>
<li>die quadratischen Anfasser, die eine Markierung, die Objekte der Zeichnung oder den Rahmen um
mehrere Elemente in der Größe ändern;</li>
<li>die beiden Enden einer Linie und die Raute in ihrer Mitte, die sie biegt;</li>
<li>die Ecken eines Polygons, einer Polylinie oder einer Messung;</li>
<li>der runde Anfasser über einer Form, der sie <b>dreht</b> (der Winkel wird beim Bewegen angezeigt;
Umschalt: 15&deg;-Schritte).</li>
</ul>
<p><b>Größe ändern:</b> Eine einzelne ausgewählte Markierung zeigt ihre eigenen Anfasser (Ecken und
Seiten eines Rechtecks, Enden einer Linie); die eigenen Formen und Bilder der Zeichnung zeigen
Anfasser um sich herum; mehrere Elemente (oder Markierungen zusammen mit Objekten der Zeichnung)
zeigen einen Rahmen mit Anfassern um alle. Klicken Sie auf einen Anfasser, und er ist <b>aktiv</b>:
Er folgt dem Zeiger; klicken Sie erneut auf das Ziel. Die ganze Änderung ist ein Strg+Z. Der eigene
Text der Zeichnung wird nur verschoben.</p>
<p>Unter Einstellungen &gt; Maus lässt sich jede dieser Funktionen ein- oder ausschalten (siehe
<a href="#preferences">Einstellungen</a>).</p>
<p class="tip">Eine Ecke behält die Proportionen bei. Halten Sie beim Bewegen und beim zweiten Klick
Umschalt gedrückt, um die Größe frei zu ändern (Umschalt beim ersten Klick nimmt ein Element aus der
Auswahl heraus).</p>
<h3 id="cad-commands">Die CAD-Befehle verwenden</h3>
<p class="where">Registerkarte CAD &gt; Ändern; Menü CAD; die Befehlszeile</p>
<ol>
<li>Wählen Sie aus, was geändert werden soll.</li>
<li>Starten Sie den Befehl.</li>
<li>Beantworten Sie seine Eingabeaufforderungen in der Befehlszeile: Klicken Sie Punkte auf der
Seite an, geben Sie einen Wert ein und drücken Sie Enter, oder klicken Sie dort auf eine
Schaltfläche.</li>
</ol>
<p>Wie in AutoCAD können Sie auch zuerst den Befehl starten: Ist nichts ausgewählt, fordert er Sie
auf, <b>Objekte auszuwählen</b> (Klicks, Rahmen, Lassos wie oben), und <b>Enter</b> (oder ein
Rechtsklick) fährt mit dem Ausgewählten fort.</p>
<ul>
<li>Angeklickte Punkte fangen wie bei den Zeichenwerkzeugen an Linienenden und Ecken; halten Sie Alt
gedrückt, um nicht zu fangen.</li>
<li>Halten Sie beim Anklicken eines Punkts <b>Umschalt</b> oder <b>Strg</b> gedrückt, damit er
genau waagerecht oder senkrecht zum vorherigen Punkt liegt, bezogen auf die Seite, wie sie angezeigt
wird (wie Ortho in AutoCAD): eine waagerechte oder senkrechte Spiegelachse, ein Verschieben oder
Kopieren entlang einer Richtung. Ein Punkt, der an einem Objekt gefangen ist, behält die andere
Koordinate dieses Objekts, sodass er weiterhin daran ausgerichtet werden kann.</li>
<li>Esc (oder Abbrechen) beendet einen Befehl; Rechtsklick entspricht Enter.</li>
<li>Jede Änderung ist ein Strg+Z.</li>
</ul>
<h3 id="cad-tab">Die Registerkarte CAD</h3>
<p class="where">Nur im CAD-Modus angezeigt, zusammen mit dem Menü CAD</p>
<p>Damit der CAD-Modus für die tägliche Arbeit keine andere Registerkarte braucht, enthält die
Registerkarte CAD neben ihren Befehlen auch die meistgenutzten Werkzeuge (sie bleiben auch auf ihren
eigenen Registerkarten). Ähnliche Werkzeuge teilen sich eine Schaltfläche, wie im Menüband von
AutoCAD: Klicken Sie auf die Schaltfläche für das angezeigte Werkzeug oder auf den Pfeil daneben,
um ein anderes zu wählen; die Schaltfläche zeigt dann das zuletzt verwendete (oder das aktive
Werkzeug).</p>
<ul>
<li><b>Auswählen</b>: Auswählen und Objekte bearbeiten.</li>
<li><b>Ändern</b>: Verschieben, Kopieren, Drehen, Skalieren, Spiegeln, Löschen, Reihe und Stutzen;
Ausrichten liegt unter dem Pfeil am rechten Ende der Gruppe.</li>
<li><b>Markierungen</b>: Rechteck (Pfeil: Wolke, Polygon, Maske), Kreis (Pfeil: Bogen), Linie (Pfeil:
Polylinie, Kurve, Stift), Pfeil, Textfeld (Pfeil: Legendenfeld), Stempel (Pfeil: Bild, Legende). Im
CAD-Modus tippen ihre Tastenkürzel mit einem Buchstaben in die Befehlszeile.</li>
<li><b>Messen</b>: Länge (Pfeil: Bemaßung, Polylinienlänge, Fläche, Winkel, Radius, Umfang,
Aussparung, Ähnliche suchen, Volumen, Zählung, Raum, Maßband kalibrieren), und darunter Objektfang,
Rasterfang und Seitenfang als Symbole (wie in der Statusleiste von AutoCAD; zeigen Sie auf eines,
um seinen Namen zu sehen).</li>
<li><b>Bearbeiten</b>: Inhalt löschen; In den Vordergrund (Pfeil: Eine Ebene nach vorne, Eine Ebene
nach hinten, In den Hintergrund); Linksbündig ausrichten (Pfeil: die anderen Ausrichtungen,
Horizontal verteilen und Vertikal verteilen); Text bearbeiten, das die bereits auf der Seite
stehenden Wörter ändert, und ein Klick auf eine leere Stelle schreibt neuen Text in die Seite.</li>
</ul>
<p class="tip">Einstellungen &gt; Maus &gt; Optionen für CAD &gt; <b>Registerkarte CAD anzeigen (Verschieben, Kopieren,
Drehen...)</b> blendet die Registerkarte aus oder ein.</p>
<h3 id="cad-line">Die Befehlszeile</h3>
<p class="where">Am unteren Fensterrand, im CAD-Modus</p>
<ol>
<li>Beginnen Sie einfach über der Zeichnung zu tippen; Sie müssen nicht zuerst in die Zeile klicken.</li>
<li>Drücken Sie <b>Enter</b>. Die Leertaste gibt ein Leerzeichen ein, wie in „ganze seite“.</li>
</ol>
<p>Sie funktioniert wie die von AutoCAD. Geben Sie den Kurznamen eines CAD-Befehls aus AutoCAD oder
den Anfang seines Namens ein (MOV, COP, ROT, TRI...):</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Eingabe</th><th>Befehl</th></tr>
<tr><td>M</td><td>Verschieben</td></tr>
<tr><td>CO oder CP</td><td>Kopieren</td></tr>
<tr><td>RO</td><td>Drehen</td></tr>
<tr><td>SC</td><td>Skalieren</td></tr>
<tr><td>MI</td><td>Spiegeln</td></tr>
<tr><td>E, ERASE oder DEL</td><td>Löschen</td></tr>
<tr><td>AL</td><td>Ausrichten</td></tr>
<tr><td>AR</td><td>Reihe</td></tr>
<tr><td>TR</td><td>Stutzen</td></tr>
</table>
<p><b>Jeden anderen Befehl</b> über seinen Namen, so wie die Befehlspalette (Strg+Umschalt+P) ihn
findet: „rechteck“, „wolke“, „ganze seite“, „speichern unter“...</p>
<ul>
<li>Ab dem zweiten Buchstaben erscheint über der Zeile eine Liste der Befehle, deren Name oder ein
Wort darin mit dem Eingegebenen beginnt („dreh“ listet Drehen, Seite nach links drehen und Seite
nach rechts drehen), mit den Kurznamen der CAD-Befehle sowie Menü und Tastenkürzel jedes Befehls.
Mit jedem weiteren Buchstaben wird sie kürzer.</li>
<li>Die CAD-Befehle stehen an erster Stelle; dann die Befehle, deren Name mit dem Eingegebenen
beginnt, vor denen, bei denen ein späteres Wort damit beginnt, die zuletzt ausgeführten zuerst.
Befehle, die gerade nicht verwendet werden können, werden nicht aufgeführt.</li>
<li>Wählen Sie einen mit der Maus aus oder mit Hoch und Runter und Enter.</li>
<li>Enter in einer leeren Zeile wiederholt den letzten Befehl.</li>
</ul>
<p><b>Nur ein eindeutiger Treffer wird ausgeführt</b>: der ganze Name des Befehls oder mindestens drei
Buchstaben, mit denen der Name (oder eines seiner Wörter) genau dieses einen Befehls beginnt und
keines anderen. Akzente und Großschreibung spielen keine Rolle. Alles andere führt nichts aus: Die
Statusleiste meldet <b>Unbekannter Befehl</b> (oder dass mehrere Befehle passen), und die Zeile
behält das Eingegebene, damit Sie es korrigieren oder einen Befehl in der Liste mit Hoch und Runter
und Enter wählen können. Eine Einstellung, die durch Eingabe ihres Namens umgeschaltet wird, meldet,
ob sie jetzt ein- oder ausgeschaltet ist.</p>
<p class="tip">Befehle, die das Fenster schließen oder etwas aus dem Dokument entfernen (Beenden,
Registerkarte schließen, Seiten löschen, Wasserzeichen entfernen...), werden nur ausgeführt, wenn sie
vollständig eingegeben werden, sodass ein versehentliches EX das Programm nie beendet.</p>
<h3 id="cad-values">Werte und Antworten eingeben</h3>
<p>Während ein Befehl läuft, sagt die Zeile, was als Nächstes zu tun ist, und nimmt Ihre Eingabe an:</p>
<ul>
<li>einen Winkel oder einen Skalierfaktor, dann Enter;</li>
<li>eine Auswahl: Die ersten Buchstaben des Namens einer Schaltfläche genügen (B für Beibehalten, L
für Löschen);</li>
<li>die Antwort auf eine Frage („Originale löschen?“ bei Spiegeln, „skalieren?“ bei Ausrichten):
<b>Ja</b> oder <b>Nein</b>, oder einfach J oder N, wie in AutoCAD; Enter allein bedeutet Nein.</li>
</ul>
<p>Esc löscht das Eingegebene; ist nichts eingegeben, bricht es den Befehl ab. Läuft kein Befehl,
verwirft Esc auch einen begonnenen Griff oder eine begonnene Form, andernfalls einen begonnenen
Rahmen und die Auswahl.</p>
<p>Die Zeile nimmt auch einen Wert an, wenn kein Befehl läuft:</p>
<ul>
<li>während ein Kreis gezeichnet wird (sein Mittelpunkt ist angeklickt): Geben Sie seinen Radius ein
und drücken Sie Enter;</li>
<li>während die Auswahl dem Zeiger folgt (durch einen Klick aufgenommen): Geben Sie ein, wie weit sie
verschoben wird.</li>
</ul>
<h3 id="cad-letters">Tastenkürzel mit einem Buchstaben im CAD-Modus</h3>
<p class="where">Einstellungen &gt; Maus &gt; Optionen für CAD</p>
<p>Im CAD-Modus tippen die Werkzeug-Tastenkürzel mit einem Buchstaben (V für Auswählen, H für
Hand...) stattdessen in die Befehlszeile, und die Werkzeuge sind nur einen Namen entfernt („hand“,
„auswählen“).</p>
<ul>
<li>Tastenkürzel mit Umschalt+Buchstabe (Umschalt+M Länge, Umschalt+A Fläche...) funktionieren
weiterhin, solange nichts eingegeben ist.</li>
<li>Tastenkürzel mit Strg und Alt (Strg+S, Strg+Z...) funktionieren wie immer.</li>
<li>Enter schließt weiterhin ein Polygon oder eine Fläche ab, die gerade gezeichnet wird, und
Leertaste und Enter füllen weiterhin das Formularfeld aus, zu dem Tab gewechselt ist.</li>
</ul>
<p>Um sie als Werkzeug-Tastenkürzel zu behalten, schalten Sie <b>Über der Zeichnung eingegebene
Buchstaben gehen an die Befehlszeile</b> aus; klicken Sie dann in die Befehlszeile, um einen Befehl
einzugeben.</p>
<h3 id="cad-17">Verschieben</h3>
<p class="where">CAD &gt; Verschieben; Registerkarte CAD &gt; Ändern; Befehlszeile: M</p>
<ol>
<li>Klicken Sie auf den Basispunkt.</li>
<li>Klicken Sie auf das Ziel, auf dieser oder einer anderen Seite.</li>
</ol>
<p>Auf einer anderen Seite wandert die Auswahl (Linien, Bilder und Text der Zeichnung und die
Markierungen dazu) dorthin, so weit vom dort angeklickten Punkt entfernt wie zuvor vom Basispunkt,
bezogen auf die Seiten, wie sie angezeigt werden (auch auf eine anders gedrehte Seite). Die Umrisse
folgen dem Zeiger auf die andere Seite, und Klicks dort fangen an den Linien dieser Seite. Ein
Strg+Z bringt sie auf ihre Seite zurück.</p>
<h3 id="cad-18">Kopieren</h3>
<p class="where">CAD &gt; Kopieren; Registerkarte CAD &gt; Ändern; Befehlszeile: CO oder CP</p>
<ol>
<li>Klicken Sie auf den Basispunkt.</li>
<li>Klicken Sie auf das Ziel jeder Kopie, so viele Sie möchten, auf dieser oder anderen Seiten (wie
bei Verschieben).</li>
<li>Drücken Sie Enter oder Esc, oder klicken Sie auf <b>Fertig</b>, um abzuschließen.</li>
</ol>
<h3 id="cad-19">Drehen</h3>
<p class="where">CAD &gt; Drehen; Registerkarte CAD &gt; Ändern; Befehlszeile: RO</p>
<ol>
<li>Klicken Sie auf den Basispunkt.</li>
<li>Geben Sie den Winkel in Grad ein und drücken Sie Enter, oder klicken Sie auf einen Punkt: Die
Auswahl dreht sich so, dass „Osten“ dorthin zeigt.</li>
</ol>
<p>Winkel verlaufen gegen den Uhrzeigersinn; -90 dreht im Uhrzeigersinn.</p>
<h3 id="cad-20">Skalieren</h3>
<p class="where">CAD &gt; Skalieren; Registerkarte CAD &gt; Ändern; Befehlszeile: SC</p>
<ol>
<li>Klicken Sie auf den Basispunkt.</li>
<li>Geben Sie den Faktor ein und drücken Sie Enter, oder klicken Sie auf einen Punkt in einer
bekannten Länge und dann auf den Punkt in der Länge, die daraus werden soll.</li>
</ol>
<p>2 ist doppelt so groß, 0.5 halb so groß; der Faktor reicht von 0.001 bis 1000.</p>
<h3 id="cad-21">Spiegeln</h3>
<p class="where">CAD &gt; Spiegeln; Registerkarte CAD &gt; Ändern; Befehlszeile: MI</p>
<ol>
<li>Klicken Sie auf zwei Punkte der Spiegelachse.</li>
<li>Wählen Sie <b>Beibehalten</b> (eine gespiegelte Kopie; geben Sie N oder Nein ein oder drücken Sie
Enter) oder <b>Löschen</b> (die Originale werden ersetzt; geben Sie J oder Ja ein).</li>
</ol>
<h3 id="cad-22">Löschen</h3>
<p class="where">CAD &gt; Löschen; Registerkarte CAD &gt; Ändern; Befehlszeile: E, ERASE oder DEL</p>
<p>Löscht die Auswahl.</p>
<h3 id="cad-23">Ausrichten</h3>
<p class="where">CAD &gt; Ausrichten; Registerkarte CAD &gt; Ändern, unter dem Pfeil; Befehlszeile: AL</p>
<ol>
<li>Klicken Sie auf einen Punkt der Auswahl, dann auf sein Ziel.</li>
<li>Klicken Sie auf einen zweiten Punkt, dann auf sein Ziel.</li>
<li>Wählen Sie <b>Skalieren</b> (damit auch die zweiten Punkte übereinstimmen; J oder Ja) oder
<b>Nicht skalieren</b> (N, Nein oder Enter).</li>
</ol>
<h3 id="cad-24">Reihe</h3>
<p class="where">CAD &gt; Reihe; Registerkarte CAD &gt; Ändern; Befehlszeile: AR</p>
<ol>
<li>Wählen Sie die Zeilen und Spalten (jeweils bis zu 50).</li>
<li>Klicken Sie auf den Basispunkt.</li>
<li>Klicken Sie auf das Ziel der Kopie in der nächsten Spalte (bei mehr als einer Spalte) und auf
das Ziel der Kopie in der nächsten Zeile (bei mehr als einer Zeile). Auch die Richtung zählt.</li>
</ol>
<p>Eine Reihe, die mehr als 20.000 Objekte erzeugen würde, fragt zuerst nach (eine Gruppe zählt
jedes Objekt, das sie zeichnet), ebenso eine, die mehr als 1.000 Markierungen erzeugen würde.</p>
<p>Eine große Reihe (mehr als 20 Kopien einer großen Auswahl) wird so erzeugt, wie CAD-Programme
Blöcke erzeugen: Die Auswahl kommt einmal als Zeichnungsgruppe in die Datei, und jede Kopie platziert
diese Gruppe, sodass es schnell geht und die Datei klein bleibt. Unter Objekte bearbeiten ist jede
solche Kopie eine Gruppe; Gruppierung aufheben zerlegt sie. Das geschieht nur bei einfachen Linien,
Formen und Bildern, die alle unter demselben Beschneidungspfad und in derselben Ebene liegen, wo es
genau wie das Kopieren jedes einzelnen Objekts aussieht; alles andere (Gruppen, Objekte in
verschiedenen Ebenen) wird Objekt für Objekt kopiert, was länger dauert.</p>
<p>Kopien einer solchen Auswahl (Kopieren, die Kopie von Spiegeln und Reihen jeder Größe) werden
zusammen über den Originalen gezeichnet, so wie CAD-Programme neue Objekte zeichnen; eine Auswahl,
die über verschiedene Ebenen oder Beschneidungspfade verteilt ist, behält jede Kopie direkt über
ihrem Original.</p>
<h3 id="cad-25">Stutzen</h3>
<p class="where">CAD &gt; Stutzen; Registerkarte CAD &gt; Ändern; Befehlszeile: TR</p>
<ol>
<li>Wählen Sie die <b>Schnittkanten</b>, wie in AutoCAD: die vor TR ausgewählten Linien oder die,
die Sie auf Nachfrage auswählen, dann Enter (Enter ohne Auswahl: jede Linie schneidet).</li>
<li>Klicken Sie auf den Teil einer Linie, der entfernt werden soll: Er reicht bis zu den nächsten
Schnittkanten, die die Linie auf beiden Seiten kreuzen (oder bis zu ihrem Ende, wenn auf dieser
Seite keine kreuzt).</li>
<li>Klicken Sie wieder und wieder; Enter, Esc oder <b>Fertig</b> beendet den Befehl.</li>
</ol>
<ul>
<li>Sind keine Schnittkanten gewählt, verschwindet eine Linie, die keine andere kreuzt, ganz; sind
Schnittkanten gewählt, bleibt eine Linie, die keine davon kreuzt, erhalten (das wird gemeldet).</li>
<li>Der Klick erfasst die nächstgelegene Linie und wird nicht gefangen; ein Klick genau dort, wo sich
Linien kreuzen, wird stattdessen gemeldet (klicken Sie etwas daneben).</li>
<li>Jedes Stutzen ist ein Strg+Z.</li>
</ul>
<p><b>Was gestutzt wird:</b></p>
<ul>
<li>Die eigenen Linien und Kurven der Zeichnung: Eine gestutzte Kurve bleibt eine Kurve, genau dort
geschnitten, wo die Linien sie kreuzen.</li>
<li>Linien, die eine Zeichnung als dünne gefüllte Balken darstellt (wie manche CAD-Programme jede Linie
schreiben): Die verbleibenden Teile sind Balken, so dick wie zuvor.</li>
<li>Markierungen vom Typ Linie, Pfeil, Polylinie, Stift, Bogen und Kurve: Was von einem Bogen übrig
bleibt, ist ein Bogen desselben Kreises, von einer Kurve (einer gebogenen Linie) dieselbe Kurve, und
ein Pfeil behält seine Spitze an dem Teil an seiner Spitze (die anderen Teile werden einfache
Linien).</li>
<li>Kreise und Ellipsen, dort wo Linien sie kreuzen: Was von einem Kreis übrig bleibt, ist ein Bogen,
von einer Ellipse eine Polylinie entlang der Ellipse. Kreuzen sie weniger als zwei Linien,
verschwinden sie ganz, wie in AutoCAD.</li>
</ul>
<p><b>Rechtecke, Polygone und Wolken</b> werden ebenfalls gestutzt, und ihre eigenen Ecken schneiden
ebenso wie die Linien, die sie kreuzen. Ein Klick auf eine Seite eines einzeln stehenden Rechtecks
oder einer Wolke entfernt diese Seite von Ecke zu Ecke, ein weiterer Klick eine weitere. Was übrig
bleibt, ist eine offene Markierung, die an der Lücke beginnt und endet: Ein Rechteck oder Polygon
wird zu einer Polylinie (gleiche Farbe, Breite und Deckkraft; ihre Ecken schneiden weiterhin), und
eine Wolke bleibt eine Wolke, deren verbleibende Seiten genauso aussehen wie zuvor (sie lässt sich
wie jede Markierung verschieben, drehen, spiegeln, neu formatieren und stutzen; andere PDF-Reader
zeigen sie wie gezeichnet). Eine Wolkenellipse wird nur dort geschnitten, wo Linien sie kreuzen. Ein
Klick genau auf eine Ecke wird stattdessen gemeldet (klicken Sie auf die Seite, etwas von der Ecke
entfernt).</p>
<p class="tip">Gefüllte Formen (auch eine Maske, aber nicht die oben genannten dünnen Balken) und
Bilder werden nicht gestutzt.</p>
<h3 id="cad-big">Große Zeichnungen</h3>
<p>Bei einer großen Zeichnung liest der CAD-Modus die Linien der Seite im Hintergrund, während Sie
nichts tun, nach und nach, sodass das Fenster immer reagiert und der erste Rahmen, das erste Lasso
oder der erste Befehl sofort beginnt. Während ein Befehl arbeitet, zeigt der Zeiger einen
Wartecursor.</p>
<h3 id="cad-limits">Was die Befehle nicht tun</h3>
<ul>
<li>Der eigene Text der Zeichnung wird verschoben (Verschieben) und kopiert (Kopieren, Reihe: als
Seitentext, jedes Wort in seinem eigenen Format, so wie Objekte bearbeiten ihn kopiert), aber Drehen,
Skalieren oder Spiegeln lässt ihn, wo er ist, und meldet das (Text bearbeiten ändert ihn).</li>
<li>Der eigene Text der Seite kann nicht über den Seitenrand hinaus, ihre Bilder und Formen nicht
ganz von der Seite herunter (Markierungen schon).</li>
<li>Hervorhebungen und andere Textmarkierungen bleiben auf ihren Wörtern, daher werden sie nur
verschoben und kopiert.</li>
<li>Ein gespiegeltes Bild oder ein gespiegelter Stempel bleibt seitenrichtig lesbar.</li>
<li>Textfelder drehen sich in Vierteldrehungen.</li>
</ul>


<h2 id="select">Markierungen auswählen und bearbeiten</h2>
<p class="intro">Wählen Sie Markierungen aus, um sie zu verschieben, in der Größe zu ändern, neu zu
formatieren oder zu löschen, und markieren Sie Text, um ihn zu kopieren. Das Werkzeug Hand dient nur
zum Ansehen.</p>
<h3 id="select-0">Werkzeug Auswählen (V)</h3>
<p class="shortcut">V</p>
<p class="where">Werkzeuge &gt; Auswählen; Registerkarte CAD &gt; Auswählen</p>
<ol>
<li>Wählen Sie <b>Auswählen</b>.</li>
<li>Klicken Sie auf eine Markierung, um sie auszuwählen.</li>
<li>Ziehen Sie sie, um sie zu verschieben, ziehen Sie einen quadratischen Anfasser, um ihre Größe zu
ändern, oder ändern Sie ihr Aussehen im Bereich Eigenschaften.</li>
</ol>
<p>Ziehen Sie über Text, um ihn zu markieren, auch über den Zwischenraum zwischen Seiten hinweg: Er
bleibt hervorgehoben (siehe <a href="#clipboard">Kopieren, Ausschneiden und Einfügen</a>).</p>
<p>Sein Zeiger ist der Pfeil, und über Text, den Ziehen markiert, der Textcursor. Im CAD-Mausmodus
bleibt der Zeiger das Kreuz oder der Pfeil: Dort erscheint der Textcursor nur bei den Werkzeugen, die
mit Text arbeiten (Text bearbeiten, Hervorheben und die anderen Textmarkierungen, Schwärzen), und in
dem Feld, in das Sie tippen.</p>
<p>Im Mausmodus <b>CAD</b> funktioniert Auswählen stattdessen wie in AutoCAD: blaue Fenster- und
grüne Kreuzen-Rahmen, ein Lasso, Klicks, die zur Auswahl hinzufügen, Umschalt zum Herausnehmen, Esc
zum Aufheben, und Ziehen verschiebt nichts (siehe <a href="#cad">CAD-Modus</a>).</p>
<h3 id="select-tools">Mit einem Zeichenwerkzeug auswählen</h3>
<p>Ist ein Zeichenwerkzeug aktiv (Rechteck, Linie, Legendenfeld...), wählt ein Klick auf eine
vorhandene Markierung diese ebenfalls aus, sodass Sie nicht zum Pfeil zurückwechseln müssen. Zwei
Ausnahmen:</p>
<ul>
<li>im CAD-Modus, wo ein Zeichenwerkzeug immer zeichnet;</li>
<li>beim Stift, der immer zeichnet: Handschrift kreuzt ihre eigenen Striche. Nehmen Sie einen Strich
mit Auswählen auf.</li>
</ul>
<h3 id="select-hand">Das Werkzeug Hand</h3>
<p class="shortcut">H</p>
<p class="where">Werkzeuge &gt; Hand; das eigene Werkzeug des Mausmodus Hand</p>
<p>Das <b>Werkzeug Hand</b> wählt nicht aus: Es dient nur zum Ansehen, wie ein Reader.</p>
<ul>
<li>Sein Zeiger ist immer eine Hand: die geschlossene Hand, während sie die Seite verschiebt, eine
zeigende Hand über einem Link.</li>
<li>Ziehen an beliebiger Stelle verschiebt die Seite. Es markiert nie Text, Markierungen oder
Objekte.</li>
<li>Ein Doppelklick bearbeitet nichts (eine an die Seite angehängte Datei wird geöffnet).</li>
<li>Sein Kontextmenü enthält Zurück, Vorwärts, Kopieren (was bereits ausgewählt ist) und Auswählen.</li>
<li>Ein Klick auf einen Link folgt ihm, auch auf einer Markierung, die auf einem eigenen Link des PDFs
liegt (eine Hervorhebung auf einem Inhaltsverzeichniseintrag). Ein Klick auf ein Formularfeld füllt
es aus.</li>
</ul>
<p>Im Mausmodus Standard gibt es keine Hand: Wer sie wählt, erhält Auswählen.</p>
<p class="tip">Eine Markierung, die zu einem Link gemacht wurde, öffnet ihren Link bei Strg+Klick mit
jedem anderen Werkzeug (ein einfacher Klick mit Auswählen wählt sie aus). Eine Markierung auf einem
Link, den das PDF bereits enthielt, wird mit Auswählen ausgewählt: Klicken Sie neben der Markierung
auf den Link, um ihn zu öffnen.</p>
<h3 id="select-2">Umrisse und Füllungen</h3>
<p>Ein Rechteck, eine Ellipse, eine Wolke, ein Polygon oder eine Flächenmessung ohne Füllung wird an
ihrem Umriss erfasst (innerhalb weniger Pixel bei jedem Zoom, oder bei einer Fläche an ihrer
Beschriftung), wie in Bluebeam. Eine gefüllte Form wird an jeder Stelle im Inneren erfasst.</p>
<p class="tip">Mit einem Zeichen- oder Messwerkzeug zeichnet daher ein Druck in einen Raum, der mit
einer Fläche oder einer Wolke umrandet ist, dort (eine Länge quer durch den Raum, eine Zählung, eine
weitere Wolke), statt den Umriss zu verschieben.</p>
<h3 id="select-3">Mehrere Markierungen</h3>
<ol>
<li>Klicken Sie mit Strg+Klick auf jede einzelne, oder ziehen Sie mit dem Werkzeug Auswählen einen
Rahmen von einer leeren Stelle aus (Strg+Ziehen zeichnet immer einen Auswahlrahmen).</li>
<li>Ziehen Sie eine beliebige ausgewählte Markierung, um alle zu verschieben. Entf entfernt alle, und
Änderungen unter Eigenschaften gelten für alle.</li>
</ol>
<p>Strg+Klick auf eine Markierung, die zu einem Link gemacht wurde, öffnet den Link: Ziehen Sie
stattdessen einen Rahmen um diese Markierung.</p>
<p><b>Über mehrere Seiten:</b> Was auf einer Seite ausgewählt ist, bleibt ausgewählt (blau
gestrichelt umrandet), während Sie auf einer anderen Seite weitere Elemente zur Auswahl hinzufügen.</p>
<ul>
<li>Löschen löscht alles in einem Schritt (ein Rückgängig stellt alles wieder her).</li>
<li>Die anderen Befehle (Verschieben, die Pfeiltasten, Kopieren, Eigenschaften...) wirken auf das, was
auf der aktuellen Seite ausgewählt ist.</li>
<li>Ein einfacher Klick beginnt von vorn.</li>
</ul>
<h3 id="select-4">Löschen</h3>
<p class="shortcut">Entf, Rücktaste</p>
<p>Drücken Sie Entf oder die Rücktaste, wählen Sie <b>Bearbeiten &gt; Ausgewählte Anmerkung löschen</b>,
oder klicken Sie mit der rechten Maustaste auf die Markierung &gt; <b>Löschen</b>.</p>
<ul>
<li>Das Löschen einer Markierung mit Antworten fragt zuerst nach und nimmt ihre Antworten und Status
mit (ein Strg+Z stellt alle wieder her).</li>
<li>Wenn Sie mit der rechten Maustaste auf markierten, hervorgehobenen Text klicken, bietet das Menü
<b>Hervorhebung löschen</b> an.</li>
<li>Klicken Sie in der Markierungsliste (F7) mit der rechten Maustaste auf eine Zeile und wählen Sie
<b>Löschen</b>, oder drücken Sie Entf.</li>
</ul>
<h3 id="select-text">Den Text eines Kommentars bearbeiten</h3>
<p>Doppelklicken Sie auf die Markierung, oder klicken Sie mit der rechten Maustaste darauf &gt;
<b>Text bearbeiten...</b>. Doppelklicken Sie in der Markierungsliste (F7) auf eine Zeile, um ihren
Text zu bearbeiten, oder klicken Sie mit der rechten Maustaste auf die Zeile &gt; <b>Text
bearbeiten...</b> (wenn ihr Text bearbeitet werden kann).</p>
<p>Messungen, Stempel, Legenden und Signaturplatzhalter zeigen Text, der sich aus dem ergibt, was sie
sind, daher bieten sie Text bearbeiten nicht an: Fügen Sie eine Notiz oder ein Textfeld hinzu, um sie
zu kommentieren.</p>
<p class="tip">Doppelklicken Sie auf einen Ausfüllstempel, um seine Werte zu ändern.</p>
<h3 id="select-5">Mit den Pfeiltasten verschieben</h3>
<p>Sind Markierungen ausgewählt (oder mit Objekte bearbeiten ausgewählte Bilder und Formen),
verschiebt jeder Druck auf eine Pfeiltaste sie:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasten</th><th>Verschiebt die Auswahl um</th></tr>
<tr><td>Pfeiltaste</td><td>1 pt</td></tr>
<tr><td>Umschalt+Pfeiltaste</td><td>10 pt</td></tr>
<tr><td>Strg+Pfeiltaste</td><td>0.1 pt, für Feinanpassungen</td></tr>
</table>
<ul>
<li>Eine Folge von Tastendrücken ist ein Strg+Z.</li>
<li>An Text gebundene Markierungen (Hervorhebungen, Unterstreichungen, Durchstreichungen) bleiben
bei ihrem Text.</li>
<li>Ist nichts ausgewählt, blättern Links und Rechts wie gewohnt um.</li>
</ul>
<h3 id="select-6">Esc</h3>
<p class="shortcut">Esc</p>
<p>Esc hebt die Auswahl auf. Ist nichts ausgewählt, legt es das gewählte Werkzeug ab (einen Stempel,
eine Form, eine Messung, Zuschneiden...) und kehrt zu Ihrem Standardwerkzeug zurück:</p>
<ul>
<li>zur Hand im Mausmodus Hand;</li>
<li>zu Auswählen im Modus Standard;</li>
<li>zu Objekte bearbeiten im CAD-Modus.</li>
</ul>
<p>Das funktioniert auch direkt nachdem ein Dialogfeld oder ein Klick auf eine Symbolleiste den
Tastaturfokus übernommen hat.</p>


<h2 id="clipboard">Kopieren, Ausschneiden und Einfügen</h2>
<p class="intro">Text, Markierungen, den eigenen Text der Seite, Bilder und Formen sowie ganze Seiten kopieren, ausschneiden und
einfügen, im selben Dokument oder in ein anderes geöffnetes.</p>
<h3 id="clipboard-keys">Die Tasten</h3>
<p class="where">Menü Bearbeiten; das Kontextmenü</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasten</th><th>Befehl</th></tr>
<tr><td>Strg+C</td><td><b>Bearbeiten &gt; Kopieren</b></td></tr>
<tr><td>Strg+X</td><td><b>Bearbeiten &gt; Ausschneiden</b></td></tr>
<tr><td>Strg+V</td><td><b>Bearbeiten &gt; Einfügen</b>, dort, wo der Mauszeiger steht</td></tr>
<tr><td>Strg+D</td><td><b>Bearbeiten &gt; Duplizieren</b></td></tr>
<tr><td>Strg+A</td><td><b>Bearbeiten &gt; Gesamten Text auswählen</b></td></tr>
</table>
<p>Sie wirken auf das Ausgewählte: Text, Markierungen, den eigenen Text und die Zeichnung der Seite oder Seiten, wenn
in die Seitenliste geklickt wurde.</p>
<h3 id="clipboard-0">Text</h3>
<ol>
<li>Ziehen Sie mit dem Werkzeug Auswählen über den Text. Die Auswahl bleibt hervorgehoben. Das Ziehen kann
den Abstand zwischen Seiten überqueren, und die Seiten dazwischen werden einbezogen.</li>
<li>Wählen Sie <b>Kopieren</b> (Strg+C) oder <b>Ausschneiden</b> (Strg+X).</li>
</ol>
<ul>
<li>Ein <b>Doppelklick</b> auf ein Wort wählt es aus, ein <b>dritter Klick</b> wählt seine ganze
Zeile aus.</li>
<li><b>Gesamten Text auswählen</b> (Strg+A) wählt den gesamten Text der Seite aus.</li>
<li>Esc oder ein Klick an eine andere Stelle hebt die Auswahl auf.</li>
</ul>
<p>Kopieren legt den Text in die Zwischenablage, mit einer Leerzeile zwischen den Seiten. Ausschneiden entfernt diese
Buchstaben außerdem von der Seite (Rückgängig holt sie zurück); die Zeilen darüber und darunter behalten ihre, auch in
eng gesetztem Text.</p>
<p class="tip">Auf einer Seite mit noch nicht angewendeten Schwärzungsmarkierungen lässt Ausschneiden den Text, wo
er ist (Ausschneiden würde die Markierungen anwenden): Wenden Sie sie zuerst an oder entfernen Sie sie.</p>
<h3 id="clipboard-1">Kontextmenü</h3>
<p>Ein Rechtsklick auf die Seite bietet <b>Ausschneiden</b>, <b>Kopieren</b>, <b>Einfügen</b>, <b>Löschen</b> (für ausgewählte
Markierungen) und <b>Gesamten Text auswählen</b>. Ein Rechtsklick auf eine Markierung wählt sie zuerst aus.</p>
<p>Ist Text ausgewählt, bietet es außerdem <b>Hervorheben</b>, <b>Unterstreichen</b>, <b>Durchstreichen</b>,
<b>Text kommentieren...</b> und <b>Zum Schwärzen markieren</b> für diesen Text.</p>
<h3 id="clipboard-2">Markierungen</h3>
<ol>
<li>Wählen Sie eine oder mehrere Markierungen aus.</li>
<li>Wählen Sie <b>Kopieren</b> oder <b>Ausschneiden</b>.</li>
<li>Zeigen Sie auf die Stelle, an die sie sollen, auf einer beliebigen Seite oder in einem anderen geöffneten Dokument, und wählen Sie <b>Einfügen</b>
(Strg+V).</li>
</ol>
<ul>
<li>Auf einer anders ausgerichteten Seite (einer gedrehten Seite) eingefügt, werden sie so gedreht, dass sie aussehen wie
dort, wo Sie sie kopiert haben; ein Textfeld bleibt aufrecht lesbar.</li>
<li>Eine ausgeschnittene und eingefügte Markierung behält ihre Antworten und Überprüfungsstatus (mit ihren Autoren
und Datumsangaben); eine Kopie wird ohne sie eingefügt.</li>
</ul>
<h3 id="clipboard-3">Duplizieren</h3>
<p class="shortcut">Strg+D</p>
<p class="where">Bearbeiten &gt; Duplizieren</p>
<p>Kopien der ausgewählten Markierungen erscheinen leicht versetzt und ausgewählt, sodass Sie sie an ihren
Platz ziehen können.</p>
<ul>
<li>In der Seitenliste dupliziert Strg+D die ausgewählten Seiten.</li>
<li>Mit dem Werkzeug Objekte bearbeiten dupliziert es den ausgewählten Text, die Bilder und Formen der
Seite.</li>
</ul>
<h3 id="clipboard-4">Der eigene Text der Seite</h3>
<p class="where">Werkzeug Objekte bearbeiten oder Text bearbeiten</p>
<ol>
<li>Wählen Sie Text aus (ein Klick).</li>
<li>Wählen Sie <b>Kopieren</b> (Strg+C), <b>Ausschneiden</b> (Strg+X) oder <b>Duplizieren</b> (Strg+D), über die Tasten,
das Menü Bearbeiten oder das Kontextmenü.</li>
<li>Zeigen Sie auf die Stelle, an die er soll, auf einer beliebigen Seite oder in einem anderen geöffneten Dokument, und wählen Sie <b>Einfügen</b>
(Strg+V).</li>
</ol>
<p>Einfügen schreibt ihn so in die Seite, wie mit Text bearbeiten eingegebener neuer Text: mit seiner Schriftart (mit ihm
eingebettet, sodass er auch dort gleich aussieht, wo das andere Dokument sie nicht hat), Größe, Farbe, fett,
kursiv, unterstrichen und durchgestrichen, der Breite, auf die er umbricht, und seinen Zeilenumbrüchen. Jedes
eingefügte Stück ist dann ein Block für Text bearbeiten (siehe
<a href="#edittext-2">Hinzugefügten Text bearbeiten</a>).</p>
<ul>
<li>Andere Programme erhalten die reinen Wörter.</li>
<li>Text des PDFs, der nicht hier hinzugefügt wurde, wird ebenfalls kopiert: Fließtext bricht weiterhin auf seine
Breite um, andere Zeilen behalten ihre Zeilenumbrüche, linksbündig.</li>
<li>Strg+Z macht ein Einfügen, Ausschneiden oder Duplizieren in einem Schritt rückgängig.</li>
</ul>
<h3 id="clipboard-5">Die eigenen Bilder und Formen der Seite</h3>
<p class="where">Werkzeug Objekte bearbeiten oder die Auswahl im CAD-Mausmodus</p>
<ol>
<li>Wählen Sie sie aus, wenn Sie möchten, auch zusammen mit Text.</li>
<li>Wählen Sie <b>Kopieren</b> (Strg+C) oder <b>Ausschneiden</b> (Strg+X).</li>
<li>Zeigen Sie auf die Stelle, an die sie sollen, und wählen Sie <b>Einfügen</b> (Strg+V): Ihre linke obere Ecke kommt dorthin, auf einer beliebigen
Seite, einer anders ausgerichteten Seite oder in einem anderen geöffneten Dokument.</li>
</ol>
<p>Sie sehen genau so aus wie vorher: Farben, Linienbreiten und Strichelungen, Transparenz, Bilder mit
ihren Transparenzmasken, Muster und eine Beschneidungskontur, die zu ihnen gehört (ein Bildstreifen
in seinem eigenen Fenster, wie „Print to PDF“ sie schreibt) oder unter der sie gezeichnet wurden.</p>
<p>Sie sind wieder eigener Inhalt der Seite, sodass Objekte bearbeiten sie wie zuvor auswählt, verschiebt, kopiert und
löscht (eine Gruppe bleibt eine Gruppe).</p>
<ul>
<li>Im selben Dokument wird ein Bild nur einmal gespeichert, wie oft es auch eingefügt wird, und eingefügter
Inhalt bleibt auf seiner Ebene.</li>
<li>In einem anderen Dokument wird jedes Bild einmal hineinkopiert (erneutes Einfügen verwendet es wieder), und der
Inhalt liegt dort auf keiner Ebene (das andere Dokument hat diese Ebene nicht: Legen Sie ihn bei Bedarf mit dem
Bereich Ebenen auf eine).</li>
<li>Im CAD-Modus kommen die mit ihnen ausgewählten Markierungen ebenfalls mit.</li>
<li>Andere Programme erhalten ein Bild des Kopierten (nicht bei einer großen Zeichnung, das würde zu
lange dauern).</li>
<li>Strg+Z macht ein Einfügen oder Ausschneiden in einem Schritt rückgängig.</li>
</ul>
<h3 id="clipboard-6">Bilder und Text aus anderen Programmen</h3>
<p><b>Einfügen</b> (Strg+V) setzt ein kopiertes Bild (etwa einen Screenshot) als Bildmarkierung oder kopierten
Text als Textfeld dort ein, wo der Mauszeiger steht.</p>
<p>Mit dem Werkzeug Objekte bearbeiten kommt kopierter Text stattdessen in die Seite selbst, in der Schriftart,
Größe und Farbe, die Text bearbeiten für neuen Text verwendet.</p>
<h3 id="clipboard-7">Farben der eigenen Zeichnung und des eigenen Textes der Seite</h3>
<p class="where">Werkzeug Objekte bearbeiten oder die Auswahl im CAD-Mausmodus; Rechtsklick</p>
<ol>
<li>Wählen Sie Formen oder Text aus.</li>
<li>Klicken Sie mit der rechten Maustaste, und wählen Sie <b>Linienfarbe...</b> (die Kontur der ausgewählten Formen), <b>Füllfarbe...</b>
(das Innere gefüllter Formen) oder <b>Textfarbe...</b> (den ausgewählten Text, wobei jedes Wort
seine Schriftart, Größe, Fett- und Kursivschrift behält).</li>
</ol>
<ul>
<li>Jeder Befehl ist ein Schritt für alles Ausgewählte (Strg+Z macht ihn rückgängig), und die Auswahl bleibt erhalten.</li>
<li>Ein Befehl ist abgeblendet, wenn nichts Ausgewähltes ihn hat (Füllfarbe bei Linien ohne Füllung, Textfarbe
ohne Text).</li>
<li>Die zuletzt gewählte Farbe wird jeweils zuerst angeboten.</li>
<li>Bilder und Gruppen behalten ihre Farben (wählen Sie zuerst Gruppierung aufheben, um die Formen einer Gruppe zu färben).</li>
</ul>
<p class="tip">Um nur einige Wörter einer Zeile zu färben, verwenden Sie Text bearbeiten und die Textfarbe in den Eigenschaften.</p>
<h3 id="clipboard-8">Seiten</h3>
<p class="where">Menü Seiten; Rechtsklick auf eine ausgewählte Seite in der Seitenliste</p>
<ol>
<li>Entsperren Sie die Seitenliste (Schlossschaltfläche über den Miniaturen).</li>
<li>Wählen Sie Miniaturen aus: Strg+Klick fügt eine Seite hinzu oder entfernt sie, Umschalt+Klick wählt eine Folge von
Seiten aus.</li>
<li>Klicken Sie mit der rechten Maustaste auf eine der ausgewählten Seiten (die ganze Auswahl bleibt ausgewählt), oder verwenden Sie das Menü
Seiten: <b>Seiten kopieren</b>, <b>Seiten ausschneiden</b>, <b>Seiten nach Auswahl einfügen</b>, <b>Seiten
duplizieren</b> und <b>Seiten löschen</b>.</li>
</ol>
<p>Wenn in die Seitenliste geklickt wurde, wirken Strg+C, Strg+X, Strg+V und Strg+A auf Seiten, und Entf (oder
Rücktaste) löscht die ausgewählten Seiten nach einer Rückfrage. Seiten lassen sich auch in ein anderes geöffnetes
Dokument einfügen.</p>
<p>Links auf kopierten Seiten kommen mit: Ein Link zu einer anderen kopierten Seite führt zu deren Kopie, und ein Link
zu einer nicht kopierten Seite funktioniert weiterhin bei einem Duplikat oder beim Einfügen in dasselbe Dokument (in einem anderen
Dokument entfällt er).</p>


<h2 id="markup">Textmarkierungen und Kommentare</h2>
<p class="intro">Markieren Sie den Text einer Seite, und hinterlassen Sie Kommentare. Es sind Markierungen: Jeder kann sie in jedem PDF-Viewer
sehen, verschieben oder beantworten, bis sie in die Seite reduziert werden.</p>
<p align="center"><img src="kz:page/markup"><br><span class="cap">Hervorheben, Unterstreichen, Durchstreichen,
eine Notiz und ein Legendenfeld</span></p>
<h3 id="markup-highlight">Hervorheben, Unterstreichen und Durchstreichen</h3>
<p class="shortcut">Strg+Umschalt+H, Strg+Umschalt+U, Strg+Umschalt+X</p>
<p class="where">Registerkarte Start, Gruppe Text markieren; Registerkarte Markieren; Werkzeuge &gt; Markierungen</p>
<ol>
<li>Wählen Sie <b>Hervorheben</b>, <b>Unterstreichen</b> oder <b>Durchstreichen</b>.</li>
<li>Ziehen Sie über den Text. Die Auswahl erfolgt Buchstabe für Buchstabe.</li>
</ol>
<p align="center"><img src="kz:ribbon/Home/Mark up text"></p>
<p class="tip">Auf der Registerkarte Start teilen sich Hervorheben, Flächenhervorhebung, Unterstreichen und Durchstreichen eine Schaltfläche:
Das zuletzt verwendete Werkzeug steht darauf, die anderen liegen unter ihrem Pfeil.</p>
<h3 id="markup-area">Flächenhervorhebung</h3>
<p class="where">Unter dem Pfeil von Hervorheben auf den Registerkarten Start und Markieren; Werkzeuge &gt; Markierungen</p>
<ol>
<li>Wählen Sie <b>Flächenhervorhebung</b>.</li>
<li>Ziehen Sie ein Rechteck über das, was hervorgehoben werden soll: eine gescannte Seite, eine Zeichnung, eine Tabelle, ein Bild.</li>
</ol>
<p>Ihre Farbe wird mit dem Darunterliegenden gemischt wie die Tinte eines Textmarkers, sodass schwarzer Text darin
schwarz bleibt. Es ist ein Rechteck ohne Rahmen: Verschieben Sie es, ändern Sie seine Größe, und ändern Sie Farbe oder Deckkraft in
den Eigenschaften.</p>
<h3 id="markup-comment">Kommentar</h3>
<p class="shortcut">C</p>
<ol>
<li>Wählen Sie <b>Kommentar</b>.</li>
<li>Wählen Sie den Text aus.</li>
<li>Geben Sie Ihren Kommentar ein.</li>
</ol>
<p>Der Text wird markiert (hervorgehoben, unterstrichen, durchgestrichen oder mit Wellenlinie: wählbar in den Eigenschaften), und der
Kommentar erscheint in einem Feld daneben.</p>
<p class="tip">Blenden Sie die Felder mit Ansicht &gt; Kommentarfelder anzeigen aus.</p>
<h3 id="markup-note">Notiz</h3>
<p class="shortcut">N</p>
<ol>
<li>Wählen Sie <b>Notiz</b>.</li>
<li>Klicken Sie auf die gewünschte Stelle, und geben Sie den Text ein.</li>
</ol>
<p class="tip">Kommentar und Notiz teilen sich auf den Registerkarten Start und Markieren eine Schaltfläche: Das zuletzt
verwendete Werkzeug steht darauf, das andere liegt unter ihrem Pfeil.</p>
<h3 id="markup-textbox">Textfeld</h3>
<p class="shortcut">T</p>
<ol>
<li>Wählen Sie <b>Textfeld</b>.</li>
<li>Ziehen Sie ein Feld auf, oder klicken Sie.</li>
<li>Geben Sie den Text ein. Strg+Enter beendet die Eingabe.</li>
</ol>
<p>Ein Textfeld ist ein Kommentar (eine Markierung): Andere können es in jedem PDF-Viewer verschieben, bearbeiten oder löschen, bis
es reduziert wird. Seine Schriftart kann Helvetica, Times oder Courier sein (Eigenschaften &gt; Schriftart): Das sind die
Schriften, die jeder PDF-Viewer hat, sodass der Kommentar überall gleich aussieht. Zeichen, die diese Schriften nicht
haben (Chinesisch, Japanisch, Koreanisch, Arabisch, Griechisch, Russisch...), stammen aus in die App integrierten Schriften,
jedes einzelne davon.</p>
<p>Jeder Absatz übernimmt seine Richtung aus seinem eigenen Text: Ein Absatz auf Arabisch, Persisch oder Hebräisch läuft
von rechts nach links und wird rechtsbündig ausgerichtet, auch in dem Fenster, in dem Sie ihn eingeben.</p>
<p><b>Zeilenabstand</b> in den Eigenschaften legt den Abstand von einer Zeile zur nächsten für ein Textfeld oder
ein Legendenfeld fest: 1 ist einfach (Standard), 1.5 anderthalbfach, 2 doppelt. Ein Feld, das seinem Text folgt,
wächst oder schrumpft mit ihm.</p>
<p class="tip">Um Text zu schreiben, der Teil der Seite ist, klicken Sie mit <b>Text bearbeiten</b> auf eine leere Stelle
(siehe <a href="#edittext">Den eigenen Text des PDFs bearbeiten</a>).</p>
<h3 id="markup-callout">Legendenfeld</h3>
<p class="shortcut">K</p>
<ol>
<li>Wählen Sie <b>Legendenfeld</b>.</li>
<li>Drücken Sie die Maustaste auf dem Punkt, auf den Sie zeigen möchten.</li>
<li>Ziehen Sie an die Stelle, an die der Text soll.</li>
</ol>
<p class="tip">Textfeld und Legendenfeld teilen sich auf den Registerkarten Start und Markieren eine Schaltfläche: Das zuletzt
verwendete Werkzeug steht darauf, das andere liegt unter ihrem Pfeil.</p>
<h3 id="markup-leaders">Weitere Führungslinien an einem Legendenfeld</h3>
<p class="where">Wie Add Leader in Bluebeam</p>
<ol>
<li>Wählen Sie das Legendenfeld aus.</li>
<li>Klicken Sie mit der rechten Maustaste auf die Stelle, auf die eine weitere Führungslinie zeigen soll, und wählen Sie <b>Führungslinie hinzufügen</b>.</li>
</ol>
<p>Bei einem Rechtsklick auf sein Feld zeigt die neue Führungslinie vom Feld weg, der ersten gegenüber.
Jede Führungslinie verläuft zur Mitte der nächstgelegenen Seite des Felds und hat die Pfeilspitze und die
Größe der Pfeilspitze der ersten; ziehen Sie den Griff an ihrem Ende, um sie woanders hinzeigen zu lassen. <b>Führungslinie entfernen</b> entfernt die
hinzugefügte Führungslinie, die der Stelle des Rechtsklicks am nächsten liegt (die erste bleibt).</p>
<p>Sie werden im Legendenfeld selbst gezeichnet, sodass andere PDF-Viewer sie anzeigen; ein Viewer, der das
Legendenfeld aus seinen Einstellungen neu zeichnet, zeigt nur die erste Führungslinie.</p>
<h3 id="markup-fit">Textfelder und Legendenfelder passen sich ihrem Text an</h3>
<p>Das Feld behält seine Breite und ist so hoch wie sein darin umbrochener Text: beim Erstellen, wenn sich sein
Text oder Schriftgrad ändert und wenn Sie seine Seite ziehen, um es breiter oder schmaler zu machen. Ziehen Sie seine Ober-
oder Unterkante (oder eine Ecke), um ihm eine eigene Höhe zu geben: Es behält dann dieses Feld.</p>
<ul>
<li><b>Feld an Text anpassen</b> (Rechtsklick) verkleinert oder vergrößert das Feld um seinen Text: so hoch wie sein
Text und so schmal wie seine längste Zeile (die Zeilen brechen dort um, wo sie es vorher taten), und lässt ein Feld, das vor
dieser Version oder von einem anderen Programm erstellt wurde, von da an seinem Text folgen.</li>
<li><b>Text an Feld anpassen</b> (Rechtsklick) macht das Gegenteil: Das Feld bleibt, wie es ist, und der Text
wird so groß, wie er hineinpasst (sein Schriftgrad, auf ein Zehntel Punkt genau).</li>
</ul>
<p>Das ist das Kontrollkästchen <b>Feld an Text anpassen</b> in den Eigenschaften, Teil des Werkzeugstils (Als
Standard festlegen behält es bei), anfangs aktiviert.</p>
<h3 id="markup-edit">Den Text eines Textfelds oder Legendenfelds bearbeiten</h3>
<p>Doppelklicken Sie mit Auswählen darauf, oder klicken Sie mit dem Werkzeug Textfeld oder Legendenfeld darauf (es bleibt gewählt, nachdem
Sie eines gezeichnet haben; Ziehen verschiebt es): Sein Text öffnet sich zum Ändern, und ein Feld, das sich seinem Text anpasst, folgt
ihm.</p>
<h3 id="markup-dot">Nummerierter Punkt</h3>
<p class="shortcut">B</p>
<ol>
<li>Wählen Sie <b>Nummerierter Punkt</b>.</li>
<li>Klicken Sie nacheinander auf jeden Punkt: Jeder Klick setzt einen Punkt mit der nächsten Nummer (1, 2, 3...).</li>
</ol>
<p>Verwenden Sie ihn, um Punkte der Reihe nach zu kennzeichnen, etwa Höhenpunkte auf einem Grundriss. Während Sie sie setzen,
zeigen die Eigenschaften die Einstellungen des Werkzeugs, sodass eine Änderung dort für die nächsten Punkte gilt; um einen
Punkt zu ändern, wählen Sie ihn aus.</p>
<ul>
<li>Wählen Sie in den Eigenschaften <b>Gefüllt</b> oder <b>Nur Kontur</b>, seine Farbe, Größe und Rahmenbreite
und unter <b>Anzeige</b>, was er zeigt: nichts, seine Nummer, einen Text oder die Nummer und einen Text.</li>
<li><b>Position</b> setzt sie rechts, unter, links oder über den Punkt; bei beiden steht der Text
dort und die Nummer auf der anderen Seite. Oder aktivieren Sie <b>Nummer im Punkt</b> (der Punkt wird größer, um sie
aufzunehmen; bei einem gefüllten Punkt wird die Textfarbe weiß, wenn sie schwarz war, und jede Textfarbe kann
gewählt werden).</li>
<li>Jeder neue Punkt erhält die nächste Nummer nach der höchsten im Dokument, ebenso Kopien
(Duplizieren, Kopieren und Einfügen) und die Punkte auf Seiten, die mit Seiten duplizieren oder mit Seiten kopieren und
Seiten nach Auswahl einfügen kopiert wurden (mit Seiten ausschneiden ausgeschnittene und wieder eingefügte Seiten behalten ihre Nummern); um
die Nummer eines Punkts zu ändern, wählen Sie ihn aus und legen Sie <b>Nummer</b> fest.</li>
<li>Wenn der Punkt einen Text zeigt, geben Sie ihn nach dem Klick ein (Abbrechen setzt nichts); doppelklicken Sie auf
einen Punkt, um ihn zu ändern. Ein gesetzter Punkt, der in den Eigenschaften auf die Anzeige eines Texts umgestellt wird, fragt nach seinem Text, wenn er
keinen hat.</li>
<li>Auf gedrehten Seiten bleiben Nummer und Text aufrecht.</li>
</ul>
<p class="tip">Um Elemente nach Gruppen mit Summen zu zählen, verwenden Sie Zählung (siehe
<a href="#measure">Messen</a>).</p>
<h3 id="markup-author">Autorname</h3>
<p class="where">Bearbeiten &gt; Autorname für Markierungen</p>
<p>Er wird in Ihren Markierungen gespeichert und auf Stempel gedruckt.</p>
<h3 id="markup-spelling">Rechtschreibung prüfen</h3>
<p class="where">Menü Bearbeiten, anfangs aktiviert</p>
<p>Während Sie einen Kommentar, ein Textfeld, ein mehrzeiliges Formularfeld oder mit Text bearbeiten schreiben,
erhalten falsch geschriebene Wörter eine rote Wellenlinie (amerikanisches Englisch). Klicken Sie mit der rechten Maustaste auf eines, um Korrekturen zu sehen, oder auf
<b>Zum Wörterbuch hinzufügen</b>, damit es nicht mehr markiert wird (Ihre Wörter werden gespeichert). Landet der Klick knapp
neben dem Wort, erhält das Wort an der Textcursorposition die Korrekturen.</p>
<p>Abkürzungen in Großbuchstaben (HVAC) und Namen mit Großbuchstaben im Wortinneren (KanzonasPDF) werden nicht markiert.
Klicken Sie erneut auf Rechtschreibung prüfen, um die Prüfung auszuschalten.</p>


<h2 id="review">Kommentare überprüfen (Menü Überprüfen)</h2>
<p class="intro">Gehen Sie die Kommentare und Markierungen eines Dokuments durch, beantworten Sie sie, geben Sie ihnen einen Status,
und versenden, zusammenfassen, löschen oder reduzieren Sie sie. Das Menü Überprüfen enthält alle Befehle; die Registerkarte Überprüfen
die meistverwendeten.</p>
<h3 id="review-0">Hinzufügen</h3>
<p class="shortcut">C, N</p>
<p class="where">Überprüfen &gt; Kommentar; Überprüfen &gt; Notiz; Registerkarte Überprüfen &gt; Hinzufügen</p>
<p>Das Werkzeug <b>Kommentar</b> (C) markiert Text und fügt daneben einen Kommentar hinzu; das Werkzeug <b>Notiz</b> (N)
fügt überall eine Notiz hinzu. Siehe <a href="#markup-comment">Kommentar</a> und
<a href="#markup-note">Notiz</a>.</p>
<h3 id="review-1">Nächster Kommentar</h3>
<p class="shortcut">Alt+Runter / Alt+Hoch</p>
<p class="where">Menü Überprüfen; Registerkarte Überprüfen &gt; Navigieren</p>
<p><b>Überprüfen &gt; Nächster Kommentar</b> (Alt+Runter) und <b>Vorheriger Kommentar</b> (Alt+Hoch) gehen
alle Kommentare und Markierungen in Lesereihenfolge durch, Seite für Seite, und wählen jeden aus. Am Ende geht es
wieder von vorn los.</p>
<p>Die Statusleiste zeigt, wo Sie sind: „Markierung 3 von 12 (Seite 2)“.</p>
<h3 id="review-2">Markierungsliste</h3>
<p class="shortcut">F7</p>
<p class="where">Ansicht &gt; Markierungsliste oder Überprüfen &gt; Markierungsliste; Registerkarte Überprüfen &gt; Navigieren;
Registerkarte Ansicht &gt; Bereiche</p>
<p>Alle Markierungen in einer Tabelle, Seite 1 zuerst.</p>
<ul>
<li>Klicken Sie auf eine Spaltenüberschrift, um danach zu sortieren.</li>
<li>Filtern Sie sie, und klicken Sie auf eine Zeile, um zu ihrer Markierung zu springen.</li>
<li>Exportieren Sie sie als CSV, in der angezeigten Reihenfolge. Kann die Datei nicht geschrieben werden (etwa weil sie in Excel geöffnet ist),
teilt eine Meldung es Ihnen mit.</li>
</ul>
<p class="tip">Ein Klick auf eine gesperrte Markierung springt zu ihr, ohne sie auszuwählen, und Löschen in der Liste
lässt sie stehen: Entsperren Sie sie zuerst.</p>
<h3 id="review-3">Markierungen anzeigen</h3>
<p class="where">Überprüfen &gt; Markierungen anzeigen; Registerkarte Überprüfen &gt; Anzeigen; Registerkarte Ansicht &gt; Darstellung</p>
<p>Deaktivieren Sie <b>Markierungen anzeigen</b>, um alle Kommentare und Markierungen auszublenden und die Seite wie unmarkiert zu sehen.
Nichts wird gelöscht; aktivieren Sie es wieder, um sie zurückzuholen.</p>
<ul>
<li><b>Kommentarfelder anzeigen</b> (Menü Ansicht oder Überprüfen) blendet nur die gelben Felder neben kommentiertem
Text aus.</li>
<li><b>Markierungen auf der Seite anzeigen</b> und <b>Markierungen außerhalb der Seiten anzeigen</b> blenden die eine oder
die andere Art aus (siehe <a href="#start-12">Markierungen außerhalb der Seite</a>).</li>
</ul>
<h3 id="review-4">Antworten...</h3>
<p class="where">Menü Überprüfen, das Kontextmenü einer Markierung oder eine Zeile der Markierungsliste</p>
<p>Beantwortet die ausgewählte Markierung oder eine Antwort, mit Ihrem Namen (<b>Bearbeiten &gt; Autorname für
Markierungen...</b>) und dem Datum.</p>
<ul>
<li>Antworten werden auf die standardmäßige PDF-Art gespeichert (eine Notiz „als Antwort auf“ die Markierung), sodass Acrobat,
PDF-XChange und Bluebeam sie als dieselbe Unterhaltung anzeigen und deren Antworten hier erscheinen.</li>
<li>Eine Antwort ist nie ein Symbol auf der Seite: Sie erscheint in der Markierungsliste, eingerückt unter ihrer
Markierung, und über dem Text, wenn Sie die Markierung öffnen (Doppelklick darauf oder Text bearbeiten...).</li>
<li>Wird die Markierung verschoben, werden ihre Antworten mitverschoben.</li>
</ul>
<p>Um eine Antwort zu ändern oder zu entfernen, klicken Sie in der Markierungsliste mit der rechten Maustaste darauf &gt; <b>Antwort bearbeiten...</b> oder
<b>Antwort löschen</b> (die Antworten darauf werden mitgelöscht).</p>
<h3 id="review-5">Status festlegen</h3>
<p class="where">Überprüfen &gt; Status festlegen; die Kontextmenüs</p>
<p>Gibt den ausgewählten Markierungen einen Status: <b>Angenommen</b>, <b>Abgelehnt</b>, <b>Abgebrochen</b>,
<b>Abgeschlossen</b> oder <b>Kein Status</b>, und ein separates Häkchen <b>Markiert</b> (ein Häkchen für Ihre
eigene Nachverfolgung).</p>
<ul>
<li>Jede Änderung wird aufbewahrt, mit Urheber und Zeitpunkt (angezeigt, wenn Sie die Markierung öffnen), und die
neueste ist der Status der Markierung.</li>
<li>Status werden so gespeichert, wie Acrobat sie speichert, und wandern daher mit der Datei.</li>
</ul>
<h3 id="review-6">Markierungsliste</h3>
<p><b>Unterhaltungen und Status</b> in der Markierungsliste:</p>
<ul>
<li>Die Spalte Antworten zeigt, wie viele Antworten eine Markierung hat; klicken Sie darauf, um sie ein- oder
auszuklappen.</li>
<li>Die Spalte Status zeigt ihren Status (ein Häkchen, wenn markiert).</li>
<li>Der zweite Filter zeigt nur die Markierungen mit einem bestimmten Status (oder ohne Status, markiert oder
nicht markiert).</li>
<li>Der Textfilter findet eine Markierung auch über die Wörter ihrer Antworten.</li>
<li>Beim Sortieren nach einer beliebigen Spalte bleibt jede Unterhaltung unter ihrer Markierung.</li>
</ul>
<h3 id="review-7">Kommentare exportieren...</h3>
<p class="where">Überprüfen &gt; Kommentare exportieren...; die Schaltfläche Kommentare exportieren... der Markierungsliste</p>
<p>Speichert die Kommentare (Markierungen mit ihren Antworten und Status) als XFDF-Datei (das XML-Format, das
Acrobat und andere Programme lesen; oder FDF, seine PDF-Form), um sie ohne die ganze PDF zu versenden.</p>
<ul>
<li>Die Schaltfläche <b>Kommentare exportieren...</b> der Markierungsliste exportiert nur die angezeigten Markierungen
(filtern Sie zuerst).</li>
<li>Bilder und angehängte Dateien werden nicht exportiert: Sie bleiben im PDF.</li>
</ul>
<h3 id="review-import">Kommentare importieren...</h3>
<p class="where">Überprüfen &gt; Kommentare importieren...</p>
<p><b>Kommentare importieren...</b> fügt die Kommentare einer XFDF- oder FDF-Datei zu einer anderen Kopie des Dokuments hinzu,
auf denselben Seiten, als ein Rückgängig-Schritt.</p>
<ul>
<li>Ein Kommentar, der bereits im Dokument ist (derselbe Name), wird aktualisiert, wenn er sich geändert hat, und sonst
unverändert gelassen, sodass sich hin und her geschickte Kommentare nicht anhäufen.</li>
<li>Antworten werden an die Markierungen angehängt, auf die sie antworten.</li>
<li>Kommentare für Seiten, die das Dokument nicht hat, werden übersprungen, und eine Meldung nennt, wie viele
hinzugefügt, aktualisiert und übersprungen wurden und warum.</li>
<li>Als Rich Text geschriebene Notizen (wie Acrobat sie schreibt) behalten ihren Text und ihre Formatierung in beide
Richtungen.</li>
</ul>
<p class="tip">Eine Kommentardatei kann nichts ausführen: Links, Skripte und andere Aktionen darin werden
weggelassen, und eine Datei, die XML-Entitäten deklariert oder größer als 64 MB ist, wird nicht gelesen. Ein Kommentar, dessen
Position oder Größe keine verwendbare Zahl ist (NaN, unendlich oder über 10 Millionen Punkte), wird übersprungen
und in der Meldung aufgeführt; die übrigen werden importiert. Ein Bildstempel in einer Kommentardatei wird nur
aus Ihrer eigenen Stempelbibliothek gezeichnet, über seinen Namen, nie von einem anderen Ort auf Ihrem Computer oder im
Netzwerk.</p>
<h3 id="review-8">Kommentare zusammenfassen...</h3>
<p class="where">Überprüfen &gt; Kommentare zusammenfassen...</p>
<p>Erstellt eine neue PDF, die jeden Kommentar auflistet: seine Seite, seinen Typ, Autor, sein Datum, seinen Status und Text, mit seinen
Antworten eingerückt darunter.</p>
<ul>
<li>Sortieren Sie sie nach Seite, Autor, Datum oder Typ.</li>
<li>Nach Seite sortiert, steht die Miniatur jeder Seite neben ihren Kommentaren, wie in der Zusammenfassung von Acrobat;
deaktivieren Sie Seitenminiaturen für eine reine Liste.</li>
</ul>
<p>Sie öffnet sich in einer neuen Registerkarte: Drucken Sie sie (Strg+P), oder speichern Sie sie (Strg+S).</p>
<h3 id="review-9">Kommentare löschen</h3>
<p class="where">Überprüfen &gt; Kommentare löschen...; Registerkarte Überprüfen &gt; Verwalten</p>
<p>Löscht die Kommentare aller, nur Ihre oder nur die einer Person, auf allen Seiten oder auf der aktuellen
Seite. Rückgängig holt sie zurück.</p>
<h3 id="review-10">Kommentare reduzieren</h3>
<p class="where">Überprüfen &gt; Kommentare reduzieren...; Registerkarte Überprüfen &gt; Verwalten</p>
<p>Macht Kommentare und Markierungen zu einem dauerhaften Teil der Seite, während Formularfelder ausfüllbar bleiben.
(<b>Dokument &gt; Reduzieren...</b> reduziert auch Formularfelder, mit den Markierungen oder ohne sie.) Text in einem reduzierten Textfeld oder
Legendenfeld lässt sich, in jeder Sprache, weiterhin wie eingegeben kopieren und durchsuchen.</p>
<p>Noch nicht angewendete Schwärzungsmarkierungen werden nie reduziert: Eingebrannt sähen sie aus wie eine
Schwärzung, unter der der Text noch liegt. Gibt es welche, wird zuerst nachgefragt:</p>
<ul>
<li><b>Zuerst anwenden</b>: das übliche Schwärzungen anwenden, für jede Markierung im Dokument;</li>
<li><b>Als Markierungen belassen</b>: Sie bleiben Markierungen, der Rest wird reduziert;</li>
<li>Abbrechen.</li>
</ul>
<p>Die Markierungen werden wirklich zu Seitenzeichnung: Kein PDF-Programm sieht sie mehr als Markierungen. Programme,
die Seiteninhalt bearbeiten (PDF bearbeiten in Acrobat, Edit Content in PDF-XChange, Objekte bearbeiten in KanzonasPDF),
können diese Zeichnung weiterhin verschieben, wie den Rest der Seite, und Sie ebenso (Objekte
bearbeiten wählt jede reduzierte Markierung als Gruppe aus; Text bearbeiten ändert ihren Text). Reduzieren ist keine
Sperre; das ist in Acrobat und Bluebeam genauso.</p>
<p class="tip">Reduzieren dient dazu, eine Datei zu versenden, deren Markierungen jeder genau so sieht und druckt, wie
Sie sie erstellt haben. Um jede spätere Änderung erkennbar zu machen, signieren Sie das PDF digital mit der Sperre gegen
Änderungen (zertifizieren): PDF-Reader, die Signaturen prüfen (Acrobat, PDF-XChange, KanzonasPDF), kennzeichnen dann
jede spätere Änderung.</p>


<h2 id="shapes">Formen, Linien und der Stift</h2>
<p class="intro">Zeichnen Sie Formen, Linien und Freihandstriche als Markierungen über der Seite. Um in
die Seite selbst zu zeichnen, verwenden Sie die Registerkarte Zeichnung (siehe <a href="#drawing">Registerkarte Zeichnung</a>).</p>
<h3 id="shapes-tools">Die Werkzeuge</h3>
<p class="where">Registerkarte Markieren &gt; Formen; Werkzeuge &gt; Formen</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasten</th><th>Werkzeug</th></tr>
<tr><td>R / E / O</td><td>Rechteck / Ellipse / Kreis</td></tr>
<tr><td>D / Y</td><td>Wolke / Polygon</td></tr>
<tr><td>L / A / Umschalt+L</td><td>Linie / Pfeil / Polylinie</td></tr>
<tr><td>P</td><td>Stift</td></tr>
</table>
<p>Maske, Bogen und Kurve haben keine Taste. Bei den klassischen Symbolleisten teilen sich die Formen eine Schaltfläche
der Symbolleiste: Klicken Sie auf ihren Pfeil, um eine andere zu wählen.</p>
<h3 id="shapes-1">Bogen</h3>
<p class="where">Registerkarte Markieren &gt; Formen; Werkzeuge &gt; Formen &gt; Bogen; Registerkarte CAD, unter dem Pfeil von
Kreis</p>
<ol>
<li>Wählen Sie <b>Bogen</b> (wie der Drei-Punkt-Befehl ARC in AutoCAD).</li>
<li>Klicken Sie auf den Anfang, dann auf einen Punkt, durch den der Bogen verläuft, dann auf das Ende. Vor dem letzten Klick folgt der Bogen dem
Mauszeiger.</li>
</ol>
<p>Ziehen Sie seine drei Punkte, um seine Form zu ändern.</p>
<h3 id="shapes-2">Eine Linie oder einen Pfeil biegen</h3>
<ol>
<li>Wählen Sie die Linie oder den Pfeil aus.</li>
<li>Ziehen Sie die Raute in der Mitte (im CAD-Modus: darauf klicken, bewegen, klicken).</li>
</ol>
<p>Sie wird zu einer glatten Kurve durch diesen Punkt; die Enden bleiben, wo sie sind, und eine Pfeilspitze
folgt der Kurve. Ziehen Sie die Raute zurück auf die gerade Linie, um sie wieder gerade zu machen.</p>
<p class="tip">Das Werkzeug <b>Kurve</b> zeichnet eine direkt: Klicken Sie auf den Anfang, das Ende und dann auf die Stelle, zu der
sie sich biegt.</p>
<h3 id="shapes-3">Kreis</h3>
<p class="shortcut">O</p>
<ol>
<li>Wählen Sie <b>Kreis</b>.</li>
<li>Ziehen Sie vom Mittelpunkt zu einem Punkt auf dem Kreis.</li>
</ol>
<p>Klicken Sie im CAD-Modus auf den Mittelpunkt und dann auf einen Punkt auf dem Kreis, oder geben Sie den Radius in der
Befehlszeile ein und drücken Sie Enter. Der Radius ist in der Messeinheit der Seite, wie <b>Messen &gt; Maßstab
festlegen...</b> sie zeigt (12'-6" funktioniert auch, ebenso ein Dezimalkomma, 2,5); in Zoll auf dem Papier, wenn
kein Maßstab festgelegt ist.</p>
<p>Es entsteht eine Ellipsenmarkierung, sodass Eigenschaften, der Wolkenrahmen, Verschieben und Größenänderung wie bei einer
Ellipse funktionieren.</p>
<h3 id="shapes-4">Maske</h3>
<p class="where">Registerkarte Markieren &gt; Formen; Werkzeuge &gt; Formen &gt; Maske</p>
<ol>
<li>Wählen Sie <b>Maske</b>.</li>
<li>Ziehen Sie ein Rechteck über das, was verdeckt werden soll.</li>
</ol>
<p>Es wird von einem weißen Rechteck ohne Kontur verdeckt (wie Wipeout in AutoCAD). In den Eigenschaften können Sie
seine Füllfarbe ändern oder ihm eine Kontur geben (Kein Rahmen entfernt die Kontur wieder).</p>
<p class="tip">Eine Maske verdeckt das Darunterliegende auf dem Bildschirm und im Druck, doch dieser Inhalt bleibt in der
Datei: Verwenden Sie Schwärzen, um ihn endgültig zu entfernen.</p>
<h3 id="shapes-5">Im CAD-Modus</h3>
<p>Die Werkzeuge, die von einem Punkt zu einem anderen zeichnen, funktionieren wie in AutoCAD: Klicken Sie auf den Anfang, bewegen Sie
die Maus (die Form folgt dem Mauszeiger, ohne dass eine Taste gedrückt ist), und klicken Sie auf das Ende. Es sind Linie,
Pfeil, Rechteck, Ellipse, Kreis, Wolke, Maske, Textfeld, Legendenfeld, Länge, Radius, Maßband kalibrieren,
das Rechteck des Radierers, Inhalt löschen, Bereich aufnehmen, Seiten zuschneiden, Links, Signaturplatzhalter
und Legenden.</p>
<ul>
<li>Es wird gefangen, und Umschalt wirkt wie beim Ziehen.</li>
<li>Drücken, Ziehen und Loslassen gilt als Klick und Bewegung: Die Form folgt weiter dem
Mauszeiger, bis Sie auf das Ende klicken. Ein Klick, der ein wenig wackelt, ist trotzdem ein Klick.</li>
<li>Esc oder ein Rechtsklick bricht die gerade gezeichnete Form ab; Zoomen oder Blättern zwischen den beiden
Klicks verschiebt ihren ersten Punkt nicht.</li>
<li>Ein Klick auf eine Markierung mit dem Radierer löscht sie weiterhin sofort, ein Klick auf einen Link mit dem Werkzeug
Links öffnet ihn weiterhin, und zwei Klicks auf dieselbe Stelle mit Textfeld erzeugen eines in der
Standardgröße.</li>
<li>Notiz, Stempel, Zählung, Nummerierter Punkt und Bild werden weiterhin mit einem Klick gesetzt.</li>
<li>Der <b>Stift</b> zeichnet von einem Klick zum nächsten: Klicken Sie zum Beginnen, bewegen Sie die Maus zum Zeichnen (ohne gedrückte
Taste), klicken Sie zum Beenden; Esc verwirft den Strich.</li>
<li><b>Hervorheben</b> und die anderen Textwerkzeuge (Unterstreichen, Durchstreichen, Schwärzen...) markieren von einem Klick
auf den ersten Buchstaben bis zu einem Klick auf den letzten.</li>
<li>Auch die Punkte einer <b>Bemaßung</b> sind Klicks (in den anderen Modi ergibt ein Ziehen ihre ersten
beiden).</li>
</ul>
<h3 id="shapes-6">Polygon / Polylinie</h3>
<p class="shortcut">Y, Umschalt+L</p>
<ol>
<li>Wählen Sie <b>Polygon</b> oder <b>Polylinie</b>.</li>
<li>Klicken Sie auf jeden Punkt.</li>
<li>Doppelklicken Sie, oder drücken Sie Enter, um abzuschließen.</li>
</ol>
<p>Die Rücktaste nimmt den letzten Punkt zurück; Esc bricht ab.</p>
<h3 id="shapes-select">Ein Zeichenwerkzeug auf einer Markierung</h3>
<p>Mit einem Zeichenwerkzeug (außer dem Stift, der immer zeichnet) wählt ein Klick auf eine vorhandene Markierung
diese aus, und Ziehen verschiebt sie oder ihre Punkte, ohne das Werkzeug zu wechseln.</p>
<ul>
<li><b>Umschalt+Klick auf eine Markierung</b> beginnt stattdessen genau dort eine neue (etwa um eine Linie am
Ende einer anderen zu beginnen): Nichts wird ausgewählt oder verschoben, und der Punkt rastet am Ende oder an der Ecke der Markierung ein,
wenn der Fang aktiviert ist. Solange Umschalt gedrückt ist, zeigt der Mauszeiger das Zeichenkreuz.</li>
<li><b>Im CAD-Modus</b> zeichnet ein Zeichenwerkzeug immer, wie in AutoCAD, ohne Umschalt: Ein Klick
auf eine Markierung beginnt die neue dort (am Ende oder an der Ecke gefangen). Wählen Sie Markierungen mit Objekte
bearbeiten oder Auswählen aus.</li>
</ul>
<h3 id="shapes-8">Umschalt gedrückt halten</h3>
<p>Beim Zeichnen:</p>
<ul>
<li>rasten Linien, Pfeile, Messungen und Polyliniensegmente in 45&deg;-Schritten ein (waagerecht,
senkrecht oder diagonal);</li>
<li>werden Rechtecke, Ellipsen und Wolken zu exakten Quadraten und Kreisen.</li>
</ul>
<h3 id="shapes-9">Umschalt beim Ändern der Größe gedrückt halten</h3>
<ul>
<li>Von einer Ecke aus: Quadrate und Kreise bleiben exakt, andere Markierungen behalten ihre Proportionen.</li>
<li>Beim Ziehen des Endes einer Linie: Sie bleibt in 45&deg;-Schritten.</li>
<li>Beim Ziehen einer Ecke eines Polygons, einer Polylinie oder einer Messung: Ihre Seiten bleiben gerade (0, 45
oder 90&deg;). In der Nähe einer Stelle, an der beide Seiten gerade herauskommen, landet sie dort (eine rechtwinklige
Ecke); andernfalls gleitet sie entlang der nächstgelegenen geraden Seite, die länger oder
kürzer wird.</li>
</ul>
<h3 id="shapes-10">Radierer</h3>
<p class="shortcut">X</p>
<p class="where">Registerkarte Markieren &gt; Radieren; Werkzeuge &gt; Markierungen &gt; Radierer</p>
<p>Klicken Sie auf eine Markierung, um sie zu löschen, oder ziehen Sie ein Rechteck, um jede Markierung darin zu löschen.</p>
<h3 id="shapes-11">Inhalt löschen</h3>
<p class="shortcut">Umschalt+E</p>
<p class="where">Registerkarte Start &gt; Werkzeuge; Werkzeuge &gt; Seitenwerkzeuge &gt; Inhalt löschen; Registerkarte CAD &gt;
Bearbeiten</p>
<ol>
<li>Wählen Sie <b>Inhalt löschen</b> (wie in Bluebeam).</li>
<li>Ziehen Sie ein Rechteck: Der eigene Inhalt der Seite darin (Text, Bilder und Linien) wird endgültig
gelöscht.</li>
</ol>
<ul>
<li>Linien und Kurven, die den Rand des Rechtecks kreuzen, werden dort abgeschnitten, sodass eine Wand, die durch das
Rechteck verläuft, ihre äußeren Teile behält.</li>
<li>Eine gefüllte Form, die den Rand kreuzt (eine Volltonfarbe, ein Schraffurmuster oder ein Verlauf), behält ihren
äußeren Teil und verliert, was im Rechteck lag; eine Form, die ganz darin liegt, wird entfernt.</li>
<li>Markierungen bleiben unberührt (verwenden Sie dafür den Radierer, der eine Markierung ganz löscht).</li>
<li>Strg+Z macht es rückgängig.</li>
</ul>
<p class="tip">Anders als das Schwärzen hinterlässt es kein schwarzes Rechteck. Für vertrauliche Informationen verwenden Sie Schwärzen,
das auch verborgene Kopien bereinigt (Inhalt löschen behält die Kontur einer abgeschnittenen Füllung verborgen in der
Datei).</p>
<h3 id="shapes-12">Bereich aufnehmen</h3>
<p class="shortcut">Umschalt+P</p>
<p class="where">Registerkarte Start &gt; Werkzeuge (Aufnahme); Werkzeuge &gt; Seitenwerkzeuge &gt; Bereich aufnehmen</p>
<ol>
<li>Wählen Sie <b>Bereich aufnehmen</b> (wie Snapshot in Bluebeam).</li>
<li>Ziehen Sie ein Rechteck: Dieser Bereich wird kopiert, Markierungen eingeschlossen.</li>
<li>Drücken Sie in KanzonasPDF Strg+V, auf einer beliebigen Seite oder in einem anderen Dokument: Er wird in derselben
Größe eingefügt, <b>in die Seite selbst</b> (Seiteninhalt, keine Markierung).</li>
</ol>
<p><b>Objekte bearbeiten</b> (Umschalt+O) verschiebt ihn, ändert seine Größe oder löscht ihn, und <b>Inhalt löschen</b> löscht darin,
wie im Rest der Seite. Er besteht aus dem ursprünglichen <b>Vektor</b>inhalt: Linien und Text
bleiben bei jedem Zoom und im Druck scharf.</p>
<ul>
<li>Ein Bild darin, etwa ein gescanntes Blatt, behält nur seine Pixel innerhalb des Rechtecks, in seiner eigenen
Auflösung: Eine Aufnahme eines Scans ist so scharf wie der Scan und nur so groß wie der Bereich.</li>
<li>Nur was innerhalb des Rechtecks liegt, bleibt erhalten: Text, Bilder und Linien außerhalb werden aus der
Kopie entfernt; eine Linie, die den Rand kreuzt, bleibt ganz erhalten, aber nur der innere Teil ist zu sehen.</li>
<li>Über den Rand der Seite hinaus in das Grau daneben eingefügt, kommt er stattdessen als Bildmarkierung
hinein (die Seite selbst zeigt nichts jenseits ihres Rands); verschieben Sie ihn wie jede Markierung.</li>
<li>Eine Aufnahme kostet keine Zeit: Ihre Bilder werden im Hintergrund auf den Bereich zugeschnitten, fertig,
bevor Sie einfügen (ein Einfügen direkt nach der Aufnahme eines großen Scans wartet einen Moment darauf).</li>
<li>Früher eingefügte Aufnahmen, die Sie erneut aufnehmen, bleiben in der neuen unverändert (Linien
bleiben Linien). Nach vielen Aufnahmen von Aufnahmen derselben Stelle werden die, die am meisten enthalten, als
je ein Bild in ihrer eigenen Auflösung behalten, damit die Seite schnell gezeichnet wird.</li>
</ul>
<p>Die Aufnahme lässt sich auch als Bild in Word, Excel, E-Mails und andere Programme einfügen.</p>


<h2 id="snap">Raster und Fang</h2>
<p class="intro">Ein Raster über der Seite und ein Fang, der die Punkte, die Sie zeichnen oder ziehen,
an das Raster, an Objekte oder an die Seite springen lässt.</p>
<h3 id="snap-where">Wo die Schalter sind</h3>
<p class="where">Menü Ansicht; Registerkarte Ansicht &gt; Raster &amp; Fang; Registerkarte Messen &gt; Maßstab &amp; Fang;
Registerkarte Anordnen &gt; Fang</p>
<p>Die Fangoptionen finden Sie im Menü und in der Symbolleiste Ansicht, in der Gruppe <b>Raster &amp; Fang</b> der
Menübandregisterkarte Ansicht, in der Gruppe <b>Maßstab &amp; Fang</b> der Registerkarte Messen und in der Gruppe <b>Fang</b>
der Registerkarte Anordnen, in den Rastereinstellungen sowie unter Einstellungen &gt; Seiten und Anzeige. Auch die Gruppe
Messen der Registerkarte CAD enthält die drei Fangschalter, als Symbole.</p>
<h3 id="snap-0">Raster anzeigen</h3>
<p class="where">Ansicht &gt; Raster anzeigen; die Schaltfläche Raster in den Fanggruppen des Menübands</p>
<p><b>Ansicht &gt; Raster anzeigen</b> zeichnet ein Raster über die Seite. Es ist nur auf dem Bildschirm zu sehen: Es wird
weder im PDF gespeichert noch mit ihm gedruckt.</p>
<h3 id="snap-1">Rastereinstellungen</h3>
<p class="where">Ansicht &gt; Rastereinstellungen...; im Menüband unter dem Pfeil rechts neben den
Fangschaltern</p>
<p>Legt den Abstand in Zoll, Millimetern oder Punkt fest, gemessen auf dem Papier, und wie oft eine
dunklere Linie gezeichnet wird (anfangs 0.5 Zoll und jede vierte Linie). Bei stark verkleinerter Ansicht werden nur die
dunkleren Linien angezeigt.</p>
<h3 id="snap-2">Am Raster fangen</h3>
<p class="where">Ansicht &gt; Am Raster fangen</p>
<p>Punkte, die Sie zeichnen oder ziehen, springen zum nächsten Rasterschnittpunkt.</p>
<h3 id="snap-3">An Objekten fangen</h3>
<p class="where">Ansicht &gt; An Objekten fangen</p>
<p>Punkte springen zu:</p>
<ul>
<li>nahe gelegenen Ecken, Kantenmittelpunkten, Mittelpunkten und Linienenden von Markierungen;</li>
<li>Linienenden, Mittelpunkten und Ecken der Zeichnung selbst (nützlich bei CAD-Plänen);</li>
<li>den Ecken, Kantenmittelpunkten und dem Mittelpunkt der Bilder der Seite (auch gedrehter), sodass der Basispunkt
eines CAD-Befehls die Ecke eines Bildes sein kann.</li>
</ul>
<h3 id="snap-5">An Seite fangen</h3>
<p class="where">Ansicht &gt; An Seite fangen</p>
<p>Punkte springen zu den Ecken der Seite, den Mitten ihrer Kanten und ihrem Mittelpunkt sowie auf ihre Kanten,
sodass eine Markierung genau an der Kante oder der Mitte der Seite ausgerichtet werden kann.</p>
<h3 id="snap-what">Was gefangen wird</h3>
<ul>
<li>Ein rosa Quadrat zeigt einen Objektfang an, ein grüner Kreis einen Seitenfang, ein blaues Kreuz einen
Rasterfang.</li>
<li>Sind mehrere aktiviert, hat ein nahes Objekt Vorrang, dann die Seite, dann das Raster.</li>
<li>Der Fang funktioniert bei Formen, Linien, Messungen, Polygonen, Legendenfeldern, Textfeldern, Stempeln, Notizen
und Zählungen sowie beim Verschieben oder Ändern der Größe von Markierungen.</li>
<li>Der Stift und die Textmarkierungswerkzeuge fangen nicht.</li>
</ul>
<h3 id="snap-8">Eine Markierung oder ein Bild ziehen</h3>
<p>Beim Ziehen einer Markierung oder eines Bildes (auch eines Bildes oder anderen Elements der Seite selbst, verschoben mit
Objekte bearbeiten) wird der ganze Rahmen gefangen:</p>
<ul>
<li>Mit <b>An Seite fangen</b> richtet sich seine linke Kante, Mitte oder rechte Kante an der linken
Kante, Mitte oder rechten Kante der Seite aus und seine Oberkante, Mitte oder Unterkante an denen der Seite, jede Richtung für sich. Eine
grüne gestrichelte Hilfslinie zeigt, woran er ausgerichtet wurde (legen Sie ein Bild nahe der Mitte des Blatts ab, landet
es genau in der Mitte).</li>
<li>Mit <b>An Objekten fangen</b> kommt eine seiner Ecken, Kantenmitten oder sein Mittelpunkt auf einen Punkt einer nahen
Markierung oder einen Punkt der Zeichnung selbst (Linienenden und Mittelpunkte, Ecken; bei mit Objekte bearbeiten verschobenen
Elementen der Seite nicht auf ihre eigenen Punkte an der alten Stelle). Sind beide aktiviert, gilt
der nähere.</li>
<li>Mit <b>Am Raster fangen</b> kommt seine obere linke Ecke auf das Raster.</li>
</ul>
<h3 id="snap-9">Alt gedrückt halten</h3>
<p>Halten Sie beim Zeichnen oder Ziehen Alt gedrückt, um einen Punkt frei, ohne Fang, zu setzen.</p>


<h2 id="kinds">Markierung oder Seiteninhalt</h2>
<p class="intro">Was Sie einem PDF hinzufügen, gehört zu einer von zwei Arten, und KanzonasPDF zeigt bei jedem
Schritt, zu welcher.</p>
<h3 id="kinds-0">Markierungen</h3>
<p>Markierungen (Anmerkungen: Hervorhebungen, Kommentare, Notizen, mit den Werkzeugen der Registerkarte Markieren gezeichnete Formen und Linien,
Stempel, Messungen) liegen <b>über der Seite</b>.</p>
<ul>
<li>Sie können verschoben, ausgeblendet, gelöscht, auf Ebenen gelegt oder reduziert werden.</li>
<li>Die Seite darunter bleibt unverändert.</li>
<li>Andere PDF-Reader führen sie als Kommentare auf.</li>
</ul>
<h3 id="kinds-1">Seiteninhalt</h3>
<p>Der Seiteninhalt ist die Seite selbst: ihr eigener Text, ihre Linien und Bilder. Folgendes ändert ihn:</p>
<ul>
<li><b>Text bearbeiten</b> (auch neuer Text) und <b>Objekte bearbeiten</b>;</li>
<li>das Werkzeug <b>Bild</b> und <b>Inhalt löschen</b>;</li>
<li>die Werkzeuge der Registerkarte <b>Zeichnung</b>.</li>
</ul>
<p>Was sie schreiben, ist Teil der Seite: Jeder Reader zeigt und druckt es, und es kann nicht wie eine Markierung
ausgeblendet oder entfernt werden.</p>
<h3 id="kinds-2">So erkennen Sie den Unterschied</h3>
<p>Der Eigenschaftenbereich zeigt über seinem Titel eine Kennzeichnung, für die Auswahl und für das Werkzeug, das Sie
gleich verwenden:</p>
<ul>
<li><b>Markierung: über der Seite</b> (violett);</li>
<li><b>Seiteninhalt: ändert die Seite selbst</b> (türkis).</li>
</ul>
<p>Auch die QuickInfo jedes Werkzeugs beginnt mit <b>Markierung:</b> oder <b>Seiteninhalt:</b>.</p>
<h3 id="kinds-3">Text auf zwei Arten hervorheben</h3>
<ul>
<li>Das Werkzeug <b>Hervorheben</b> (Registerkarte Markieren) legt eine Hervorhebungsmarkierung über die Wörter: Sie kann
entfernt werden, und ein Prüfer sieht sie als Kommentar.</li>
<li><b>Texthintergrund</b> (Eigenschaften oder die Schaltfläche <b>ab</b> über dem Feld beim Bearbeiten von Text)
färbt den Hintergrund der Wörter in der Seite selbst, wie ein Textmarker auf Papier. Er gehört zum Stil jedes
Worts, wandert also mit seinen Wörtern und wird mit ihnen neu umbrochen, wird immer gedruckt und ist kein Kommentar.</li>
</ul>
<p>Dasselbe gilt für <b>Unterstreichen</b> und <b>Durchgestrichen</b>: Die der Registerkarte Markieren sind Markierungen; die
in den Eigenschaften beim Bearbeiten von Text ändern den Text selbst.</p>
<h3 id="kinds-4">Der Text der Seite in den Eigenschaften</h3>
<p>Wählen Sie Text mit Objekte bearbeiten (oder im CAD-Modus) aus, und die Eigenschaften zeigen <b>Schriftart</b>, <b>Schriftgrad</b>,
<b>Fett</b>, <b>Kursiv</b>, <b>Unterstreichen</b>, <b>Durchgestrichen</b>, <b>Textfarbe</b>
und <b>Texthintergrund</b> (leer oder „mehrere“, wenn sich der ausgewählte Text unterscheidet).</p>
<p>Eine Änderung gilt für den gesamten Text: Er wird an seiner Stelle in der Seite neu geschrieben, jedes Wort
behält den Rest seines Stils, in einem Schritt, den Rückgängig zurücknimmt, und er bleibt ausgewählt.</p>
<ul>
<li>Eine neue Größe oder Schriftart umbricht einen Absatz aus mehreren Zeilen erneut auf seine eigene Breite, wie es Text bearbeiten
tut.</li>
<li>Eine einzelne Zeile (eine Beschriftung), seitlicher Text und von Ihnen hinzugefügte Textblöcke werden an ihrer Stelle
geschrieben, ihre Zeilen so weit auseinandergezogen (oder zusammengerückt), wie die Größe wächst (oder schrumpft).</li>
<li>Text in einem anderen Winkel als einer Vierteldrehung (ein diagonales Wasserzeichen) erhält keine Unterstreichung,
Durchstreichung und keinen Hintergrund.</li>
</ul>
<p class="tip">Um einzelne Wörter zu ändern, bearbeiten Sie den Text (Text bearbeiten) und wählen Sie sie im Feld aus.</p>


<h2 id="drawing">Registerkarte Zeichnung</h2>
<p class="intro">Die Registerkarte <b>Zeichnung</b> zeichnet Linien und Formen in die Seite selbst, als deren eigene
Vektorzeichnung, so wie die Linien eines CAD-Programms Teil eines geplotteten Plans sind. Die Formen der Registerkarte Markieren
bleiben Markierungen, über der Seite (siehe <a href="#kinds">Markierung oder Seiteninhalt</a>).</p>
<h3 id="drawing-0">Werkzeuge</h3>
<p class="where">Zeichnung &gt; Zeichnen; Werkzeuge &gt; Zeichnen</p>
<p>Linie, Pfeil, Polylinie, Polygon, Rechteck, Ellipse, Kreis, Bogen, Wolke und Stift. Sie werden genau so
gezeichnet wie die gleichnamigen Formen der Registerkarte Markieren:</p>
<ul>
<li>durch Ziehen (im CAD-Modus: klicken, bewegen, klicken);</li>
<li>Polylinie und Polygon: ein Klick an jedem Punkt, Doppelklick oder Enter zum Abschließen;</li>
<li>Bogen: der Anfang, ein Punkt, durch den er verläuft, dann das Ende.</li>
</ul>
<p>Die Vorschauen, der Fang, Umschalt (45&deg;-Schritte, Quadrate und Kreise) und die CAD-Befehlszeile
funktionieren genauso. Ein Zeichnungswerkzeug zeichnet immer: Ein Klick auf eine Markierung wählt sie nicht aus.</p>
<p class="tip">In der CAD-Befehlszeile ist „rect“ weiterhin das Rechteck der Registerkarte Markieren: Geben Sie für dieses hier „drawing
rect“ ein.</p>
<h3 id="drawing-1">Stil</h3>
<p class="where">Eigenschaftenbereich; Zeichnung &gt; Stile</p>
<p>Ist ein Zeichnungswerkzeug gewählt, zeigt der Eigenschaftenbereich den Stil dieses Werkzeugs für die nächsten
Formen:</p>
<ul>
<li>Linienfarbe, Füllung (und Kein Rahmen, Keine Füllung);</li>
<li>Linienbreite und Linienstil;</li>
<li>Pfeilspitze am Anfang und am Ende sowie Pfeil in der Mitte bei Linien (keine, offen oder geschlossen);</li>
<li>Deckkraft und Deckkraft der Füllung.</li>
</ul>
<p>Standardmäßig schwarz, 1 pt, wie die Linien einer Zeichnung meist sind; für das nächste Mal gespeichert, getrennt von den
Stilen der Markierungswerkzeuge. Eine Form ohne Linienfarbe und ohne Füllung zeichnet nichts.</p>
<h3 id="drawing-2">Eine eigene Ebene</h3>
<p>Alles, was die Registerkarte Zeichnung zeichnet, kommt auf eine Ebene des PDFs, <b>KanzonasPDF drawing</b>,
die beim ersten Zeichnen angelegt wird.</p>
<ul>
<li>Der Ebenenbereich führt sie auf: Deaktivieren Sie sie, um die Zeichnung auszublenden, auf dem Bildschirm und im Druck, wie es andere
PDF-Programme tun, die Ebenen anzeigen.</li>
<li>Erneutes Zeichnen darauf, während sie ausgeblendet ist, blendet sie wieder ein.</li>
</ul>
<h3 id="drawing-3">Unterscheidung von Markierungen</h3>
<p>Vier Dinge zeigen es:</p>
<ul>
<li>ihre eigene Registerkarte und ihre eigene Ebene;</li>
<li>die Kennzeichnung <b>Seiteninhalt: ändert die Seite selbst</b> in den Eigenschaften, für ihre Werkzeuge und für das, was
sie gezeichnet haben;</li>
<li>eine <b>orange</b> Auswahl, wenn Objekte bearbeiten oder der CAD-Modus sie auswählt (die anderen Linien
und Formen der Seite erscheinen blau);</li>
<li>außerdem geben die Eigenschaften an, dass sie auf der Ebene KanzonasPDF drawing liegt.</li>
</ul>
<h3 id="drawing-4">Nachträglich ändern</h3>
<p class="where">Objekte bearbeiten (Umschalt+O), auch unter Zeichnung &gt; Bearbeiten</p>
<p>Es ist die eigene Zeichnung der Seite, daher wirkt <b>Objekte bearbeiten</b> darauf wie auf alle anderen
Linien der Seite:</p>
<ul>
<li>auswählen, verschieben, Größe ändern, drehen, löschen und kopieren;</li>
<li>Linienfarbe, Füllfarbe, Linienbreite, Linienstil und Pfeilspitzen in den Eigenschaften ändern;</li>
<li>mit Ganz vorne, Nach vorne, Nach hinten oder Ganz hinten anordnen;</li>
<li>mit den eigenen Linien der Zeichnung gruppieren (jede behält ihre Ebene innerhalb der Gruppe) und die Gruppierung
aufheben.</li>
</ul>
<p>Sie steht nicht in der Markierungsliste und kann nicht reduziert werden: Sie ist bereits Teil der Seite.</p>
<h3 id="drawing-5">In Zeichnung umwandeln</h3>
<p class="where">Zeichnung &gt; Konvertieren; Werkzeuge &gt; Zeichnen &gt; In Zeichnung umwandeln; das Kontextmenü
einer Markierung</p>
<ol>
<li>Wählen Sie Form- und Linienmarkierungen aus (Rechtecke, Ellipsen, Kreise, Wolken, Polygone, Linien, Pfeile,
Polylinien, Bögen und Stiftstriche).</li>
<li>Wählen Sie <b>In Zeichnung umwandeln</b>.</li>
</ol>
<p>Sie werden zu Seitenzeichnung auf der Ebene KanzonasPDF drawing, sehen genau so aus wie zuvor und sind
keine Markierungen mehr. Messungen, Notizen, Stempel, Textfelder, Legendenfelder und Hervorhebungen bleiben
Markierungen.</p>
<h3 id="drawing-6">Rückgängig</h3>
<p>Jede gezeichnete Form ist ein Schritt, ebenso jedes In Zeichnung umwandeln. Speichern behält sie bei, und die
wieder geöffnete Datei enthält sie auf ihrer Ebene.</p>


<h2 id="properties">Farben, Rahmen und Stile</h2>
<p class="intro">Der Eigenschaftenbereich legt Farbe, Breite, Füllung, Deckkraft und weitere Einstellungen von
Markierungen fest: der ausgewählten oder der nächsten, die ein Werkzeug erstellt. Der Werkzeugkasten hält Ihre
Lieblingsstile einen Klick entfernt bereit.</p>
<h3 id="properties-panel">Der Eigenschaftenbereich</h3>
<p class="shortcut">F6</p>
<p class="where">Ansicht &gt; Eigenschaftenbereich; Werkzeuge &gt; Eigenschaftenbereich; Registerkarte Markieren, Gruppe
Stile; Registerkarte Ansicht, Gruppe Bereiche</p>
<p>Was er ändert, hängt davon ab, was gewählt ist:</p>
<ul>
<li>Ist ein Werkzeug aktiv, legt er dessen <b>Standardstil</b> fest, für das nächste Mal gespeichert. Der
Titel des Bereichs lautet <b>Rechteck: Standardstil</b> auf einem gelborangen Band (die nächsten, die Sie
mit dem Werkzeug erstellen).</li>
<li>Ist eine Markierung ausgewählt, ändert er <b>diese Markierung</b>. Der Titel lautet <b>Ausgewählt:
Rechteck</b> auf einem blauen Band (die Markierung auf der Seite).</li>
</ul>
<p>Er legt die Linienfarbe fest, die Füllung (oder <b>Keine Füllung</b>), <b>Kein Rahmen</b> für Felder und Formen,
die Textfarbe, Linienbreite, Schriftgrad, Pfeilspitzen, Wolkenrand und Deckkraft.</p>
<p>Der Schieberegler <b>Deckkraft</b> wird angewendet, wenn Sie ihn loslassen, auf seine Leiste klicken oder die Pfeiltasten
darauf drücken. Bildmarkierungen, auch in den grauen Bereich neben einer Seite eingefügte Aufnahmen, haben ebenfalls eine
Deckkraft.</p>
<h3 id="properties-1">Was Sie gerade gezeichnet haben, ist ausgewählt</h3>
<p>Es bleibt ausgewählt, während sein Werkzeug gewählt bleibt, sodass Sie seine Farbe, Breite oder Deckkraft
sofort in den Eigenschaften ändern können. Ziehen Sie erneut, um das nächste zu zeichnen (dieses ist dann das
ausgewählte).</p>
<p>Klicken Sie auf eine leere Stelle oder drücken Sie Esc, um die Auswahl aufzuheben; die Eigenschaften legen dann wieder den Stil des
Werkzeugs fest.</p>
<p class="tip">Im CAD-Modus wird, wie in AutoCAD, das Gezeichnete nicht ausgewählt.</p>
<h3 id="properties-2">Als Standard festlegen</h3>
<p class="where">Rechtsklick auf eine Markierung &gt; Als Standard festlegen</p>
<p>Der Stil der Markierung wird zum Standardstil ihres Werkzeugs, für die nächsten, die Sie mit diesem
Werkzeug erstellen (wie Set as Default in Bluebeam).</p>
<h3 id="properties-4">Deckkraft der Füllung</h3>
<p class="where">Eigenschaftenbereich, für Textfelder, Legendenfelder, Rechtecke, Ellipsen, Kreise,
Polygone, Wolken, Fläche, Umfang und Volumen</p>
<p>Wie deckend die Füllung ist, von 100 (deckend) bis 0 (keine). Umriss und Text behalten die
<b>Deckkraft</b>.</p>
<p>Die Füllung wird mit beiden zusammen gezeichnet: Eine Deckkraft der Füllung von 50 bei einer Markierung mit einer Deckkraft von 50 ist zu
einem Viertel deckend. Sie wird in die Markierung selbst gezeichnet, sodass auch andere PDF-Viewer sie anzeigen.</p>
<h3 id="properties-lines">Pfeilspitzen und Linienstil</h3>
<p class="where">Eigenschaftenbereich, für Linie, Pfeil, Polylinie, Bogen und Kurve</p>
<ul>
<li><b>Pfeilspitze am Anfang</b> und <b>Pfeilspitze am Ende</b>: jede mit eigener Art (offen, geschlossen, umgekehrt,
Kreis, Quadrat, Raute, Balken oder keine), sodass eine Linie in beide Richtungen zeigen kann.</li>
<li><b>Pfeil in der Mitte</b> (offen oder geschlossen): auf halber Länge der Linie, in die Richtung zeigend, in der sie
gezeichnet wurde.</li>
<li><b>Linienstil</b>: durchgezogen, gestrichelt, gepunktet oder Strich-Punkt, die Striche so lang, wie die Linie
breit ist.</li>
</ul>
<p>Ist ein Ende geschlossen (gefüllt), wird auch ein Kreis, Quadrat oder eine Raute am anderen Ende gefüllt:
Eine PDF-Linie hat eine Füllfarbe für ihre Enden.</p>
<p class="tip">PDF kennt keine Pfeilspitze in der Mitte, daher wird der Pfeil in der Mitte in die Markierung selbst gezeichnet.
KanzonasPDF behält ihn bei, aber ein anderes Programm, das die Markierung aus ihren Einstellungen neu zeichnet, zeigt
die Linie ohne ihn.</p>
<h3 id="properties-6">Größe der Pfeilspitze</h3>
<p class="where">Eigenschaftenbereich, für Linien, Pfeile, Polylinien, Bögen, Kurven, Legendenfelder und
Bemaßungen</p>
<p>Skaliert die Pfeilspitzen, die anderen Linienenden und den Pfeil in der Mitte von 25% bis 500% der Größe,
die sich aus der Linienbreite ergibt (100%), sodass eine dünne Linie große Spitzen haben kann.</p>
<p>Andere PDF-Programme kennen ihre Enden; eines, das die Markierung aus ihren Einstellungen neu zeichnet, zeichnet sie
in der üblichen Größe.</p>
<h3 id="properties-7">Eine Farbe wählen</h3>
<p>Jede Farbschaltfläche und jeder Farbbefehl öffnet dasselbe Farbfenster: Eigenschaften, in Objekte bearbeiten
<b>Linienfarbe...</b>, <b>Füllfarbe...</b> und <b>Textfarbe...</b>, das Textbearbeitungsfeld,
<b>Lesezeichenfarbe...</b>, Wasserzeichen, Hintergrund und Stapelverarbeitung.</p>
<p>Über der üblichen Farbauswahl hat es zwei Reihen von Farbfeldern:</p>
<ul>
<li><b>Zuletzt verwendet</b>: die letzten 12 Farben, die Sie irgendwo in KanzonasPDF gewählt haben, die neueste zuerst (auch
nach einem Neustart noch da).</li>
<li><b>In diesem Dokument</b>: die Farben, die die Markierungen des geöffneten Dokuments verwenden (ihre Linien-, Füll- und
Textfarben), die meistverwendete zuerst.</li>
</ul>
<p>Klicken Sie auf ein Farbfeld, um seine Farbe zu wählen; zeigen Sie darauf, um ihren Wert zu sehen (#rrggbb). Jede Farbe, die Sie wählen,
aus einem Farbfeld oder aus der Farbauswahl, rückt an den Anfang von Zuletzt verwendet. Eine Reihe erscheint nur, wenn sie
Farben enthält (kein Dokument geöffnet: keine Reihe In diesem Dokument).</p>
<h3 id="properties-9">Standardwerte wiederherstellen</h3>
<p class="where">Eigenschaftenbereich, mit einem gewählten Werkzeug</p>
<p>Setzt das Werkzeug auf seinen ursprünglichen Stil zurück.</p>
<h3 id="properties-10">Werkzeugkasten</h3>
<p class="shortcut">F8</p>
<p class="where">Ansicht &gt; Werkzeugkasten; Registerkarte Markieren, Gruppe Stile; Registerkarte Ansicht, Gruppe Bereiche</p>
<p>Ihre Lieblingsstile für Markierungen, einen Klick entfernt. F8 oder die Schaltfläche öffnet ihn und schließt ihn, wenn er
angezeigt wird, wieder (liegt er hinter der Registerkarte Eigenschaften, wird er nach vorne geholt).</p>
<ol>
<li>Klicken Sie auf einen Eintrag.</li>
<li>Zeichnen Sie: Sie erhalten dieses Werkzeug mit dieser Farbe und Größe. Die normalen Einstellungen des Werkzeugs bleiben
unverändert.</li>
</ol>
<p>Anfangs enthält er einige fertige Einträge: rote Revisionswolke, gelbe und grüne Hervorhebung, roter
Pfeil, blaues Rechteck, rotes Notiz-Textfeld, gelbes Legendenfeld, Stempel GENEHMIGT und ABGELEHNT. Sie können sie umbenennen oder
löschen (Rechtsklick).</p>
<ul>
<li>Eigene speichern: Zeichnen und gestalten Sie eine Markierung, wählen Sie sie aus und klicken Sie auf <b>Hinzufügen</b> (ist keine Markierung
ausgewählt, speichert Hinzufügen die Einstellungen des gewählten Markierungswerkzeugs).</li>
<li><b>Mehr</b> &gt; Startwerkzeuge hinzufügen holt die fertigen Einträge zurück.</li>
<li><b>Mehr</b> &gt; Werkzeugkasten exportieren... und Werkzeugkasten importieren... teilen einen Werkzeugkasten mit
anderen.</li>
</ul>


<h2 id="rotate">Markierungen drehen</h2>
<p class="intro">Drehen Sie eine Form an ihrem runden Griff, oder geben Sie im Eigenschaftenbereich einen genauen Winkel
ein.</p>
<h3 id="rotate-handle">Mit dem runden Griff</h3>
<ol>
<li>Wählen Sie eine Form aus.</li>
<li>Ziehen Sie den <b>runden Griff</b> darüber. Im CAD-Modus: darauf klicken, bewegen, klicken.</li>
</ol>
<p>Halten Sie Umschalt gedrückt für 15&deg;-Schritte.</p>
<h3 id="rotate-angle">Um einen genauen Winkel</h3>
<p class="where">Eigenschaftenbereich &gt; Drehung</p>
<p>Geben Sie unter <b>Drehung</b> einen Winkel ein (gegen den Uhrzeigersinn).</p>
<p class="tip">Textfelder und Legendenfelder drehen sich in 90&deg;-Schritten (eine Einschränkung von
PDF-Textfeldern).</p>


<h2 id="arrange">Ausrichten, verteilen und anordnen</h2>
<p class="intro">Richten Sie Elemente aus, verteilen Sie sie gleichmäßig, legen Sie sie vor oder hinter andere,
gruppieren und spiegeln Sie sie. Es können Markierungen sein oder die eigenen Linien, Formen, Bilder und
Texte der Seite.</p>
<h3 id="arrange-align">Ausrichten</h3>
<p class="where">Menü Anordnen; Registerkarte Anordnen, Gruppe Ausrichten; Registerkarte CAD, Gruppe Bearbeiten; die Symbolleiste Anordnen
bei den klassischen Symbolleisten</p>
<ol>
<li>Wählen Sie zwei oder mehr Elemente aus.</li>
<li>Wählen Sie <b>Linksbündig ausrichten</b>, <b>Horizontal zentrieren</b>, <b>Rechtsbündig ausrichten</b>, <b>Oben
ausrichten</b>, <b>Vertikal zentrieren</b> oder <b>Unten ausrichten</b>.</li>
</ol>
<p>Die Elemente können jeder Art und gemischt sein: Markierungen sowie die eigenen Linien, Formen, Bilder und
Texte der Seite, ausgewählt mit Objekte bearbeiten oder einem Auswahlrahmen im CAD-Modus. Text der Seite wird nur verschoben (sein Rahmen
behält seine Größe). Die ganze Änderung ist ein Strg+Z.</p>
<h3 id="arrange-1">Ausrichten relativ zu</h3>
<p class="where">Anordnen &gt; Ausrichten relativ zu; Registerkarte Anordnen, Gruppe Ausrichten an; die Dropdownliste in der
Symbolleiste Anordnen</p>
<p>Woran die Elemente ausgerichtet werden:</p>
<ul>
<li><b>An zuerst ausgewählter ausrichten</b> (Standard)</li>
<li><b>An zuletzt ausgewählter ausrichten</b></li>
<li><b>An gesamter Auswahl ausrichten</b></li>
<li><b>An Seite ausrichten</b></li>
</ul>
<p>Erste und letzte richten sich nach der Reihenfolge, in der Sie die Elemente ausgewählt haben, Markierungen und eigene Objekte der Seite
gleichermaßen. Die zuerst ausgewählte Markierung hat einen kräftigeren Umriss.</p>
<h3 id="arrange-2">Horizontal verteilen</h3>
<p class="where">Menü Anordnen; Registerkarte Anordnen, Gruppe Verteilen; Registerkarte CAD, Gruppe Bearbeiten</p>
<p><b>Horizontal verteilen</b> und <b>Vertikal verteilen</b> wirken auf drei oder mehr Elemente:
Sie machen die Abstände gleich, und die beiden äußeren bleiben, wo sie sind.</p>
<h3 id="arrange-3">In den Vordergrund</h3>
<p class="where">Menü Anordnen; Registerkarte Anordnen, Gruppe Reihenfolge; Registerkarte Zeichnung, Gruppe Reihenfolge; Registerkarte CAD, Gruppe
Bearbeiten</p>
<p>Vier Befehle ändern, welches Element über welchem gezeichnet wird:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasten</th><th>Befehl</th></tr>
<tr><td>Strg+Umschalt+]</td><td><b>In den Vordergrund</b></td></tr>
<tr><td>Strg+]</td><td><b>Eine Ebene nach vorne</b></td></tr>
<tr><td>Strg+[</td><td><b>Eine Ebene nach hinten</b></td></tr>
<tr><td>Strg+Umschalt+[</td><td><b>In den Hintergrund</b></td></tr>
</table>
<p>Sind Bilder oder Formen der Seite selbst ausgewählt (Werkzeug Objekte bearbeiten), ändern sie stattdessen deren
Reihenfolge auf der Seite (siehe <a href="#editobjects-9">Reihenfolge</a>).</p>
<h3 id="arrange-4">Gruppieren</h3>
<p class="shortcut">Strg+G</p>
<p class="where">Menü Anordnen; Registerkarte Anordnen, Gruppe Gruppe; das Kontextmenü</p>
<p><b>Gruppieren</b> macht die ausgewählten Markierungen zu einer Gruppe: Ein Klick auf eine davon wählt alle aus, sodass
sie gemeinsam verschoben, kopiert, im Stil geändert (Eigenschaften) und gelöscht werden. Auch Kopien sind eine Gruppe.</p>
<ul>
<li><b>Gruppierung aufheben</b> (Strg+Umschalt+G) macht sie wieder einzeln.</li>
<li>Werden darunter bereits gruppierte Gruppen gruppiert, entsteht eine größere Gruppe.</li>
<li>Ausrichten und Verteilen verschieben eine Gruppe als ein Element, sodass ihre Markierungen ihre Plätze darin behalten.</li>
</ul>
<p>Es ist die Gruppe nach PDF-Standard (eine Markierung als „Antwort auf“ die erste, von der Art Group), sodass auch Acrobat
sie zusammenhält; in anderen Programmen bleiben sie einzelne Markierungen.</p>
<p class="tip">Markierungen und eigene Objekte der Seite können keine gemeinsame Gruppe bilden (ein PDF hält beide getrennt):
Sind beide ausgewählt, bleibt Gruppieren ausgegraut, und seine QuickInfo nennt den Grund.</p>
<h3 id="arrange-drawing">Die eigene Zeichnung der Seite gruppieren</h3>
<p class="where">Werkzeug Objekte bearbeiten oder CAD-Modus; dann Anordnen &gt; Gruppieren, die Gruppe Gruppe der Registerkarte Zeichnung
oder das Kontextmenü</p>
<p>Sind Linien, Formen, Bilder und Text der eigenen Zeichnung der Seite ausgewählt, macht <b>Gruppieren</b>
sie zu einer Zeichnungsgruppe, der Art, als die CAD-Programme Blöcke exportieren. Ein Klick auf einen beliebigen Teil davon, auch auf ihren Text,
wählt sie ganz aus, und sie wird als ein Objekt verschoben, kopiert und gelöscht. Gruppierung aufheben zerlegt sie
wieder, und ihre Teile bleiben ausgewählt.</p>
<ul>
<li>Sie wird dort gezeichnet, wo das letzte ihrer Teile war, sodass etwas, das zwischen ihnen gezeichnet ist, darunter
zu liegen kommt.</li>
<li>Ihr Text wird in ihr in seiner eigenen Schriftart, Größe und Farbe neu geschrieben, wie beim Verschieben von Text; er
kann weiterhin gefunden und kopiert werden. Text bearbeiten ändert ihn weiterhin, aber eine so geänderte Zeile kommt
aus der Gruppe heraus (gruppieren Sie erneut, oder heben Sie zuerst die Gruppierung auf und gruppieren Sie danach).</li>
<li>Objekte auf verschiedenen Ebenen können eine Gruppe bilden: Jedes behält darin seine eigene Ebene, sodass das Ausschalten
einer Ebene im Ebenenbereich weiterhin nur die Objekte dieser Ebene ausblendet.</li>
<li>Objekte, die mit unterschiedlichem Beschneidungspfad gezeichnet sind (auf verschiedene Bereiche zugeschnitten), können keine Gruppe bilden, ebenso wenig Teile
einer getaggten Seite, die zu verschiedenen Tags gehören.</li>
</ul>
<p>Eine ausgewählte Gruppe erscheint als ein Rahmen, und die Eigenschaften benennen sie mit ihrem Inhalt, zum Beispiel
<b>Ausgewählt: Gruppe (31 Objekte)</b> (Objekte in enthaltenen Gruppen mitgezählt). Auch bei einer großen
Zeichnung geht das Gruppieren und Verschieben einer Gruppe schnell: Es arbeitet mit den bereits gelesenen Objekten.</p>
<h3 id="arrange-5">Horizontal spiegeln</h3>
<p class="where">Menü Anordnen; Registerkarte Anordnen, Gruppe Gruppe; das Kontextmenü</p>
<p><b>Horizontal spiegeln</b> und <b>Vertikal spiegeln</b> spiegeln die Auswahl links gegen rechts bzw. oben
gegen unten an ihrer Mitte, so wie die Seite angezeigt wird.</p>
<ul>
<li>Eine Gruppe wird als Ganzes gespiegelt (jeder Teil an seine gespiegelte Stelle).</li>
<li>Auch mit Objekte bearbeiten ausgewählte eigene Objekte der Seite werden gespiegelt.</li>
<li>Text bleibt richtig herum lesbar.</li>
</ul>
<p class="tip">Spiegeln im CAD-Modus macht dasselbe an einer beliebigen Linie, die Sie anklicken.</p>


<h2 id="objects">Objektbereich und Sperren</h2>
<p class="intro">Listen Sie die Markierungen einer Seite auf, wählen Sie eine aus, die von anderen verdeckt ist, ändern Sie ihre
Reihenfolge und sperren oder verbergen Sie sie einzeln.</p>
<h3 id="objects-0">Objektbereich</h3>
<p class="where">Ansicht &gt; Objektbereich; Registerkarte Ansicht, unter dem Pfeil der Gruppe Bereiche; sein Symbol in
der Bereichsleiste</p>
<p>Alle Markierungen der aktuellen Seite, von vorne (oben in der Liste) nach hinten.</p>
<ul>
<li>Klicken Sie auf eine Zeile, um diese Markierung auszuwählen, auch wenn sie vollständig von anderen verdeckt ist;
Strg/Umschalt+Klick wählt mehrere aus.</li>
<li><b>Ganz nach vorne</b>, <b>Nach oben</b>, <b>Nach unten</b> und <b>Ganz nach hinten</b> ändern die Stapelreihenfolge.</li>
</ul>
<p>Die letzte Zeile, <b>Seiteninhalt</b>, ist das ursprüngliche PDF selbst. Sein Text und seine Zeichnung sind keine
einzelnen Objekte, die Sie auswählen können (ein CAD-Plan kann über 100.000 Linienstücke enthalten).</p>
<p class="tip">Verwenden Sie Text bearbeiten für den Text der Seite und die Registerkarte Ebenen für CAD-Ebenen.</p>
<h3 id="objects-1">Spalte Sperren</h3>
<p class="shortcut">Strg+L</p>
<p class="where">Anordnen &gt; Auswahl sperren; Registerkarte Anordnen, Gruppe Sperren; die Spalte Sperren des
Objektbereichs</p>
<p>Eine gesperrte Markierung verhält sich, als wäre sie Teil der Seite. Sie kann nicht angeklickt, verschoben, ausgewählt
oder radiert werden, und Ziehen darauf beginnt stattdessen einen Auswahlrahmen oder eine neue Markierung.</p>
<p>Deaktivieren Sie Sperren (oder verwenden Sie <b>Anordnen &gt; Alle Markierungen entsperren</b>), um sie wieder zu bearbeiten.</p>
<p class="tip">Die Sperre ist das standardmäßige PDF-Kennzeichen „gesperrt“, daher beachten auch Acrobat und PDF-XChange
sie.</p>
<h3 id="objects-2">Spalte Anzeigen</h3>
<p>Deaktivieren Sie Anzeigen, um eine einzelne Markierung auszublenden. Sie bleibt in der Datei.</p>
<p class="tip">Das Deaktivieren von Markierungen anzeigen im Menü Überprüfen blendet alle aus.</p>


<h2 id="stamps">Stempel</h2>
<p class="intro">Versehen Sie eine Seite mit einem Stempel mit einem Wort wie GENEHMIGT, Ihrem eigenen Text oder Bild oder einem Stempel,
den Sie beim Platzieren ausfüllen.</p>
<h3 id="stamps-tool">Werkzeug Stempel</h3>
<p class="shortcut">M</p>
<p class="where">Werkzeuge &gt; Markierungen &gt; Stempel; Registerkarte Start, Gruppe Einfügen; Registerkarte Markieren, Gruppe Legendenfeld &amp;
Stempel; Registerkarte CAD, Gruppe Markieren</p>
<ol>
<li>Wählen Sie <b>Stempel</b>.</li>
<li>Wählen Sie in den Eigenschaften einen Stempel (GENEHMIGT, ENTWURF, ...), oder geben Sie Ihren eigenen Text ein.</li>
<li>Klicken Sie, um ihn zu platzieren.</li>
</ol>
<p><b>Alt+Mausrad</b> vor dem Klick macht den Stempel größer oder kleiner, wie eine Unterschrift.</p>
<p>Ein Stempel zeigt höchstens 200 Zeichen seines Texts, ein ausfüllbarer Stempel höchstens 20 Zeilen.</p>
<h3 id="stamps-1">Meinen Namen hinzufügen</h3>
<p><b>Meinen Namen hinzufügen</b> und <b>Datum hinzufügen</b> sind getrennte Kontrollkästchen in den Eigenschaften. Werden sie
bei einem platzierten Stempel geändert, wird er neu gezeichnet (ein erneut hinzugefügtes Datum zeigt das heutige Datum).</p>
<h3 id="stamps-2">Bildstempel hinzufügen...</h3>
<p class="where">Eigenschaften, mit gewähltem Werkzeug Stempel</p>
<p>Fügt Ihr eigenes Bild (PNG, JPG oder BMP) der Stempelliste hinzu.</p>
<h3 id="stamps-3">Ausfüllbare Stempel</h3>
<ol>
<li>Wählen Sie in der Stempelliste <b>Ausfüllbar: Bestell-Nr. / Bestelldatum</b> oder <b>Ausfüllbar: Anforderungs-Nr. /
Einreichungsdatum</b>.</li>
<li>Klicken Sie, um ihn zu platzieren.</li>
<li>Geben Sie die Nummer und das Datum in das Feld ein, das danach fragt. Das Datum ist anfangs das heutige, im
Datumsformat unter Einstellungen &gt; Sie.</li>
</ol>
<p>Doppelklicken Sie auf einen platzierten Stempel, um seinen Inhalt zu ändern; seine Größe passt sich an. Sein Kommentartext (in der
Markierungsliste, ihrer CSV-Datei und anderen PDF-Programmen) lautet etwa „Bestell-Nr. PO-4471, Bestelldatum
10/26/2026“.</p>


<h2 id="legends">Legenden</h2>
<p class="intro">Ein Rahmen, der die Arten von Markierungen auf einer Seite oder im Dokument auflistet, mit einem Muster
jeder Art, ihrer Anzahl und ihren gemessenen Summen. Er hält sich selbst auf dem neuesten Stand.</p>
<h3 id="legends-0">Legende</h3>
<p class="where">Werkzeuge &gt; Markierungen &gt; Legende; Registerkarte Markieren, Gruppe Legendenfeld &amp; Stempel; Registerkarte CAD,
unter dem Pfeil von Stempel</p>
<ol>
<li>Wählen Sie <b>Legende</b>.</li>
<li>Klicken Sie dorthin, wo ihre obere linke Ecke hinkommt, oder ziehen Sie einen Rahmen auf, um ihre Breite festzulegen (ihr Text wird
passend skaliert).</li>
</ol>
<p>Wie in Bluebeam platziert sie einen Rahmen, der die verwendeten Arten von Markierungen auflistet. Jede Zeile enthält:</p>
<ul>
<li>ein kleines Muster im eigenen Stil dieser Markierung (Farbe, Linienbreite, Füllung, Wolke,
Pfeilspitze...);</li>
<li>ihre Beschriftung: den Namen des Werkzeugs oder den Betreff der Markierung, falls sie einen hat (wie Markierungen aus Bluebeam
oft), den Gruppennamen einer Zählung oder das Wort eines Stempels;</li>
<li>ihre Anzahl.</li>
</ul>
<p>Markierungen einer Art in verschiedenen Stilen (rote Wolken und blaue Wolken) erhalten je eine eigene Zeile.
Messungen zeigen außerdem ihre Gesamtlänge, -fläche oder ihr Gesamtvolumen, in den Einheiten der Seite (<b>Messen &gt;
Maßstab festlegen...</b>).</p>
<h3 id="legends-1">Sie aktualisiert sich selbst</h3>
<p>Werden Markierungen hinzugefügt, geändert oder gelöscht, ändert sich die Legende als Teil derselben Änderung:
Strg+Z nimmt die Markierung und die Aktualisierung der Legende zusammen zurück, und Wiederholen stellt beide wieder her.</p>
<p>Sie zählt nie sich selbst oder eine andere Legende, keine ausgeblendeten Markierungen, Schwärzungsmarkierungen,
Unterschriftsplatzhalter und auch nicht die Antworten und Prüfstatus eines Kommentarverlaufs (sie gehören zu der Markierung,
auf die sie antworten).</p>
<p>Beim Anwenden von Schwärzungen wird sie aus den verbleibenden Markierungen neu gezeichnet (siehe
<a href="#sign-7">Schwärzung</a>).</p>
<h3 id="legends-2">Optionen</h3>
<p class="where">Eigenschaftenbereich: vor dem Platzieren festlegen, mit gewähltem Werkzeug Legende, oder bei einer
ausgewählten Legende</p>
<ul>
<li><b>Titel</b>: anfangs Legende; leer für keinen.</li>
<li><b>Markierungen aus</b>: <b>Diese Seite</b> oder <b>Ganzes Dokument</b> (alle Seiten, die Summen in
den Einheiten dieser Seite).</li>
<li><b>Anzahl anzeigen</b> und <b>Messsummen anzeigen</b>.</li>
<li><b>Textgröße</b>, <b>Rahmen</b> und dessen Farbe, die Füllung und die Textfarbe.</li>
</ul>
<p>Sie lässt sich wie jede Markierung verschieben, in der Größe ändern (ihr Text wächst oder schrumpft mit dem Rahmen), kopieren, sperren und
rückgängig machen. Sie ist eine Standard-Stempelmarkierung mit eigenem Erscheinungsbild, sodass andere PDF-Programme sie so anzeigen und drucken,
wie sie hier aussieht, und <b>Überprüfen &gt; Kommentare reduzieren...</b> macht sie zu einem Teil der Seite.</p>


<h2 id="images">Bilder und angehängte Dateien</h2>
<p class="intro">Fügen Sie ein Bild oder eine SVG-Zeichnung in die Seite ein, oder hängen Sie eine beliebige Datei an (ein Video, eine
Tabelle, ein Foto), damit sie im PDF mitreist.</p>
<h3 id="images-0">Werkzeug Bild</h3>
<p class="where">Werkzeuge &gt; Markierungen &gt; Bild; Registerkarte Start, Gruppe Einfügen; Registerkarte CAD, unter dem Pfeil von
Stempel</p>
<ol>
<li>Wählen Sie <b>Bild</b>.</li>
<li>Ziehen Sie einen Rahmen auf, oder klicken Sie, um das Bild in seiner natürlichen Größe zu platzieren.</li>
<li>Wählen Sie ein Bild (PNG, JPEG, BMP, GIF, TIFF) oder eine SVG-Zeichnung.</li>
</ol>
<p>In einem Rahmen wird es unter Beibehaltung seiner Proportionen eingepasst. Das Bild wird in seiner
ursprünglichen Qualität und Dateigröße in das PDF eingebettet und wird Teil der Seite selbst, wie bei Bild hinzufügen in Acrobat:
PDF-Viewer können es nicht verschieben oder löschen.</p>
<p>Eine SVG-Datei wird als ihre eigenen Linien, Formen und Texte eingefügt, scharf bei jedem Zoom, als eine Gruppe in <b>Objekte
bearbeiten</b> (Gruppierung aufheben zerlegt sie in ihre Formen). Ein Bild, auf das eine SVG-Datei nur verweist, in einer anderen
Datei, wird weggelassen.</p>
<ul>
<li>Verschieben, skalieren, drehen oder löschen Sie es mit <b>Objekte bearbeiten</b> (Umschalt+O), wie in Acrobat und
PDF-XChange.</li>
<li>Für ein Bild, das eine verschiebbare Markierung bleibt, verwenden Sie <b>Bildstempel hinzufügen...</b> mit dem Werkzeug
Stempel.</li>
<li>Platzierte Unterschriften, Initialen und Datumsangaben sind auf dieselbe Weise Teil der Seite.</li>
</ul>
<h3 id="images-1">Werkzeug Datei anhängen</h3>
<p class="where">Werkzeuge &gt; Markierungen &gt; Datei anhängen; Registerkarte Start, Gruppe Einfügen; Registerkarte Markieren, Gruppe Legendenfeld
&amp; Stempel</p>
<ol>
<li>Wählen Sie <b>Datei anhängen</b>.</li>
<li>Klicken Sie dorthin, wo das Büroklammersymbol hin soll.</li>
<li>Wählen Sie eine beliebige Datei, etwa ein Video, eine Tabelle oder ein Foto.</li>
</ol>
<p>Die Datei wird in das PDF eingebettet und reist so mit ihm. <b>Doppelklicken Sie auf das Symbol</b>, um
die Datei in dem Programm zu öffnen, das Ihr Computer dafür verwendet (Videos werden in Ihrem normalen Videoplayer abgespielt).
Adobe Acrobat, Bluebeam und PDF-XChange können sie ebenfalls öffnen.</p>
<p>Videos werden nicht in der Seite abgespielt: Das funktioniert nur in wenigen PDF-Readern, daher ist das Anhängen der
zuverlässige Weg, ein Video mit einem PDF zu versenden.</p>
<p class="tip">Große Dateien machen das PDF um ebenso viel größer (ab 50 MB werden Sie gewarnt).</p>
<h3 id="images-3">Anlagen</h3>
<p class="where">Dokument &gt; Anlagen...; Registerkarte Seiten, unter dem Pfeil der Gruppe Dokument</p>
<p>Alle an dieses PDF angehängten Dateien, auch von anderen Programmen hinzugefügte. <b>Öffnen</b>, <b>Speichern
unter...</b>, <b>Gehe zu</b> ihrer Seite oder <b>Löschen</b>.</p>
<p>Zu Ihrer Sicherheit fragt Öffnen zuerst nach und öffnet nur gängige Dokumente, Bilder, Audio, Video und
Zeichnungen (PDF, Text, Word/Excel/PowerPoint ohne Makros, Bilder, MP3/MP4, DWG/DXF...). Alles
andere, auch Programme, Skripte, Webseiten und Office-Dateien mit Makros, wird nicht geöffnet.</p>
<p class="tip">Um eine Datei zu öffnen, die Öffnen ablehnt, verwenden Sie Speichern unter und öffnen Sie sie selbst, wenn Sie ihr vertrauen. Unter
Windows werden geöffnete Kopien als aus dem Internet heruntergeladen gekennzeichnet, sodass Windows und Office sie mit
derselben Vorsicht behandeln.</p>


<h2 id="editobjects">Die eigenen Objekte des PDFs bearbeiten</h2>
<p class="intro">Wählen Sie die Bilder, Formen und den Text aus, die Teil der Seite selbst sind
(keine Markierungen darauf), und verschieben, skalieren, drehen, formatieren, kopieren oder löschen Sie sie.</p>
<h3 id="editobjects-tool">Werkzeug Objekte bearbeiten</h3>
<p class="shortcut">Umschalt+O</p>
<p class="where">Werkzeuge &gt; Objekte bearbeiten; Registerkarte Start, Gruppe Werkzeuge; Registerkarte Zeichnung, Gruppe Bearbeiten; Registerkarte CAD,
Gruppe Auswählen</p>
<ol>
<li>Wählen Sie <b>Objekte bearbeiten</b>.</li>
<li>Zeigen Sie auf ein Objekt, um seinen Umriss zu sehen.</li>
<li>Klicken Sie, um es auszuwählen.</li>
</ol>
<p>Wie „Edit content“ in Bluebeam wirkt es auf die Bilder (Logos, Fotos, Scans) und Vektorformen
(Linien, Rechtecke, Kreise, Kurven, gefüllte Flächen, CAD-Linien), die Teil der Seite
selbst sind, nicht auf Markierungen. Im CAD-Mausmodus erfasst es auch die auf der Zeichnung gezeichneten Markierungen (siehe
<a href="#cad">CAD-Modus</a>).</p>
<p>Linien werden in einem Abstand von wenigen Pixeln erfasst; eine gefüllte Form an jeder Stelle in ihrem Inneren.</p>
<p class="tip">Außerhalb des CAD-Modus zeigt ein Klick auf die falsche Art von Objekt in der Statusleiste an, welches Werkzeug
es erfasst: <b>Auswählen</b> bei den eigenen Linien oder Bildern der Seite, <b>Objekte bearbeiten</b> bei einer
Markierung.</p>
<h3 id="editobjects-1">Text</h3>
<p>Der eigene Text der Seite (von Ihnen hinzugefügter Text und der Text des PDFs) wird absatzweise
ausgewählt: Klicken Sie auf ein Wort, um seinen Absatz auszuwählen. Alles, was Sie in einem Zug hinzugefügt haben, wird zusammen ausgewählt.</p>
<ul>
<li>Ein Auswahlrahmen erfasst Text nur, wenn sich keine Bilder oder Formen darin befinden, sodass ein Rahmen um
ein Zeichnungsdetail dessen Linien auswählt, nicht seine Beschriftungen.</li>
<li>Strg+Klick fügt Text zu einer Auswahl hinzu.</li>
<li>Drücken Sie <b>Entf</b> (oder die Rücktaste), oder klicken Sie mit der rechten Maustaste &gt; <b>Löschen</b>, um ihn zu entfernen.</li>
<li>Ziehen Sie ihn, um ihn zu verschieben (Hervorhebungen und andere Markierungen darauf werden mit verschoben).</li>
<li>Wo möglich, wird er so verschoben, wie das PDF ihn geschrieben hat, in seinen eigenen Schriften, sodass eine Formel ihre Symbole behält.</li>
<li>Auf eine Schattierung oder ein gefülltes Feld verschoben, bleibt er davor.</li>
<li>Kopieren, Ausschneiden, Einfügen und Duplizieren (Strg+C, Strg+X, Strg+V, Strg+D) kopieren ihn mit seinen Formatierungen als
Seitentext, auch auf eine andere Seite oder in ein anderes Dokument (siehe <a href="#clipboard">Kopieren, Ausschneiden und
Einfügen</a>).</li>
</ul>
<p>Im Mausmodus <b>CAD</b> funktioniert das Auswählen stattdessen wie in AutoCAD: Ein blaues Fenster (von links nach
rechts) erfasst die Linien, Texte, Bilder und Markierungen, die vollständig darin liegen, ein grüner Kreuzungsrahmen (von rechts
nach links) alles, was er berührt, Text und Linien zusammen. Klicks, Rahmen und Lassos erweitern die
Auswahl, Umschalt nimmt Objekte heraus, Esc hebt sie auf, und die Befehle der Registerkarte CAD ändern sie (siehe
<a href="#cad">CAD-Modus</a>).</p>
<p>Text wird hier nicht skaliert, gedreht oder in der Reihenfolge verändert: Ändern Sie seine Wörter, Schriftart und Größe mit Text
bearbeiten. Bilder und Linien darunter bleiben erhalten.</p>
<p class="tip">Überlappt anderer Text ihn so eng, dass einige seiner Buchstaben mit entfernt würden,
fragt KanzonasPDF zuerst nach.</p>
<p><b>Gescannte Seiten:</b> Der auf einem Scan erkannte Text (OCR) wird hier, auch im CAD-Modus, als
die Wörter erfasst, die Sie im Scan sehen.</p>
<ul>
<li>Der Mauszeiger zeigt ihre Umrisse; ein Klick, ein Rahmen oder ein Lasso erfasst sie.</li>
<li>Werden sie allein verschoben oder gelöscht, werden auch die Wörter im Scan verschoben oder entfernt, wie mit Text bearbeiten (siehe
<a href="#edittext-13">Gescannte Seiten</a>).</li>
<li>Werden sie zusammen mit dem Bild des Scans erfasst (ein Rahmen um das ganze Blatt), werden sie unverändert mit ihm
verschoben.</li>
<li>Ihre Farbe, Schriftart und Größe ändern Sie mit Text bearbeiten, nicht hier.</li>
</ul>
<p>Anderer unsichtbarer Text, etwa die durchsuchbare Kopie des Texts einer CAD-Zeichnung, wird nicht ausgewählt: Ein
Klick dort erfasst die gezeichneten Linien.</p>
<h3 id="editobjects-2">Gruppen</h3>
<p>Eine Zeichnungsgruppe, die die Seite als ein Stück platziert (reduzierte Markierungen und Stempel werden zu solchen Gruppen, und
manche Programme exportieren eine ganze Zeichnung als eine), wird als ein Objekt ausgewählt, verschoben, skaliert, gedreht, gelöscht und
in der Reihenfolge verändert, wie in Acrobat und PDF-XChange. Ein Klick auf Text innerhalb einer Gruppe wählt
die Gruppe aus.</p>
<p>Eine Gruppe, die die ganze Seite ausfüllt, wird nicht per Klick erfasst (sonst würde bei jedem Klick auf leeres Papier
das ganze Blatt erfasst): Ziehen Sie einen Auswahlrahmen um die Seite, um sie auszuwählen.</p>
<ul>
<li>Rechtsklick &gt; <b>Gruppieren</b> (Strg+G) macht die ausgewählten Linien, Formen, Bilder, Texte
und Gruppen zu einer Gruppe (siehe <a href="#arrange-drawing">Die eigene Zeichnung der Seite gruppieren</a>).</li>
<li>Klicken Sie mit der rechten Maustaste auf eine Gruppe &gt; <b>Gruppierung aufheben</b>, um sie aufzulösen: Sie sieht gleich aus, aber ihre Formen
und Bilder werden zu einzelnen Objekten, die Sie einzeln auswählen können, und ihr Text lässt sich mit
Text bearbeiten ändern.</li>
<li>Eine Gruppe, die nur eine andere Gruppe enthält (wie viele Programme sie schreiben), wird in einem Schritt aufgelöst;
eine Gruppe mit Gruppen darin enthält diese nach einem Gruppierung aufheben weiterhin.</li>
</ul>
<h3 id="editobjects-3">Mehrere gleichzeitig</h3>
<ul>
<li>Strg+Klick fügt ein Objekt hinzu oder entfernt es.</li>
<li>Ziehen Sie von einer leeren Stelle aus einen Rahmen, um alles auszuwählen, was vollständig darin liegt (Strg+Ziehen erweitert die
Auswahl). In CAD-Zeichnungen besteht eine „Form“ oft aus vielen einzelnen Linien, daher ist ein Rahmen der schnellste
Weg, sie zu erfassen.</li>
</ul>
<p><b>Über mehrere Seiten:</b> Was auf einer Seite ausgewählt ist, bleibt ausgewählt (blau gestrichelt umrandet), während
Sie die Auswahl auf einer anderen Seite erweitern. Löschen entfernt alles in einem Schritt (ein Rückgängig holt alles
zurück), und die anderen Befehle (Verschieben, die Pfeiltasten, Kopieren, Eigenschaften...) wirken auf die Auswahl
auf der aktuellen Seite. Ein einfacher Klick beginnt von vorn.</p>
<h3 id="editobjects-move">Verschieben, skalieren und drehen</h3>
<p><b>Verschieben:</b> Ziehen Sie die Auswahl. Die Formen folgen dem Mauszeiger (kein leerer Rahmen), und
Text bewegt sich als er selbst und hinterlässt seine alte Stelle leer, sodass er beim Ziehen nicht kopiert aussieht. Die
Seite selbst ändert sich erst beim Loslassen, sodass sich auch eine große Gruppe flüssig ziehen lässt. Lassen Sie über
einer anderen Seite los, wird sie dorthin verschoben (ihr Umriss zeigt, wo sie landet); mit Auswählen gezogene Markierungen verhalten sich
ebenso.</p>
<p><b>Skalieren:</b> Ziehen Sie einen Eckziehpunkt, um die Größe unter Beibehaltung der Proportionen zu ändern (halten Sie Umschalt gedrückt, um
frei zu dehnen), oder einen Seitenziehpunkt, um sie breiter oder höher zu machen. Beim Skalieren einer Form wird auch ihre
Linienstärke skaliert. Im CAD-Modus wird ein Ziehpunkt angeklickt, bewegt und erneut angeklickt (siehe
<a href="#cad">CAD-Modus</a>).</p>
<p><b>Drehen:</b> Ziehen Sie den <b>runden Ziehpunkt</b> darüber. Die Auswahl dreht sich um ihre Mitte, der Winkel wird
in der Statusleiste angezeigt, und mit Umschalt dreht sie sich in Schritten von 15&deg;. Um sie um einen genauen Winkel zu drehen, klicken Sie mit der rechten Maustaste
&gt; <b>Um einen Winkel drehen...</b> und geben die Gradzahl ein (gegen den Uhrzeigersinn, wie die Drehung einer Markierung;
-90 dreht sie um eine Vierteldrehung im Uhrzeigersinn).</p>
<p>Der Bereich <b>Eigenschaften</b> zeigt den Winkel ebenfalls:</p>
<ul>
<li>Ein einzelnes Bild oder eine Gruppe zeigt seine <b>Drehung</b>: Geben Sie einen Winkel ein, und es wird auf diesen gedreht.</li>
<li>Linien und Formen oder mehrere Objekte haben keinen eigenen Winkel, daher wird <b>Drehen
um</b> angezeigt: wie weit sie seit dem Auswählen gedreht wurden. Geben Sie eine Zahl ein, oder ändern Sie sie mit den
Pfeilen in Schritten von 5&deg;, und sie werden um die Differenz gedreht; eine neue Auswahl beginnt bei 0.</li>
</ul>
<p class="tip">Text wird verschoben, nicht gedreht, daher hat eine Auswahl mit Text keinen runden Ziehpunkt
(Drehen im CAD-Modus lässt Text ebenso an seiner Stelle).</p>
<h3 id="editobjects-5">Linienbreite</h3>
<p class="where">Bereich Eigenschaften, wenn Linien oder Formen mit Umriss ausgewählt sind (Objekte
bearbeiten oder CAD-Modus)</p>
<p>Er zeigt ihre Breite, wie sie auf der Seite gezeichnet sind, in Punkt (leer, wenn sie sich unterscheiden). Geben Sie eine Breite ein und
drücken Sie Enter, oder ändern Sie sie mit den Pfeilen, und sie werden in dieser Breite gezeichnet. Jede Änderung ist ein Schritt, den
Rückgängig zurücknimmt; der Rest der Seite bleibt unverändert.</p>
<p>Es ist die Breite auf der Seite, unabhängig davon, in welchem Maßstab eine Linie in der Zeichnung gezeichnet ist.</p>
<p class="tip">Um vorübergehend alle Linien dünn zu sehen, ohne die Datei zu ändern, verwenden Sie <b>Ansicht &gt; Linienstärken
anzeigen</b>.</p>
<h3 id="editobjects-style">Farben, Linienstil und Pfeilspitzen</h3>
<p class="where">Bereich Eigenschaften, neben Linienbreite, für dieselbe Auswahl</p>
<ul>
<li><b>Linienfarbe</b> (Linien und Umrisse) und <b>Füllfarbe</b> (gefüllte Formen), wie die Zeichnung
sie hat.</li>
<li><b>Linienstil</b>: durchgezogen, gestrichelt, gepunktet, Strich-Punkt.</li>
<li>Für Linien (gerade Linien, Polylinien und Kurven, keine geschlossenen Formen): <b>Pfeilspitze am Anfang</b>, <b>Pfeilspitze am
Ende</b> und <b>Pfeil in der Mitte</b>: keine, offen oder geschlossen (ein umrandetes Dreieck).</li>
<li><b>Größe der Pfeilspitze</b>: von 25% bis 500% der Größe, die sich aus der Linienbreite ergibt (100%). Sie bleibt erhalten,
wenn sich die Linienbreite, der Linienstil oder die Pfeilspitzen ändern.</li>
</ul>
<p>Die Pfeilspitzen werden Teil der Linie: Sie werden mit ihr verschoben, gedreht und umgefärbt, und sie sind
so breit wie die Linie. Auf einer gestrichelten oder gepunkteten Linie werden sie trotzdem durchgezogen gezeichnet.</p>
<p>Jede Änderung ist ein Schritt, den Rückgängig zurücknimmt; mit keine werden die Pfeilspitzen wieder entfernt. Die
Werkzeuge Linie, Pfeil, Polylinie und Bogen der Registerkarte Zeichnung haben ebenfalls Größe der Pfeilspitze.</p>
<h3 id="editobjects-menu">Löschen und das Kontextmenü</h3>
<p>Entf (oder die Rücktaste) löscht die Auswahl. Esc hebt die Auswahl auf. Klicken Sie mit der rechten Maustaste auf die Auswahl
für:</p>
<ul>
<li>Ausschneiden, Kopieren, Einfügen und Duplizieren;</li>
<li>Gruppieren und Gruppierung aufheben (Gruppen);</li>
<li><b>Linienfarbe...</b>, <b>Füllfarbe...</b> und <b>Textfarbe...</b>;</li>
<li>Im Uhrzeigersinn drehen, Gegen den Uhrzeigersinn drehen und Um einen Winkel drehen... (nicht bei ausgewähltem
Text);</li>
<li>die Befehle für die Reihenfolge, Link hinzufügen... und Löschen;</li>
<li>bei einem einzelnen Bild Bild kopieren (Strg+V fügt es als Bildmarkierung ein) und Bild speichern
unter....</li>
</ul>
<h3 id="editobjects-8">Duplizieren</h3>
<p class="shortcut">Strg+D</p>
<p>Legt Kopien des ausgewählten Texts, der Bilder und Formen etwas nach rechts unten versetzt auf derselben
Seite ab, ausgewählt, sodass Sie sie an ihre Stelle ziehen können.</p>
<p><b>Kopieren</b> (Strg+C), <b>Ausschneiden</b> (Strg+X) und <b>Einfügen</b> (Strg+V) bringen sie auf eine andere Seite oder in ein anderes
Dokument (siehe <a href="#clipboard">Kopieren, Ausschneiden und Einfügen</a>).</p>
<h3 id="editobjects-9">Reihenfolge</h3>
<p class="where">Kontextmenü; Menü Anordnen</p>
<p>Wenn sich die eigenen Objekte der Seite gegenseitig verdecken, wählen Sie eines aus und verwenden Sie <b>In den Vordergrund</b>
(Strg+Umschalt+]), <b>Eine Ebene nach vorne</b> (Strg+]), <b>Eine Ebene nach hinten</b> (Strg+[) oder <b>In den
Hintergrund</b> (Strg+Umschalt+[).</p>
<ul>
<li>Vordergrund und Hintergrund bedeuten vor oder hinter allem auf der Seite, einschließlich des Texts der
Seite.</li>
<li>Eine Ebene nach vorne und nach hinten verschieben das Objekt am nächsten Objekt vorbei, das es überlappt.</li>
</ul>
<p>Das Objekt behält seine Farben, seinen Linienstil und seine Transparenz. War es an seiner alten Stelle auf einen Beschneidungsumriss zugeschnitten,
ist es das an seiner neuen Stelle nicht mehr.</p>
<h3 id="editobjects-notes">Gut zu wissen</h3>
<ul>
<li>Nur die ausgewählten Objekte ändern sich: Beim Verschieben, Skalieren und Drehen behalten sie ihren Platz in der
Zeichenreihenfolge (Text, der über ein Bild gedruckt ist, bleibt oben), ihre Farben und Linienstile, und
Bilder werden nicht neu komprimiert, sodass die Qualität nicht sinkt. Strg+Z macht jede Änderung rückgängig.</li>
<li>Eine Ausnahme: Text, eine Linie oder ein Umriss, der auf eine schattierte oder gefüllte Fläche verschoben wird,
die danach gezeichnet ist, kommt davor, damit er nicht darunter verschwindet. Eine gefüllte Form oder ein Bild behält
seinen Platz (es würde verdecken, worauf es landet); mit <b>In den Vordergrund</b> legen Sie es nach oben.</li>
<li>Objekte innerhalb eines gruppierten Objekts (ein Form-XObject; heben Sie zuerst die Gruppierung auf) und Beschneidungsumrisse
können mit diesem Werkzeug nicht ausgewählt werden.</li>
<li>Bei sehr großen Zeichnungen dauert der erste Klick auf eine Seite einen Moment, während die Seite
gelesen wird.</li>
</ul>


<h2 id="edittext">Den eigenen Text des PDFs bearbeiten</h2>
<p class="intro">Ändern Sie die eigenen Wörter der Seite oder fügen Sie neue hinzu, mit einem einzigen Werkzeug: <b>Text bearbeiten</b>.
Was Sie eingeben, wird in die Seite selbst geschrieben, nicht als Markierung hinzugefügt.</p>
<h3 id="edittext-0">Neuer Text</h3>
<p class="shortcut">Strg+E</p>
<p class="where">Werkzeuge &gt; Text bearbeiten; Registerkarte Start &gt; Werkzeuge; Registerkarte CAD &gt; Bearbeiten</p>
<ol>
<li>Wählen Sie <b>Werkzeuge &gt; Text bearbeiten</b>.</li>
<li>Klicken Sie auf eine leere Stelle und schreiben Sie. Umschalt+Enter beginnt eine neue Zeile.</li>
<li>Drücken Sie Enter oder klicken Sie an eine andere Stelle, um abzuschließen.</li>
</ol>
<p>Ein Werkzeug ändert den Text der Seite und fügt ihr Text hinzu, sodass Sie nicht zwischen zwei Werkzeugen wechseln müssen. Der
Text wird in die Seite selbst geschrieben, wie mit „Text hinzufügen“ in Acrobat: PDF-Viewer können ihn nicht ändern, und
Text bearbeiten ändert ihn später. Neuer Text wird als ein Block gespeichert: Text bearbeiten öffnet ihn wieder vollständig
(siehe <a href="#edittext-2">Hinzugefügten Text bearbeiten</a>). Nur die verwendeten Buchstaben werden in der
Datei gespeichert.</p>
<p>Ist Text ausgewählt, hebt ein Klick auf eine leere Stelle nur die Auswahl auf; klicken Sie erneut, um dort
zu schreiben.</p>
<p>Ist Text bearbeiten gewählt und kein Text geöffnet, zeigt Eigenschaften <b>Neuer Text</b>: Wählen Sie dort die Schriftart
(jede installierte Schriftart, dazu Fett und Kursiv), die Größe und die Farbe.</p>
<ul>
<li>Der <b>Schriftgrad</b> und die <b>Schriftart</b> lassen sich auch während der Eingabe ändern: Sie ändern die
im Feld ausgewählten Wörter, oder alle, wenn keine ausgewählt sind, und werden sofort angezeigt.</li>
<li>Ihr nächster Text beginnt wieder in der Schriftart und Größe von Neuer Text.</li>
<li>Die Formatierungsschaltflächen über dem Feld formatieren einzelne Wörter, wie in Text bearbeiten (siehe
<a href="#edittext-6">Fett, kursiv, unterstrichen und Farbe für einzelne Wörter</a>).</li>
</ul>
<p class="tip">Text bearbeiten hat das Werkzeug Text hinzufügen (Umschalt+T) ersetzt, das ein eigenes
Werkzeug war.</p>
<h3 id="edittext-box">Das Eingabefeld</h3>
<p>Für neuen Text und für Text, der bearbeitet wird:</p>
<ul>
<li>Das Feld ist so breit wie das, was Sie eingeben, und wächst und schrumpft mit. Ziehen Sie einen Seitenziehpunkt des
Felds, um es schmaler zu machen, und die Wörter werden auf seine Breite umbrochen.</li>
<li>Es ist durchsichtig: Linien, Text und Markierungen der Seite darunter bleiben sichtbar, sodass Sie die Wörter
daran ausrichten können. Während Sie Text bearbeiten, wird dieser Text unter dem Feld von der Seite genommen.</li>
<li>Vergrößert eingegebener Text (siehe <a href="#edittext-small">Kleiner Text beim Herauszoomen</a>) steht in einem
weißen Feld, ebenso der von Text bearbeiten auf einem Zeichnungsblatt, das so umfangreich ist, dass sein Zeichnen einen Moment dauert. Dort
wird mit Objekte bearbeiten gezogener Text als Umriss bewegt und bleibt an seiner Stelle, bis Sie loslassen.</li>
</ul>
<h3 id="edittext-small">Kleiner Text beim Herauszoomen</h3>
<p>Auf einem ganz angezeigten Zeichnungsblatt wird Text, der beim aktuellen Zoom zu klein zum Lesen wäre, ob neu oder bearbeitet,
vergrößert in einem Feld direkt unter seiner Stelle eingegeben. Eine Vorschau in seiner tatsächlichen Größe, mit dünnem gestricheltem
Umriss, zeigt genau, wohin er kommt.</p>
<p>Ziehen Sie das Feld, um den Text zu verschieben; die Vorschau folgt.</p>
<h3 id="edittext-1">Text mit Text bearbeiten auswählen, verschieben und kopieren</h3>
<p class="where">Das Werkzeug Text bearbeiten; Rechtsklick auf ausgewählten Text</p>
<p>Text funktioniert wie die Textfelder in PowerPoint:</p>
<ul>
<li>Ein <b>Klick</b> auf Text wählt ihn als ein Stück aus, seinen Absatz oder alles, was Sie in einem Zug
hinzugefügt haben, mit einem Umriss darum. Eigenschaften zeigt seine Schriftart, Größe und Formatierung; dort geändert,
ändern sie den ausgewählten Text.</li>
<li>Strg+Klick fügt Text zur Auswahl hinzu, und ein von einer leeren Stelle aus aufgezogener Rahmen wählt den Text
darin aus.</li>
<li><b>Drücken Sie darauf und ziehen Sie</b>, um ihn zu verschieben: Der Text selbst folgt dem Mauszeiger, und seine alte Stelle
ist leer.</li>
<li>Esc oder ein Klick auf eine leere Stelle hebt die Auswahl auf (ist nichts ausgewählt, gibt ein Klick dort
neuen Text ein, siehe <a href="#edittext-0">Neuer Text</a>).</li>
<li>Ein <b>Doppelklick</b> öffnet den Text, um darin zu schreiben (siehe unten); Rechtsklick &gt;
<b>Text bearbeiten</b> bewirkt dasselbe.</li>
</ul>
<p>Diese Befehle wirken darauf wie bei Objekte bearbeiten (siehe <a href="#clipboard">Kopieren, Ausschneiden und Einfügen</a>), auch
über das Kontextmenü:</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasten</th><th>Befehl</th></tr>
<tr><td>Strg+C</td><td><b>Kopieren</b></td></tr>
<tr><td>Strg+X</td><td><b>Ausschneiden</b></td></tr>
<tr><td>Strg+V</td><td><b>Einfügen</b>, an der Mausposition</td></tr>
<tr><td>Strg+D</td><td><b>Duplizieren</b></td></tr>
<tr><td>Entf</td><td><b>Löschen</b></td></tr>
</table>
<h3 id="edittext-2">Hinzugefügten Text bearbeiten</h3>
<ol>
<li>Doppelklicken Sie mit dem Werkzeug Text bearbeiten auf eine beliebige Zeile von Text, den Sie hinzugefügt (oder mit Objekte
bearbeiten eingefügt) haben. Der gesamte Text wird geöffnet, mit dem Cursor auf dem angeklickten Wort.</li>
<li>Geben Sie Ihre Änderungen ein.</li>
<li>Drücken Sie Enter.</li>
</ol>
<p>Das Feld hat die Breite, auf die seine Wörter umbrochen werden (so breit wie seine Zeilen, wenn sie nicht umbrochen wurden), mit seinen
Zeilenumbrüchen (Umschalt+Enter) und jedem Wort in seiner eigenen Formatierung. Enter schreibt ihn als einen Block zurück, ab
der Stelle, an der er begann, auf dieselbe Breite umbrochen: Wiederholtes Bearbeiten, Speichern und erneutes Öffnen der
Datei verschieben ihn nicht.</p>
<ul>
<li>Ziehen Sie einen Seitenziehpunkt, um die Breite zu ändern, oder den Umriss, um ihn zu verschieben.</li>
<li>Alt+Doppelklick bearbeitet weiterhin eine einzelne Zeile.</li>
<li>Mit Objekte bearbeiten verschoben, bleibt er ein Block.</li>
<li>Eine Schwärzung, die über einige seiner Wörter angewendet wird, macht den Rest zu gewöhnlichem Text der Seite.</li>
</ul>
<p class="tip">Mit KanzonasPDF 1.9 oder früher oder mit anderen Programmen hinzugefügter Text wird wie
bisher bearbeitet: als Absatz oder als Zeile.</p>
<h3 id="edittext-3">Schriftart oder Größe einer Zeile ändern</h3>
<ol>
<li>Doppelklicken Sie mit dem Werkzeug Text bearbeiten auf die Zeile. Eigenschaften zeigt die Formatierung des Texts an der
Cursorposition.</li>
<li>Ändern Sie dort <b>Schriftgrad</b>, <b>Fett</b> oder <b>Kursiv</b>. Die Änderung gilt für die
im Feld ausgewählten Wörter (sie bleiben ausgewählt) oder für den gesamten Text, wenn nichts ausgewählt ist.</li>
<li>Drücken Sie Enter, mit oder ohne Änderung des Texts.</li>
</ol>
<p>Oder klicken Sie einmal auf die Zeile, und Eigenschaften ändert sie vollständig. Eine dort gewählte Schriftart gilt für die
ganze Zeile.</p>
<p>Die Auswahl gilt nur für diese Zeile: Die nächste Zeile, die Sie öffnen, behält wieder ihre eigene Schriftart und Größe
(<b>Schriftart der Zeile beibehalten</b> / <b>Größe der Zeile beibehalten</b>).</p>
<p class="tip">Vor dem Öffnen einer Zeile gewählt, gehören Schriftart oder Größe zu Neuer Text, für den Text, den Sie
hinzufügen.</p>
<h3 id="edittext-4">Text löschen</h3>
<p class="shortcut">Entf</p>
<ol>
<li>Klicken Sie mit dem Werkzeug Text bearbeiten auf den Text.</li>
<li>Drücken Sie Entf (oder klicken Sie mit der rechten Maustaste darauf &gt; <b>Löschen</b>).</li>
</ol>
<p>Oder wählen Sie ihn mit dem Werkzeug Objekte bearbeiten aus und drücken Sie Entf (siehe
<a href="#editobjects">Die eigenen Objekte des PDFs bearbeiten</a>).</p>
<p>Der ganze Absatz wird entfernt, alle Zeilen, die Sie in einem Zug hinzugefügt haben; Bilder und Linien darunter bleiben erhalten.
Strg+Z holt ihn zurück.</p>
<h3 id="edittext-5">Einen Absatz bearbeiten</h3>
<ol>
<li>Wählen Sie das Werkzeug Text bearbeiten (Strg+E). Der gestrichelte Umriss unter dem Mauszeiger zeigt, was ein
Doppelklick bearbeitet: einen ganzen Absatz oder eine Zeile (halten Sie Alt für eine Zeile gedrückt).</li>
<li>Doppelklicken Sie an eine beliebige Stelle in einem Absatz. Der ganze Absatz wird in einem Feld seiner Breite geöffnet, mit
dem Cursor auf dem angeklickten Wort.</li>
<li>Schreiben Sie. Die Wörter werden beim Tippen neu umbrochen, wie in Word; Umschalt+Enter beginnt einen neuen Absatz.</li>
<li>Drücken Sie Enter.</li>
</ol>
<p>Der Absatz wird in seiner Schriftart, Größe, Farbe und seinem Zeilenabstand neu geschrieben. Er behält:</p>
<ul>
<li>seine Ausrichtung: links, rechts, zentriert oder Blocksatz;</li>
<li>eine eingerückte erste Zeile (Einzug) oder eine ausgerückte (der hängende Einzug eines nummerierten Absatzes);</li>
<li>die Nummer oder das Aufzählungszeichen eines Listenelements an seiner Stelle (sein Text wird neu geschrieben);</li>
<li>die eigene Formatierung jedes Worts, über die Bearbeitung und den Neuumbruch hinweg: Schriftart, Größe, fett, kursiv,
Farbe, unterstrichen und durchgestrichen. Das Feld zeigt sie wie auf der Seite.</li>
</ul>
<p>Ein am Zeilenende durch Trennstrich geteiltes Wort wird wieder zusammengefügt, wenn das Wörterbuch das ganze
Wort kennt (Spezi-/fikation); ein Wort mit Bindestrich (selbst-/verdichtend) behält seinen Bindestrich.</p>
<p>Ziehen Sie einen Seitenziehpunkt, um ihn breiter oder schmaler zu machen, oder den Umriss, um ihn zu verschieben. Links darauf werden
mit verschoben; in die Seite gezeichnete Hervorhebungen und Unterstreichungen bleiben, wo sie waren, da sich die Wörter
innerhalb des Absatzes verschoben haben.</p>
<p class="tip">Ein Absatz, der länger wird, wächst nach unten; er schiebt das Darunterliegende nicht nach unten.
Stößt er dadurch an anderen Text oder reicht er über den unteren Seitenrand hinaus, meldet die Statusleiste das (Strg+Z
macht es rückgängig).</p>
<h3 id="edittext-6">Fett, kursiv, unterstrichen und Farbe für einzelne Wörter</h3>
<p class="where">Die Schaltflächen über dem Feld, während der Bearbeitung; Eigenschaften</p>
<ol>
<li>Wählen Sie während der Bearbeitung (eines Absatzes, einer Zeile oder von neuem Text) Wörter aus.</li>
<li>Klicken Sie auf eine Schaltfläche über dem Feld. Klicken Sie erneut darauf, um die Formatierung zu entfernen.</li>
</ol>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasten</th><th>Befehl</th></tr>
<tr><td>Strg+B</td><td><b>Fett</b></td></tr>
<tr><td>Strg+I</td><td><b>Kursiv</b></td></tr>
<tr><td>Strg+U</td><td><b>Unterstreichen</b></td></tr>
<tr><td>Strg+]</td><td><b>Größerer Text</b>, jeweils um einen Punkt</td></tr>
<tr><td>Strg+[</td><td><b>Kleinerer Text</b>, jeweils um einen Punkt</td></tr>
</table>
<p>Die anderen Schaltflächen:</p>
<ul>
<li><b>Durchgestrichen</b>.</li>
<li><b>Textfarbe</b>.</li>
<li><b>Texthintergrund</b> (ab): die Wörter in der Seite selbst hervorgehoben (siehe
<a href="#kinds">Markierung oder Seiteninhalt</a>).</li>
</ul>
<p>Eine Zeile mit größeren Wörtern rückt so weit nach unten, wie diese es brauchen, sodass sie nicht an die Zeile darüber stoßen.
Eine Formatierung, die alle ausgewählten Wörter haben, wird gedrückt angezeigt. Ist nichts ausgewählt, legt eine Schaltfläche die Formatierung
für das als Nächstes Eingegebene fest. Neben einem Wort eingegebener Text übernimmt dessen Formatierung; in ein leeres
Feld eingegebener Text übernimmt die Hauptformatierung des Absatzes.</p>
<p>Eigenschaften bewirkt dasselbe, während das Feld geöffnet ist: <b>Fett</b>, <b>Kursiv</b>,
<b>Unterstreichen</b>, <b>Durchgestrichen</b>, <b>Schriftgrad</b>, <b>Textfarbe</b> und <b>Texthintergrund</b> (und bei neuem Text <b>Schriftart</b>) ändern die ausgewählten Wörter, die ausgewählt bleiben, oder
den gesamten Text im Feld, wenn nichts ausgewählt ist. Eigenschaften zeigt die Formatierung der ausgewählten
Wörter. Sie ändern nicht die eigenen Einstellungen des Werkzeugs für den nächsten Text.</p>
<h3 id="edittext-bold">Fette und kursive Schriftarten</h3>
<p>Fett und kursiv behalten die Schriftart der Zeile:</p>
<ul>
<li>Der echte Fett- oder Kursivschnitt derselben Familie wird verwendet, wenn er in das PDF eingebettet oder auf
diesem Computer installiert ist (Arial Bold zu Arial, Times New Roman Italic zu Times New Roman...).</li>
<li>Ist er weder eingebettet noch installiert, wird genau dieselbe Schriftart dicker (fett) oder schräg (kursiv) gezeichnet, wie es Word
bei einer Schriftart ohne Fett- oder Kursivschnitt tut.</li>
<li>Nur Zeichen, die die Schriftart überhaupt nicht darstellen kann, gehen an eine andere Schriftart, jeweils ein ganzes Wort.</li>
</ul>
<p class="tip">Um bei einem in einer fetten Schriftart geschriebenen Wort Fett zu entfernen, ist der normale Schnitt dieser Schriftart nötig
(eingebettet oder installiert); ohne ihn bleibt das Wort fett.</p>
<h3 id="edittext-underline">Unterstreichungs- und Durchstreichungslinien</h3>
<p>Unterstreichungen und Durchstreichungslinien werden in der Farbe der Wörter in die Seite gezeichnet, eine Linie pro
Textzeile. Sie werden mit ihren Wörtern verschoben und neu umbrochen, wenn der Absatz erneut bearbeitet wird.</p>
<p>Eine dünne Linie, die direkt unter (oder durch) eine Wortfolge gezeichnet und genauso lang ist, so wie der PDF-Export von Word
Unterstreichungen schreibt, wird als deren Unterstreichung gelesen. Eine längere Linie, ein Tabellenrahmen oder eine Linie eines
Schriftfelds bleibt, wo sie ist.</p>
<h3 id="edittext-7">Was als Absatz gilt</h3>
<p>Zeilen einer Größe, untereinander mit gleichmäßigem Zeilenabstand, an einer Seite ausgerichtet (oder
zentriert), die wie Fließtext umbrochen sind.</p>
<ul>
<li>Ein Absatz endet an seiner kurzen letzten Zeile, sodass nummerierte Schritte und Absätze ohne Abstand
dazwischen jeweils eigene Absätze sind.</li>
<li>Eine Zeile, die mit einer Nummer oder einem Aufzählungszeichen beginnt („2.“, „(b)“, „1.Drehen“, ein Symbol als Aufzählungszeichen), beginnt einen
neuen.</li>
</ul>
<p>Alles andere wird zeilenweise bearbeitet:</p>
<ul>
<li>einzelne Zeilen;</li>
<li>Zeichnungsbeschriftungen, Schriftfelder und Bemaßungstext;</li>
<li>Tabellen- und Listenzellen;</li>
<li>eine Spalte neben einer anderen Spalte;</li>
<li>eine Überschrift (ihre Größe unterscheidet sich vom Text darunter);</li>
<li>Listenelemente, jedes für sich (auch eine Liste einzeiliger Elemente mit gezeichneten Aufzählungszeichen, bei der
jede Zeile ein eigener Satz ist);</li>
<li>gescannter und seitlich gedrehter Text sowie gedrehte Seiten.</li>
</ul>
<h3 id="edittext-8">Eine Zeile bearbeiten</h3>
<ol>
<li><b>Alt+Doppelklick</b> auf eine Zeile bearbeitet nur diese Zeile, auch innerhalb eines Absatzes. Der Cursor
steht dort, wo Sie geklickt haben, und die Zeile erhält einen gestrichelten Umriss mit Ziehpunkten, wie ein ausgewähltes
Objekt.</li>
<li>Geben Sie die Änderung ein. Umschalt+Enter beginnt eine neue Zeile.</li>
<li>Drücken Sie Enter (oder klicken Sie an eine andere Stelle), um abzuschließen, oder Esc, um abzubrechen.</li>
</ol>
<ul>
<li>Ziehen Sie den Umriss, um den Text zu verschieben; ziehen Sie einen Ziehpunkt, um die Breite zu ändern, auf die der Text umbrochen wird (die
Buchstaben behalten ihre Größe).</li>
<li>Speichern, Schließen des Dokuments, Rückgängig oder ein Seitenwechsel schließen eine laufende Bearbeitung ebenfalls ab, sodass eingegebener
Text nie verloren geht.</li>
<li>Seitlich gedrehter Text (auf der Seite gedreht oder auf einer gedrehten Seite) wird in einem aufrechten Feld über der
Mitte der Zeile geöffnet, damit er sich leicht eingeben lässt, mit dem Cursor an der angeklickten Stelle der Zeile; der
Text bleibt nach dem Abschließen auf der Seite gedreht.</li>
<li>Hervorhebungen, Unterstreichungen, Durchstreichungen, Kommentare und Notizzettel auf dieser Zeile werden mit ihr verschoben.</li>
<li>Wörter, die die Seite unsichtbar zeichnet (die Wörter einer OCR-Ebene in einer Zeile, ein verborgenes Wort), bleiben unsichtbar,
wenn ihre Zeile oder ihr Absatz bearbeitet, gezogen, mit <b>Bearbeiten &gt; Text ersetzen...</b> geändert oder
mit einer Zeichnung verschoben wird; das Feld zeigt sie blass. Durchscheinende Wörter behalten ihre Deckkraft.</li>
</ul>
<p><b>Drücken Sie auf Text und ziehen Sie</b>, um ihn zu verschieben, ohne ihn zu öffnen: Sein Absatz wird verschoben, so wie ein Klick
ihn auswählt, und sein Text und seine Schriftart bleiben unverändert, ebenso die Formatierung und Unterstreichung jedes Worts.</p>
<p class="tip">Eine Zeile auf einer Seite, die noch nicht angewendete Schwärzungsmarkierungen enthält, kann erst bearbeitet werden, wenn Sie
diese anwenden oder entfernen.</p>
<h3 id="edittext-characters">Welche Schriftart verwendet wird</h3>
<p>Für den Text, den Sie eingeben oder bearbeiten:</p>
<ul>
<li>Die Originalschriftart wird verwendet, wenn sie eingebettet oder installiert ist und jedes eingegebene Zeichen
enthält.</li>
<li>Andernfalls die nächstliegende Standardschriftart oder, für Zeichen, die diese nicht darstellen können (Griechisch wie
&Omega; &Delta;, Symbole, Chinesisch und andere Schriften), eine integrierte Unicode-Schriftart.</li>
<li>Hat keine Schriftart ein Symbol, das Sie eingegeben haben oder das aus dem PDF stammt (ein Minuszeichen, ein Durchmesserzeichen, ein
unsichtbares schmales Leerzeichen...), wird eine umfassendere installierte Schriftart wie Segoe UI versucht, dann ein ähnlich aussehendes Zeichen
verwendet (- für das Minuszeichen, &Oslash; für das Durchmesserzeichen, ein normales Leerzeichen für ein unsichtbares).</li>
<li>Kontrollkästchen und Aufzählungszeichen eines Word-Dokuments in Wingdings bleiben, was sie sind: in Wingdings geschrieben,
wenn diese installiert ist, sonst als dasselbe Symbol in einer anderen Schriftart (&#10065; für sein Kästchen), nie als der
Buchstabe, unter dem Word sie speichert (ein „q“).</li>
<li>Zeichen, die sich überhaupt nicht schreiben lassen, etwa Emojis, werden in einer Meldung genannt, und nichts wird
geändert.</li>
</ul>
<p>Nur die verwendeten Buchstaben werden gespeichert, sodass Dateien klein bleiben. Die Statusleiste zeigt an, welche Schriftart
verwendet wurde.</p>
<h3 id="edittext-12">Arabisch, Persisch, Urdu und Hebräisch</h3>
<p>Von rechts nach links geschriebener Text wird wie jeder andere Text bearbeitet, verschoben und hinzugefügt: Die Buchstaben werden
so verbunden, wie die Sprache sie verbindet, und jeder Absatz erhält seine Richtung von seinem ersten Buchstaben,
der eine hat.</p>
<ul>
<li>Ein persischer Absatz liest sich von rechts nach links und ist rechtsbündig. Während Sie tippen, wächst das Feld
nach links: Das rechte Ende der Zeile bleibt, wo es ist, wie später auf der Seite.</li>
<li>Ein englischer Absatz mit einigen arabischen Wörtern darin liest sich von links nach rechts, die arabischen Wörter in ihrer
eigenen Reihenfolge.</li>
</ul>
<p>Um einen Absatz in die andere Richtung umzustellen, klicken Sie während der Bearbeitung mit der rechten Maustaste hinein und aktivieren oder deaktivieren Sie
<b>Von rechts nach links</b> (das Menü enthält den Befehl nur bei Text mit solchen Buchstaben).</p>
<p>Solcher Text wird so kopiert und von Suchen gefunden, wie Sie ihn eingegeben haben.</p>
<h3 id="edittext-13">Gescannte Seiten</h3>
<p>Eine gescannte Seite ist ein Bild des Papiers mit erkanntem Text darüber, aus der OCR Ihres Scanners
oder von <b>Werkzeuge &gt; Text erkennen (OCR)...</b>. Text bearbeiten, Suchen und Ersetzen und das Verschieben einer Zeile ändern
auch das Bild:</p>
<ul>
<li>Die alten Wörter werden mit der Farbe des Papiers überdeckt.</li>
<li>Der neue Text wird passend zum Scan geschrieben. KanzonasPDF zeichnet die alten Wörter in jeder Standardschriftart
und in gängigen installierten Schriftarten (Arial, Calibri, Times New Roman, Courier New und andere),
normal, fett und kursiv, vergleicht sie mit den gescannten Buchstaben und verwendet die ähnlichste, in der
Größe und auf der Grundlinie, die passen, in der Tintenfarbe des Scans (grau, blau...).</li>
<li>Schmale oder breite Buchstaben, etwa die schmalen Großbuchstaben eines Datumsstempels, werden in der Schriftart
in ihrer eigenen Höhe geschrieben, schmaler oder breiter gezogen, sodass die neue Zeile so lang ist wie die alte. Der Editor zeigt
den Text ebenfalls verschmälert, und die Statusleiste nennt die Breite („An den Scan angepasst: Helvetica Bold,
19 pt, 66% breit...“).</li>
<li>Der Editor öffnet sich in dieser Schriftart und Größe, und die Statusleiste nennt, woran angepasst wurde („An den
Scan angepasst: Helvetica Bold, 11 pt“). Eine in Eigenschaften gewählte Schriftart oder Größe hat weiterhin Vorrang.</li>
<li>Formularlinien unter dem Text und der Text der Zeilen darüber und darunter bleiben unverändert. Ein
Kontrollkästchen, mit dem der Text des Scans beginnt, bleibt im Bild, solange der neue Text noch
damit beginnt.</li>
</ul>
<p>Die neue Zeile ist echter Text: Suchen, Kopieren und Text bearbeiten funktionieren damit, und bei erneutem Bearbeiten bleibt
ihre Schriftart erhalten.</p>
<p class="tip">Die gescannte Schrift lässt sich nicht anhand eines Bilds benennen, daher ist das Ergebnis die ähnlichste
verfügbare Schriftart. Passt der erkannte Text nicht zu den Buchstaben (die OCR hat sie falsch gelesen), wird
Helvetica in der Größe der Buchstaben verwendet, und die Statusleiste meldet das.</p>


<h2 id="measure">Messen</h2>
<p class="intro">Messen Sie Längen, Flächen, Winkel und Volumen im Maßstab der Zeichnung, zählen Sie
Symbole, benennen Sie Räume und summieren Sie das Aufmaß in einer Übersicht oder einer Excel-Arbeitsmappe.</p>
<h3 id="measure-scale">Maßstab festlegen</h3>
<p class="where">Messen &gt; Maßstab festlegen...; Messen &gt; Maßband kalibrieren; Klick auf den Maßstab unter
Registerkarte Messen &gt; Seitenmaßstab oder in der Statusleiste</p>
<p>Legen Sie zuerst den Zeichnungsmaßstab fest, auf eine von zwei Arten:</p>
<ul>
<li><b>Messen &gt; Maßstab festlegen...</b>: Wählen Sie eine Vorgabe, etwa 1/4" = 1'-0" oder 1:100.</li>
<li><b>Messen &gt; Maßband kalibrieren</b> (Kalibrieren im Menüband): Ziehen Sie entlang eines bekannten
Maßes und geben Sie seine tatsächliche Länge ein.</li>
</ul>
<p>KanzonasPDF liest die auf dem Blatt angegebenen Maßstabsangaben (SCALE: 1/4" = 1'-0", 1" = 20', 1:50,
NTS, im Schriftfeld oder unter Detailtiteln). „Maßstab festlegen“ bietet sie als <b>Auf dem Blatt angegebener
Maßstab</b> an, bereits ausgewählt, wenn das Schriftfeld eine Angabe enthält, und die Statusleiste nennt die
Angabe des Blatts, solange kein Maßstab festgelegt ist.</p>
<p>Der Maßstab einer Seite bleibt bei ihr: Kopien, die mit Seiten duplizieren, Seiten kopieren und Einfügen,
Seiten extrahieren, Seiten aus Datei einfügen und Dateien kombinieren entstehen, behalten ihn.</p>
<h3 id="measure-page-scale">Der Maßstab der Seite</h3>
<p class="where">Registerkarte Messen &gt; Seitenmaßstab; rechts in der Statusleiste</p>
<p>Der Maßstab der aktuellen Seite ist immer zu sehen: in großer Schrift unter „Maßstab festlegen“ in der
Gruppe <b>Seitenmaßstab</b> der Registerkarte Messen (1/4" = 1'-0", 1:100...) und fett rechts in der
Statusleiste. Ein Klick auf eine der beiden Angaben öffnet „Maßstab festlegen“. Beide folgen der Seite, auf der
Sie sich befinden, und ändern sich, sobald ein Maßstab festgelegt, kalibriert oder rückgängig gemacht wird.</p>
<p>Eine Seite ohne Maßstab zeigt dort in Rot <b>Kein Maßstab festgelegt</b>, und ihre Messungen erfolgen in
Papiergröße (Zoll auf dem Blatt). Bei der ersten Messung auf einer solchen Seite (einmal pro Seite) erscheint
außerdem über der Seite ein Hinweisbalken, der darauf hinweist, mit einer Schaltfläche <b>Maßstab
festlegen...</b>; er verschwindet, sobald die Seite einen Maßstab erhält, oder über seine Schließen-Schaltfläche.</p>
<p class="tip">Zählung und Winkel hängen nicht vom Maßstab ab und rufen den Hinweisbalken nicht auf.</p>
<h3 id="measure-2">Maßstabsleiste anzeigen</h3>
<p class="where">Ansicht &gt; Maßstabsleiste anzeigen; Messen &gt; Maßstabsleiste anzeigen; das kleine Symbol neben
„Maßstab festlegen“ unter Registerkarte Messen &gt; Seitenmaßstab; Einstellungen &gt; Seiten und Anzeige</p>
<p>Zeichnet unten links auf jeder Seite, die einen Maßstab hat, eine grafische Maßstabsleiste: abwechselnd
schwarze und weiße Abschnitte mit runden Zahlen in den Einheiten der Zeichnung (0 5' 10' 15' 20' für Fuß und
Zoll, 0 1 2 3 4 m für Meter; Millimeter wechseln bei langen Strecken zu Metern).</p>
<ul>
<li>Sie wählt eine zum Zoom passende Länge und behält so beim Vergrößern und Verkleinern eine brauchbare
Größe.</li>
<li>Sie liegt auf einer eigenen Fläche und ist daher auf hellen wie dunklen Zeichnungen lesbar (dunkel im
Nachtmodus).</li>
<li>Sie erscheint nur auf dem Bildschirm: Sie wird nie gedruckt, exportiert oder in der Datei gespeichert.</li>
</ul>
<p>Ihre Auswahl wird gespeichert.</p>
<h3 id="measure-3">Maßstäbe aus Schriftfeldern lesen</h3>
<p class="where">Messen &gt; Maßstäbe aus Schriftfeldern lesen; Registerkarte Messen &gt; Maßstab &amp; Fang</p>
<p>Für einen ganzen Plansatz auf einmal: Jede Seite erhält den Maßstab, den ihr eigenes Schriftfeld angibt.
Seiten, die als nicht maßstäblich gekennzeichnet sind oder keine Angabe haben, bleiben unverändert und werden
aufgelistet.</p>
<p class="tip">Vertrauen ist gut, Kontrolle ist besser: Ein verkleinert gedrucktes Blatt (ein 24x36 auf
11x17-Papier) nennt weiterhin seinen ursprünglichen Maßstab, und nichts auf der Seite verrät es. Messen Sie
nach dem Lesen der Maßstäbe ein bekanntes Maß nach und verwenden Sie Maßband kalibrieren, wenn es abweicht.</p>
<h3 id="measure-4">Länge</h3>
<p class="shortcut">Umschalt+M</p>
<p class="where">Menü Messen; Registerkarte Messen &gt; Messen; Werkzeuge &gt; Messen</p>
<p>Die wichtigsten Messwerkzeuge:</p>
<ul>
<li><b>Messen &gt; Länge</b> (Umschalt+M): Ziehen Sie von Punkt zu Punkt.</li>
<li><b>Messen &gt; Polylinienlänge</b>: Klicken Sie Punkte entlang eines Pfads an, dann doppelklicken Sie oder
drücken Enter.</li>
<li><b>Messen &gt; Fläche</b> (Umschalt+A), mit ihrem Umfang: Klicken Sie auf die Ecken, dann doppelklicken Sie
oder drücken Enter.</li>
<li><b>Messen &gt; Zählung</b> (Umschalt+C): Klicken Sie auf jedes Element, in benannten Gruppen (siehe
<a href="#measure-7">Zählung</a>).</li>
</ul>
<p>Die Werte werden aktualisiert, wenn Sie die Markierung bearbeiten oder den Maßstab ändern.</p>
<h3 id="measure-5">Wandfläche aus einer Länge</h3>
<p class="where">Eigenschaften &gt; Höhe, für eine Länge oder Polylinienlänge</p>
<ol>
<li>Wählen Sie Länge oder Polylinienlänge (für die nächsten Längen) oder markieren Sie eine Länge.</li>
<li>Legen Sie ihre <b>Höhe</b> unter Eigenschaften fest, in der Maßstabseinheit der Seite (Fuß, wenn der Maßstab
in Fuß und Zoll ist). Anfangs steht sie auf „keine“.</li>
</ol>
<p>Mit einer Höhe zeigt die Messung zusätzlich die Wandfläche (Länge &times; Höhe: „Wandfläche
120.00 sq ft“), für Trockenbau, Anstrich, Dämmung oder Mauerwerk. Die Messungsübersicht und das Excel-Aufmaß
führen sie als eigene <b>Wandfläche</b> neben der Länge auf.</p>
<h3 id="measure-6">Fall- und Steigstrecken auf Trassen</h3>
<p class="where">Rechtsklick auf eine ausgewählte Polylinienlänge nahe einem ihrer Punkte</p>
<p>Für Leerrohre, Leitungen und Rohre kann eine Polylinienlänge die senkrechten Strecken mitzählen, die der
Grundriss nicht zeigt.</p>
<ol>
<li>Wählen Sie die Polylinienlänge aus.</li>
<li>Klicken Sie mit der rechten Maustaste nahe einem ihrer Punkte und wählen Sie <b>Fall- oder Steigstrecke
hinzufügen...</b>.</li>
<li>Geben Sie die senkrechte Länge ein (12'-6" oder eine Zahl in der Einheit der Seite).</li>
</ol>
<p>Jede wird an ihrem Punkt beschriftet („Senkrecht 10.00 ft“), und die Messung zeigt ihre Summe einschließlich
dieser Strecken („27.00 ft, einschließlich 2 Fallstrecken, 12.00 ft“). Die Messungsübersicht, das Excel-Aufmaß
und Legenden zählen die Summe.</p>
<ul>
<li>Klicken Sie erneut mit der rechten Maustaste nahe dem Punkt für <b>Diese Fallstrecke ändern...</b> oder
<b>Diese Fallstrecke entfernen</b>.</li>
<li>Sie bleiben an ihren Punkten, wenn die Trasse verschoben, kopiert oder gedreht wird.</li>
<li>Als Standard festlegen überträgt sie nicht auf die nächsten Polylinienlängen.</li>
</ul>
<h3 id="measure-7">Zählung</h3>
<p class="shortcut">Umschalt+C</p>
<p class="where">Messen &gt; Zählung; Registerkarte Messen &gt; Messen; Werkzeuge &gt; Messen</p>
<ol>
<li>Wählen Sie <b>Messen &gt; Zählung</b>.</li>
<li>Richten Sie sie unter Eigenschaften ein (siehe unten).</li>
<li>Klicken Sie auf jedes Element. Jeder Klick setzt eine Zählmarkierung mit der nächsten Nummer ihrer Gruppe.</li>
</ol>
<p>Bei ausgewähltem Werkzeug Zählung bietet Eigenschaften:</p>
<ul>
<li><b>Gruppe</b>: Wählen Sie eine der Gruppen des Dokuments oder geben Sie einen Namen ein, etwa Rauchmelder.
Die Zählmarkierungen einer Gruppe werden gemeinsam nummeriert und in der Messungsübersicht und in Legenden
gemeinsam summiert.</li>
<li><b>Neue Zählung</b>: die nächste Gruppe, Zählung 2 und folgende, deren erste Zählmarkierung die 1 ist, in
einer Farbe, die noch keine Gruppe des Dokuments hat; ändern Sie sie nach Belieben.</li>
<li><b>Nummern fortlaufend halten</b>, eingeschaltet, solange Sie es nicht ausschalten: Wird eine Zählmarkierung
gelöscht oder in eine andere Gruppe verschoben, wird der Rest ihrer Gruppe erneut 1, 2, 3... nummeriert, auf
allen Seiten, in einem Rückgängig-Schritt. Ausgeschaltet bleibt die Lücke, und die nächste Zählmarkierung
erhält die Nummer nach der höchsten.</li>
<li><b>Ebene</b>: die Ebene, auf der die Zählmarkierungen liegen: Wie in der Registerkarte Ebenen, Keine Ebene,
eine der Ebenen des Dokuments oder Neue Ebene...</li>
</ul>
<p>Wählen Sie eine Gruppe, die das Dokument bereits hat, erhalten die nächsten Zählmarkierungen Ebene, Farbe,
Textgröße und Deckkraft ihrer Zählmarkierungen, sodass eine Liste, zu der Sie zurückkehren, gleich aussieht. Die
gesetzten Zählmarkierungen werden nicht ausgewählt, daher zeigt Eigenschaften all dies weiterhin an, während Sie
klicken.</p>
<h3 id="measure-renumber">Zählmarkierungen ändern und neu nummerieren</h3>
<p>Eigenschaften zeigt außerdem Gruppe und Nummer der nächsten Zählmarkierung. Hat die Gruppe Lücken oder doppelte
Nummern (eine Zählmarkierung, die bei ausgeschaltetem Nummern fortlaufend halten oder in einem anderen PDF-Viewer
gelöscht wurde, eine doppelt eingegebene Nummer, eine Datei von vor 1.15.9), wird angegeben, welche („Nummern in
Zählung 1 – fehlend: 4, 9; mehrfach verwendet: 3“), mit <b>Neu nummerieren</b> daneben, um die Gruppe erneut
1, 2, 3... zu nummerieren (Strg+Z macht es rückgängig).</p>
<p>Um eine einzelne Zählmarkierung zu ändern, klicken Sie sie mit Auswählen an. Ändern Sie dann:</p>
<ul>
<li>ihre Gruppe (sie erhält die nächste Nummer der neuen Gruppe);</li>
<li>ihre <b>Nummer</b> (bei eingeschaltetem Nummern fortlaufend halten rücken die anderen ihrer Gruppe nach oben
oder unten, um Platz zu machen);</li>
<li>ihre Ebene, Farbe und Größe.</li>
</ul>
<p>Rechtsklick auf eine Zählmarkierung &gt; <b>Gruppe neu nummerieren</b> nummeriert ihre Gruppe lückenlos erneut
1, 2, 3...</p>
<p>Eine mit Duplizieren (Strg+D) oder Kopieren und Einfügen kopierte Zählmarkierung erhält die nächste Nummer
ihrer Gruppe, ebenso die Zählmarkierungen auf Seiten, die mit Seiten duplizieren oder mit Seiten kopieren und
Seiten nach Auswahl einfügen kopiert wurden. Mit Seiten ausschneiden ausgeschnittene und wieder eingefügte Seiten
behalten ihre Nummern, ebenso Seiten aus einem anderen Dokument, dessen Gruppen dieses Dokument nicht hat.</p>
<p>Eine ausgewählte Zählmarkierung zeigt einen gestrichelten Rahmen um sich und ihre Nummer (blaue Striche auf
Weiß, damit er auch auf einer blauen Zählmarkierung sichtbar ist).</p>
<h3 id="measure-8">Ähnliche suchen</h3>
<p class="where">Messen &gt; Ähnliche suchen; Registerkarte Messen &gt; Mehr</p>
<p>Zählt ein Symbol für Sie, wie VisualSearch in Bluebeam.</p>
<ol>
<li>Wählen Sie <b>Messen &gt; Ähnliche suchen</b>.</li>
<li>Ziehen Sie einen Rahmen eng um ein Symbol (eine Leuchte, eine Steckdose, einen Sprinklerkopf).</li>
<li>Wählen Sie, wo gesucht wird (<b>Diese Seite</b> oder alle Seiten: <b>Alle 12 Seiten</b> in einem
12-seitigen Dokument), die Zählgruppe unter <b>Zählen als</b> (eine neue wird angeboten, oder wählen Sie eine
des Dokuments), die <b>Empfindlichkeit</b> (50 bis 99 %, anfangs 80 %; niedriger findet mehr, auch mehr, was nicht
dasselbe ist) und ob es <b>Auch um eine Viertel-, halbe oder Dreivierteldrehung gedreht</b> gefunden werden
soll.</li>
<li>Klicken Sie auf <b>Suchen</b>.</li>
</ol>
<p>KanzonasPDF betrachtet jede Seite so, wie sie gezeichnet ist, ohne ihre Markierungen, eine Seite nach der
anderen. Ein Fenster zeigt den Fortschritt, und <b>Anhalten</b> bricht ab: Dann wird nichts gesetzt. Auf jeden
Treffer wird eine Zählmarkierung gesetzt, fortlaufend ab der höchsten Nummer der Gruppe nummeriert, als ein
Schritt.</p>
<ul>
<li>Ein Symbol, auf dem bereits eine Zählmarkierung der Gruppe liegt, wird nicht doppelt gezählt, Sie können
also mit einer anderen Empfindlichkeit erneut suchen.</li>
<li>Es funktioniert auch bei gescannten Zeichnungen; ein leerer Rahmen findet nichts.</li>
<li>Es vergleicht Bilder, daher wird ein in anderer Größe gezeichnetes Symbol nicht gefunden.</li>
</ul>
<p class="tip"><b>Prüfen Sie die Treffer, bevor Sie sie behalten</b>: Löschen Sie alle, die nicht das Symbol
sind, oder drücken Sie Strg+Z, um alle zurückzunehmen.</p>
<h3 id="measure-9">Bemaßung</h3>
<p class="shortcut">Umschalt+D</p>
<p class="where">Messen &gt; Bemaßung; Registerkarte Messen &gt; Mehr; Registerkarte CAD &gt; Messen</p>
<p>Wie die Bemaßung in Bluebeam und die ausgerichtete Bemaßung in AutoCAD.</p>
<ol>
<li>Wählen Sie <b>Messen &gt; Bemaßung</b>.</li>
<li>Klicken Sie auf die beiden zu messenden Punkte.</li>
<li>Bewegen Sie den Zeiger und klicken Sie dorthin, wo die Maßlinie liegen soll.</li>
</ol>
<p>Im Mausmodus Standard können Sie auch vom ersten zum zweiten Punkt ziehen und dann klicken.
Esc bricht ab.</p>
<p>Es werden zwei Maßhilfslinien von den Punkten gezeichnet, dazwischen eine Maßlinie mit Pfeilspitzen und die
Länge über der Linie, im Maßstab und in der Einheit der Seite, wie Länge sie misst. Der Text steht auch auf
gedrehten Seiten aufrecht.</p>
<ul>
<li>Ziehen Sie ihre Griffe, um sie zu ändern: die beiden gemessenen Punkte (neu gemessen) oder den Griff in der
Mitte der Maßlinie (näher an den Punkten oder weiter von ihnen entfernt).</li>
<li>Linienfarbe, Breite, <b>Pfeilspitze</b> (geschlossen, offen, Schrägstrich, Punkt oder keine) und Textgröße
finden Sie unter Eigenschaften.</li>
</ul>
<p>Es ist eine standardmäßige PDF-Maßlinie, daher zeigen andere PDF-Viewer sie ebenfalls an.</p>
<h3 id="measure-more">Winkel, Radius, Umfang und Volumen</h3>
<p class="where">Menü Messen; Registerkarte Messen &gt; Mehr; Werkzeuge &gt; Messen</p>
<ul>
<li><b>Messen &gt; Winkel</b>: Klicken Sie auf ein Ende, den Scheitelpunkt und dann das andere Ende; der Winkel
wird in Grad angezeigt.</li>
<li><b>Messen &gt; Radius</b>: Ziehen Sie vom Mittelpunkt eines Kreises zu seinem Rand; der Kreis wird gezeichnet
und Radius (R) und Durchmesser (&Oslash;) werden angezeigt.</li>
<li><b>Messen &gt; Umfang</b>: Klicken Sie auf die Ecken, dann doppelklicken Sie oder drücken Enter; die
Strecke rundherum wird angezeigt.</li>
<li><b>Messen &gt; Volumen</b>: Klicken Sie auf die Ecken der Fläche, dann doppelklicken Sie oder drücken Enter;
angezeigt wird Fläche &times; Tiefe. Legen Sie die <b>Tiefe</b> im Bereich Eigenschaften fest, in der
Maßstabseinheit der Seite (Fuß, wenn der Maßstab in Fuß und Zoll ist); eine Änderung aktualisiert die
ausgewählte Messung.</li>
</ul>
<h3 id="measure-11">Aussparung</h3>
<p class="where">Messen &gt; Aussparung; Registerkarte Messen &gt; Mehr; Rechtsklick auf eine ausgewählte Fläche oder
ein ausgewähltes Volumen &gt; Aussparung hinzufügen</p>
<p>Zieht eine Öffnung von einer Fläche oder einem Volumen ab, etwa einen Treppenschacht von einer Geschossfläche,
Fenster und Türen von einer Wand oder eine Stütze von einer Decke.</p>
<ol>
<li>Wählen Sie die Fläche oder das Volumen aus.</li>
<li>Wählen Sie <b>Messen &gt; Aussparung</b> oder Rechtsklick auf die Messung &gt; <b>Aussparung hinzufügen</b>.</li>
<li>Klicken Sie auf die Ecken der Öffnung, dann doppelklicken Sie oder drücken Enter. Zeichnen Sie so viele wie
nötig; jede gehört zu dieser Messung.</li>
</ol>
<p>Ist nichts ausgewählt, gehört eine Aussparung zu der Fläche oder dem Volumen, in dem sie gezeichnet wird.</p>
<p>Die Messung zeigt dann ihre <b>Netto</b>-Fläche (oder ihr Nettovolumen) mit einer Zeile, die angibt, was wovon
abgezogen wurde („2 Aussparungen von 1,200 sq ft“), und die Messungsübersicht und Legenden summieren die
Nettowerte.</p>
<ul>
<li>Aussparungen, die einander überlappen oder über den Rand der Messung hinausreichen, werden nur einmal
abgezogen, und nur dort, wo sie die Messung überdecken.</li>
<li>Ein Umriss, der sich selbst kreuzt (eine Ecke über eine andere Seite gezogen), misst alles, was er
ausfüllt.</li>
<li>Eine Aussparung ist Teil ihrer Messung: Sie wird mit ihr verschoben, kopiert, gespiegelt, rückgängig gemacht
und gespeichert, und die Füllung der Messung spart sie aus.</li>
<li>Um eine zurückzunehmen, Rechtsklick in sie hinein &gt; <b>Diese Aussparung entfernen</b> oder <b>Alle
Aussparungen entfernen</b>.</li>
</ul>
<p>Andere PDF-Viewer zeigen die Messung mit ihren Öffnungen und ihren Nettowert in ihrem Kommentar (einer, der
Markierungen von Grund auf neu zeichnet, zeigt sie ohne die Öffnungen).</p>
<h3 id="measure-12">Messungsübersicht</h3>
<p class="where">Messen &gt; Messungsübersicht...; Registerkarte Messen &gt; Maßstab &amp; Fang</p>
<p>Summiert alles: jede Messungsart und jede Zählgruppe, mit den Seiten, auf denen sie vorkommt, der Anzahl und
der Summe (Flächen und Volumen abzüglich ihrer Aussparungen).</p>
<ul>
<li><b>CSV exportieren...</b> speichert diese Tabelle.</li>
<li><b>Nach Excel exportieren...</b> speichert das gesamte Aufmaß als Excel-Arbeitsmappe (.xlsx), den Ausgangspunkt
für ein Leistungsverzeichnis.</li>
</ul>
<p>Die Arbeitsmappe hat vier Arbeitsblätter:</p>
<ul>
<li><b>Zusammenfassung</b>: dieselbe Tabelle.</li>
<li><b>Nach Blatt</b>: jede Seite, benannt nach ihrer Seitenbeschriftung, falls vorhanden, mit ihren Messungen
nach Art und Zählgruppe, deren Mengen und Einheiten und einer Zwischensumme je Einheit.</li>
<li><b>Nach Raum</b>: dasselbe für jeden Raum, über alle Blätter hinweg, und was in keinem Raum liegt.</li>
<li><b>Elemente</b>: jede Messung in einer eigenen Zeile (Blatt, Raum, Art, Gruppe, Thema, Menge und Einheit),
mit eingeschalteten Filtern, für eine PivotTable oder Ihr eigenes Leistungsverzeichnis.</li>
</ul>
<p>Zwischensummen sind Formeln, daher ändert eine in Excel geänderte Menge sie mit. Namen aus dem PDF (Räume,
Gruppen, Themen) werden als reiner Text geschrieben, nie als Formeln.</p>
<h3 id="measure-13">Menge pro Zählung und Verschnitt</h3>
<p class="where">Eigenschaften &gt; Mengen und Verschnitt..., bei ausgewähltem Werkzeug Zählung oder ausgewählter
Zählmarkierung</p>
<ol>
<li>Wählen Sie das Werkzeug Zählung oder wählen Sie eine Zählmarkierung aus.</li>
<li>Klicken Sie unter Eigenschaften auf <b>Mengen und Verschnitt...</b>.</li>
<li>Listen Sie auf, wofür jedes gezählte Element ihrer Gruppe steht: jede Position mit ihrer Menge pro Zählung und
ihrer Einheit (jede Leuchte = 2 Dose Stk + 1 Anschlussleitung Stk).</li>
<li>Legen Sie für die Gruppe einen Prozentsatz unter <b>Verschnitt / Zuschlag</b> fest.</li>
</ol>
<p>Längen, Polylinienlängen, Flächen, Umfänge und Volumen haben unter Eigenschaften einen eigenen Wert
<b>Verschnitt / Zuschlag</b>.</p>
<p>Die Messungsübersicht und das Excel-Aufmaß zeigen dann die Anzahlen, eine Zeile je Position mit ihrer
resultierenden Menge (8 Dose Stk für 4 Leuchten) und eine Spalte <b>Mit Verschnitt</b> mit dem hinzugerechneten
Verschnitt. Die Einrichtung einer Gruppe wird im PDF gespeichert, und Strg+Z macht eine Änderung daran
rückgängig.</p>
<h3 id="measure-14">Neigung für Dachflächen</h3>
<p class="where">Eigenschaften &gt; Neigung, für eine Fläche</p>
<ol>
<li>Wählen Sie die Fläche aus.</li>
<li>Geben Sie unter Eigenschaften die Dachneigung in <b>Neigung</b> ein, als Steigung zu Lauf (6:12, 6/12) oder
in Grad (30&deg;), und drücken Sie Enter.</li>
</ol>
<p>Die angezeigte, summierte und exportierte Fläche ist dann die geneigte Fläche, berechnet aus ihrer Grundfläche
(abzüglich ihrer Aussparungen). Die Beschriftung nennt beide („Geneigte Fläche 1,341.64 sq ft“, „Grundfläche
1,200.00 sq ft bei 6:12“).</p>
<p>Leeren Sie das Feld für eine ebene Fläche.</p>
<h3 id="measure-15">Raum</h3>
<p class="where">Messen &gt; Raum; Registerkarte Messen &gt; Mehr; Registerkarte CAD &gt; Messen</p>
<p>Ein benannter Bereich eines Blatts (ein Zimmer, eine Zone, ein Geschoss), wie die Räume in Bluebeam.</p>
<ol>
<li>Wählen Sie <b>Messen &gt; Raum</b>.</li>
<li>Klicken Sie auf jede Ecke, dann doppelklicken Sie oder drücken Enter.</li>
<li>Geben Sie seinen Namen ein (Raum 1, Raum 2... wird angeboten).</li>
</ol>
<p>Er ist ein durchscheinendes blaues Polygon, dessen Name auf dem Bildschirm darin steht. Farbe, Umriss und
Transparenz finden Sie unter Eigenschaften, und seine Griffe verschieben seine Ecken wie bei einem Polygon.</p>
<ul>
<li>Klicken Sie auf seinen Umriss, um ihn auszuwählen: Ein Klick in sein Inneres zeichnet oder wählt aus, was im
Zimmer liegt.</li>
<li>Zum Umbenennen Rechtsklick darauf &gt; <b>Raum umbenennen...</b>.</li>
<li>Jede Markierung, deren Mitte in einem Raum liegt, gehört zu diesem Raum (wo Räume sich überlappen, zum
kleinsten). Verschieben Sie eine Markierung hinein oder heraus, folgt ihr Raum.</li>
<li>Die Markierungsliste zeigt ihn in ihrer Spalte <b>Raum</b> und hat, wenn das Dokument Räume enthält, eine
Liste, um die Markierungen eines Raums anzuzeigen (ist Typ auf Zählung gesetzt, steht ihre Anzahl oben, etwa
„12 von 40“).</li>
</ul>
<p>Andere PDF-Programme zeigen einen Raum als Polygon mit seinem Namen als Kommentar.</p>


<h2 id="pages">Seiten</h2>
<p class="intro">Seiten drehen, zuschneiden, vergrößern, verschieben, hinzufügen, ersetzen und löschen, Dateien zu
einem PDF kombinieren sowie mit Ebenen und Blattverweisen arbeiten.</p>
<h3 id="pages-0">Seite nach links drehen / Seite nach rechts drehen</h3>
<p class="shortcut">Strg+Umschalt+Minus / Strg+Umschalt+Plus</p>
<p class="where">Menü Seiten; Registerkarte Seiten &gt; Drehen</p>
<p><b>Seiten &gt; Seite nach links drehen</b> dreht die aktuelle Seite um eine Vierteldrehung gegen den
Uhrzeigersinn, <b>Seiten &gt; Seite nach rechts drehen</b> um eine Vierteldrehung im Uhrzeigersinn.</p>
<h3 id="pages-1">Seiten zuschneiden</h3>
<p class="where">Seiten &gt; Seiten zuschneiden; Registerkarte Seiten &gt; Zuschneiden; Registerkarte Drucken &gt; Zuschneiden; Werkzeuge &gt;
Seitenwerkzeuge &gt; Seiten zuschneiden</p>
<ol>
<li>Wählen Sie <b>Seiten &gt; Seiten zuschneiden</b>.</li>
<li>Ziehen Sie einen Rahmen um den Bereich, der bleiben soll. Er rastet wie Formen ein: Mit <b>An Seite fangen</b> an den
Ecken und Rändern der Seite.</li>
<li>Wählen Sie <b>Diese Seite</b> oder <b>Alle Seiten</b>. Auf anderen Seiten wird derselbe Rahmen von deren
oberer linker Ecke aus gemessen.</li>
</ol>
<p>Nur der sichtbare Bereich ändert sich; nichts wird gelöscht. Markierungen bleiben an ihrer Stelle auf der Seite,
auch wenn sie danach bearbeitet werden.</p>
<p><b>Seiten &gt; Zuschnitt entfernen...</b> (auch auf den Registerkarten Seiten und Drucken) zeigt wieder die ganze Seite,
auf dieser Seite oder auf allen Seiten. Strg+Z macht beides rückgängig.</p>
<h3 id="pages-2">Platz um Seite hinzufügen...</h3>
<p class="where">Seiten &gt; Platz um Seite hinzufügen...; Registerkarte Seiten &gt; Zuschneiden &gt; Erweitern</p>
<ol>
<li>Wählen Sie <b>Seiten &gt; Platz um Seite hinzufügen...</b>.</li>
<li>Geben Sie ein, wie viel <b>Links</b>, <b>Oben</b>, <b>Rechts</b> und <b>Unten</b> hinzukommen soll, in
Zoll, Millimetern oder Punkt. Die Seiten sind die Seiten des Blatts, wie es angezeigt wird.</li>
<li>Wählen Sie die Seiten: die aktuelle, alle oder eine Liste wie 1-3, 5.</li>
</ol>
<p>Die Seite wird an den gewählten Rändern größer. Zeichnung, Markierungen, Links und Formularfelder bleiben
genau an ihrer Stelle auf der Seite; der neue Platz ist weiße Seite.</p>
<p>Es ist echte Seite: Was Sie dort hinsetzen (Kommentare oder andere Blätter, mit Bereich aufnehmen eingefügt, um
einen kombinierten Plan zu erstellen), wird in jedem PDF-Programm angezeigt und gedruckt.</p>
<p>Strg+Z macht es rückgängig; <b>Seiten zuschneiden</b> nimmt den Platz wieder weg. Eine Seite kann höchstens 200 Zoll
pro Seitenlänge haben (die Grenze von PDF).</p>
<h3 id="page-size">Seitengröße...</h3>
<p class="where">Seiten &gt; Seitengröße...; Registerkarte Seiten &gt; Zuschneiden &gt; Seitengröße</p>
<ol>
<li>Wählen Sie <b>Seiten &gt; Seitengröße...</b>.</li>
<li>Wählen Sie ein Papierformat und eine Ausrichtung, oder geben Sie <b>Breite</b> und <b>Höhe</b> ein (in Zoll,
Millimetern oder Punkt). Vorgegeben ist die Größe der aktuellen Seite.</li>
<li>Wählen Sie unter <b>Zeichnung verankern</b>, wo die Zeichnung bleibt: <b>Zentriert</b>, an einer Ecke oder an einer
Seite.</li>
<li>Wählen Sie die Seiten: die aktuelle, alle oder eine Liste wie 1-3, 5.</li>
</ol>
<p>Nichts wird skaliert: Zeichnung, Text, Bilder und Markierungen behalten ihre Größe und bleiben zusammen.
Eine größere Seite erhält leeren Platz um sie herum, wie bei Platz um Seite hinzufügen; eine kleinere blendet aus,
was außerhalb liegt, wie Seiten zuschneiden (<b>Seiten &gt; Zuschnitt entfernen...</b> zeigt es wieder an).
Was ausgeblendet wird, ist weiterhin in der Datei: Um es endgültig zu entfernen, verwenden Sie <b>Schwärzen</b> und <b>Schwärzungen
anwenden</b>.</p>
<p class="tip">Um einer neuen Seite eine andere Größe zu geben, fügen Sie sie mit <b>Leere Seite nach aktueller
einfügen</b> ein (sie übernimmt die Größe der aktuellen Seite) und wenden dann Seitengröße auf sie an. Strg+Z macht eine
Größenänderung rückgängig.</p>
<h3 id="pages-3">Größe der Seitenliste</h3>
<p>Ziehen Sie den Rand des Seitenbereichs, um ihn breiter oder schmaler zu machen. Die Miniaturen wachsen und schrumpfen
mit und werden in ihrer neuen Größe scharf gezeichnet: bis zu 600 Pixel breit und so schmal, wie Sie möchten, solange die
Schlossschaltfläche Gesperrt / Entsperrt anzeigt.</p>
<p>Registerkarten, die nicht hineinpassen, lassen sich seitlich blättern.</p>
<h3 id="pages-4">Sperre der Seitenreihenfolge</h3>
<p class="where">Die Schlossschaltfläche über den Miniaturen; Einstellungen &gt; Seiten und Anzeige &gt; Seitenreihenfolge
sperren</p>
<p>Die Sperre ist standardmäßig eingeschaltet und schützt die Seitenreihenfolge. Solange sie gesperrt ist, werden keine Seiten
verschoben, hinzugefügt oder entfernt, weder durch Ziehen noch über das Menü Seiten, das Menüband oder ein Tastenkürzel:</p>
<ul>
<li>Seite nach oben verschieben und Seite nach unten verschieben;</li>
<li>Seiten löschen, Seiten einfügen und Leere Seite einfügen;</li>
<li>Ausschneiden, Einfügen und Duplizieren von Seiten.</li>
</ul>
<p>Bei einem dieser Befehle wird gefragt, ob zuerst entsperrt werden soll. Seiten kopieren, drehen und extrahieren funktioniert
auch im gesperrten Zustand.</p>
<h3 id="pages-5">Neu anordnen</h3>
<p class="shortcut">Strg+Umschalt+Hoch / Strg+Umschalt+Runter</p>
<p class="where">Ziehen im Seitenbereich; Seiten &gt; Seite nach oben verschieben und Seite nach unten verschieben; Registerkarte Seiten,
unter dem Pfeil der Gruppe Organisieren</p>
<ol>
<li>Entsperren Sie die Seitenliste.</li>
<li>Ziehen Sie die Miniaturen. Mehrere ausgewählte Seiten werden gemeinsam verschoben.</li>
</ol>
<p>Strg+Z macht das ganze Ziehen rückgängig. Um eine Seite an eine Stelle zu bringen, die Sie nicht sehen, halten Sie sie nahe am oberen oder
unteren Rand der Liste oder knapp darüber oder darunter: Die Liste blättert, umso schneller, je weiter Sie gehen.</p>
<p><b>Seiten &gt; Seite nach oben verschieben</b> und <b>Seiten &gt; Seite nach unten verschieben</b> (die Tasten oben) verschieben die
aktuelle Seite um eine Stelle.</p>
<p class="tip">Zum Kopieren, Ausschneiden, Einfügen oder Duplizieren von Seiten (<b>Seiten kopieren</b>, <b>Seiten ausschneiden</b>,
<b>Seiten nach Auswahl einfügen</b>, <b>Seiten duplizieren</b>) siehe
<a href="#clipboard-8">Kopieren, Ausschneiden und Einfügen: Seiten</a>.</p>
<h3 id="pages-6">Dateien kombinieren</h3>
<p class="where">Datei &gt; Dateien kombinieren...; Registerkarte Seiten &gt; Erstellen &gt; Kombinieren</p>
<ol>
<li>Wählen Sie <b>Datei &gt; Dateien kombinieren...</b>. Das geöffnete Dokument steht bereits in der Liste.</li>
<li>Fügen Sie die PDFs mit <b>Dateien hinzufügen...</b> hinzu, oder ziehen Sie sie aus dem Explorer auf die Liste.</li>
<li>Legen Sie die Reihenfolge von oben nach unten fest: Ziehen Sie sie, oder verwenden Sie <b>Nach oben</b>, <b>Nach unten</b> und <b>Nach
Name sortieren</b>.</li>
<li>Klicken Sie auf <b>Kombinieren...</b> und wählen Sie einen Namen. Das kombinierte PDF wird geöffnet.</li>
</ol>
<p>Ist <b>Für jede Datei ein Lesezeichen hinzufügen</b> aktiviert, erhält jede Datei ein nach ihr benanntes Lesezeichen und
behält darunter ihre eigenen Lesezeichen (jedes führt weiterhin zu seiner Stelle auf der Seite, in seinem eigenen
Stil).</p>
<p>Kennwortgeschützte Dateien fragen nach ihrem Kennwort. Die Originaldateien werden nicht geändert, und das neue
PDF kann keine von ihnen ersetzen.</p>
<p>Dateien kombinieren nimmt auch Bilder an (JPG, PNG, TIFF, BMP, GIF, WebP): Jedes wird zu einer Seite, wie bei
PDF aus Bildern erstellen (unten).</p>
<h3 id="pages-images">PDF aus Bildern erstellen...</h3>
<p class="where">Datei &gt; PDF aus Bildern erstellen...; Registerkarte Seiten &gt; Erstellen &gt; Aus Bildern</p>
<ol>
<li>Wählen Sie <b>Datei &gt; PDF aus Bildern erstellen...</b>.</li>
<li>Wählen Sie die Bilder aus und bringen Sie sie in die richtige Reihenfolge.</li>
<li>Klicken Sie auf <b>Erstellen...</b>.</li>
</ol>
<ul>
<li>Ist <b>Jedes Bild auf eine Letter-Seite setzen</b> aktiviert (Standard), wird jedes Bild auf eine
Letter-Seite eingepasst, die passend gedreht wird (Querformat für breite Bilder); deaktivieren Sie die Option, damit jede Seite die
Größe ihres Bildes erhält.</li>
<li>Handyfotos werden aufrecht ausgegeben, und JPEG-Fotos werden nicht neu komprimiert (kein Qualitätsverlust).</li>
<li>Jede Seite eines mehrseitigen TIFF-Scans wird zu einer Seite.</li>
</ul>
<p>Aktivieren Sie <b>Bilder durchsuchbar machen (Text erkennen, OCR)</b>, hier und in Dateien kombinieren, für
Bilder von Text, etwa Scans und Handyfotos von Dokumenten. Beim Öffnen des PDFs wird der Text auf den
aus Bildern erstellten Seiten erkannt, wie mit Text erkennen (OCR), und das PDF wird damit gespeichert,
sodass seine Wörter gefunden und ausgewählt werden können. Eingefügte PDF-Seiten bleiben unverändert. Die Auswahl wird
gespeichert.</p>
<h3 id="pages-8">Seiten aus Datei einfügen</h3>
<p class="where">Seiten &gt; Seiten aus Datei einfügen...; Registerkarte Seiten &gt; Organisieren &gt; Datei einfügen</p>
<ol>
<li>Wählen Sie <b>Seiten &gt; Seiten aus Datei einfügen...</b>.</li>
<li>Wählen Sie PDFs und Bilder (JPG, PNG, TIFF, BMP, GIF, WebP); mehrere auf einmal sind möglich.</li>
<li>Wählen Sie, wohin sie kommen: nach der aktuellen Seite, ans Ende oder an den Anfang.</li>
</ol>
<p>Sie werden in der gewählten Reihenfolge eingefügt, als ein Rückgängig-Schritt. Jedes Bild wird zu einer Seite in der Größe der
vorhergehenden Seite, passend zum Bild gedreht. Ist nichts geöffnet, entsteht daraus ein neues, nicht gespeichertes PDF.</p>
<h3 id="pages-9">Seiten ersetzen</h3>
<p class="where">Seiten &gt; Seiten ersetzen...; Registerkarte Seiten, unter dem Pfeil neben Extrahieren</p>
<p>Setzt eine neue Revision von Blättern an die Stelle der alten und behält alles, was ihnen hinzugefügt wurde, wie
„Seiten ersetzen“ in Acrobat und das Slip Sheeting in Bluebeam.</p>
<ol>
<li>Wählen Sie <b>Seiten &gt; Seiten ersetzen...</b> und wählen Sie das PDF der neuen Revision.</li>
<li>Ordnen Sie die Seiten <b>Nach Seitenzahlen</b> zu (Seiten 3-5 hier werden durch die Seiten 1-3 der neuen Datei ersetzt,
der Reihe nach zugeordnet), oder wählen Sie <b>Blätter nach Blattnummer zuordnen</b>: Die Blattnummern werden aus
den Schriftfeldern beider Dateien gelesen (wie bei Blattverweise verknüpfen), und jede Seite hier wird
der Seite der neuen Datei mit derselben Nummer zugeordnet.</li>
<li>Prüfen Sie die Liste. Korrigieren Sie eine Zuordnung, indem Sie die Seite der neuen Datei unter <b>Ersetzt durch
Seite</b> eingeben, oder leeren Sie das Feld, um diese Seite unverändert zu lassen.</li>
<li>Klicken Sie auf <b>Ersetzen</b>.</li>
</ol>
<p>Seiten hier ohne Entsprechung bleiben unverändert, und die Blätter der neuen Datei, die zu keiner Seite passen, werden
unter der Liste aufgeführt, damit Sie Bescheid wissen.</p>
<p>Nur die Zeichnung der Seite ändert sich (ihr Inhalt, ihre Seitenrahmen und ihre Drehung). Die Seite selbst bleibt,
daher bleiben ihre Markierungen, Links, Formularfelder, ihr Maßstab und ihre Lesezeichen erhalten, und Lesezeichen und Links von anderen
Seiten führen weiterhin zu ihr.</p>
<p>Hat eine neue Seite eine andere Größe, wählen Sie, was mit den Markierungen geschieht:</p>
<ul>
<li><b>An die neue Seite anpassen</b>: Text und Linienstärken werden mit skaliert; gestreckt, wenn sich die
Proportionen unterscheiden. Eine gleichmäßige Skalierung passt auch den Messmaßstab der Seite und seinen Namen an:
Aus 1/4" = 1'-0" wird 1/2" = 1'-0" auf einem doppelt so großen Blatt.</li>
<li><b>An derselben Stelle belassen</b>, von der oberen linken Ecke aus gemessen.</li>
</ul>
<p>Messungen werden neu gemessen, wenn sich das Gemessene geändert hat (die neue Seite bringt ihren eigenen
Maßstab mit, oder die Markierungen wurden auf einer Seite ohne Maßstab gestreckt oder skaliert). Ein Lesezeichen zu einer Stelle auf
der Seite führt zur selben Stelle der neuen Zeichnung, so wie die Markierungen platziert werden.</p>
<ul>
<li>Die Unterstreichungen und Texte von Links, die mit KanzonasPDF erstellt wurden, werden auf der neuen Zeichnung neu gezeichnet. Ein
Link über Wörtern, die auf der neuen Zeichnung nicht an derselben Stelle stehen (ein verschobener Blattverweis),
bleibt, wo er war, und wird gemeldet, damit Sie ihn prüfen können.</li>
<li>Kopfzeilen, Fußzeilen, Wasserzeichen, Hintergründe und Textänderungen, die in die alte Zeichnung geschrieben wurden, gehen mit
ihr.</li>
<li>Die Ebenen der neuen Zeichnungen kommen zu den Ebenen des Dokuments hinzu (Ebenenbereich), ein- oder ausgeschaltet wie in der neuen
Datei.</li>
<li>Eine ersetzte Inhaltsverzeichnisseite ist ab dann eine gewöhnliche Seite.</li>
<li>Die Markierungen der Seiten der neuen Datei werden nicht übernommen, und die neue Datei wird nicht geändert.</li>
</ul>
<p>Strg+Z macht die ganze Ersetzung in einem Schritt rückgängig. Ein gegen Änderungen geschütztes Dokument lässt
sie nicht zu.</p>
<h3 id="pages-delete">Leere Seiten, Extrahieren und Löschen</h3>
<p class="where">Menü Seiten; Registerkarte Seiten &gt; Organisieren</p>
<ul>
<li><b>Seiten &gt; Leere Seite nach aktueller einfügen</b> fügt eine Seite in derselben Größe wie die aktuelle
Seite hinzu.</li>
<li><b>Seiten &gt; Seiten in neue Datei extrahieren...</b> speichert die angegebenen Seiten (etwa 3-7) als neue
Datei; das Dokument selbst kann damit nicht überschrieben werden.</li>
<li><b>Seiten &gt; Seiten löschen</b> löscht die in der Seitenliste ausgewählten Seiten oder die aktuelle
Seite. Es wird vorher gefragt, und Strg+Z holt sie zurück.</li>
</ul>
<p>Ein Lesezeichen zu einer gelöschten Seite führt danach zur folgenden Seite (oder zur letzten Seite).</p>
<h3 id="pages-11">Ebenenbereich</h3>
<p class="where">Ansicht &gt; Ebenenbereich; Registerkarte Ansicht, unter dem Pfeil der Gruppe Bereiche</p>
<p>Blendet die CAD-Ebenen bzw. Ebenen mit optionalem Inhalt ein oder aus.</p>
<p><b>Markierungen auf Ebenen</b>, wie in Bluebeam:</p>
<ul>
<li><b>Neue Ebene...</b> fügt dem Dokument eine Ebene hinzu.</li>
<li><b>Neue Markierungen auf</b> wählt die Ebene, auf die Ihre gezeichneten Markierungen kommen (Keine Ebene: keine).</li>
<li>Um bereits gezeichnete Markierungen auf eine Ebene zu legen, wählen Sie sie aus und wählen Sie per Rechtsklick &gt; <b>Ebene</b> &gt; eine
Ebene, Keine Ebene oder Neue Ebene....</li>
</ul>
<p>Eine Markierung auf einer ausgeblendeten Ebene wird nicht gezeichnet und kann nicht angeklickt werden; sie bleibt in der Datei. Neu formatierte,
verschobene und kopierte Markierungen bleiben auf ihrer Ebene.</p>
<p>Die Ebenen sind die des PDFs selbst, daher blenden auch Acrobat und andere Programme mit Ebenen die
Markierungen mit ihnen ein und aus. Die Markierungsliste hat eine Spalte Ebene und, wenn das Dokument Ebenen hat, eine
Liste, um die Markierungen einer Ebene anzuzeigen.</p>
<h3 id="pages-12">Lesezeichenbereich</h3>
<p class="shortcut">F9</p>
<p class="where">Ansicht &gt; Lesezeichen; Dokument &gt; Lesezeichen; Registerkarte Seiten &gt; Dokument</p>
<p>Lesezeichen hinzufügen, umbenennen, neu anordnen und einrücken, aus den Überschriften erstellen und ein
Inhaltsverzeichnis einfügen: siehe <a href="#bookmarks">Lesezeichen und Inhaltsverzeichnis</a>.</p>
<h3 id="pages-13">Blattverweise verknüpfen</h3>
<p class="where">Seiten &gt; Blattverweise verknüpfen...; Registerkarte Seiten, unter dem Pfeil der Gruppe
Dokument</p>
<p>Für einen Plansatz, der ohne Hyperlinks geplottet wurde.</p>
<ol>
<li>Wählen Sie <b>Seiten &gt; Blattverweise verknüpfen...</b>. KanzonasPDF liest Blattnummer und
Titel jeder Seite aus ihrem Schriftfeld: den Wert nach einer Beschriftung SHEET, SHEET NO oder DWG NO, oder die größte
blattnummerartige Zahl im Bereich des Schriftfelds.</li>
<li>Korrigieren Sie die angezeigten Nummern und Titel, wo nötig.</li>
<li>Wählen Sie die Optionen und fahren Sie fort.</li>
</ol>
<p>Jede Verweisblase, Notiz oder Indexzeile, die eines dieser Blätter nennt, wird zu einem Link auf diese
Seite (3/A-501, SEE A-201; A101 und A-101 gelten als gleich). Eine Nummer, die keine Seite hier ist, aber
im Namen eines PDFs im selben Ordner steht (A-501 Details.pdf), wird mit dieser Datei verknüpft.</p>
<p>Wörter, die bereits einen Link haben, bleiben unverändert, sodass die eigenen Hyperlinks von AutoCAD erhalten bleiben und ein zweiter
Durchlauf nichts hinzufügt.</p>
<p>Die Optionen:</p>
<ul>
<li>ein dünner blauer Rahmen um die Links (standardmäßig aus, damit die Zeichnungen sauber bleiben);</li>
<li>Lesezeichen, benannt nach Blattnummer und Titel.</li>
</ul>
<p>Strg+Z macht alles rückgängig.</p>


<h2 id="sets">Sets: mehrere PDFs als eins</h2>
<p class="intro">Wie die Sets von Bluebeam: ein Plansatz, der als ein PDF pro Blatt vorliegt (oder die Zeichnungen und
Leistungsbeschreibungen eines Projekts), wird wie ein Dokument durchblättert, ohne die Dateien zu kombinieren. Jedes PDF bleibt
unverändert, und Markierungen werden in der Datei gespeichert, auf der sie gezeichnet wurden.</p>
<h3 id="sets-0">Neues Set...</h3>
<p class="where">Datei &gt; Neues Set...; Registerkarte Seiten, unter dem Pfeil der Gruppe Erstellen; die Schaltfläche Set
des Sets-Bereichs</p>
<ol>
<li>Wählen Sie <b>Datei &gt; Neues Set...</b>.</li>
<li>Wählen Sie die PDFs aus.</li>
<li>Wählen Sie, wo das Set gespeichert wird.</li>
</ol>
<p>Ein Set ist eine eigene kleine Datei (.kzset), die die PDFs auflistet. Die PDFs in ihrem Ordner oder darunter werden
über ihre Lage relativ zum Set gespeichert, sodass der Ordner samt Set verschoben oder freigegeben werden kann.</p>
<p><b>Datei &gt; Set öffnen...</b> öffnet ein Set; ebenso das Ziehen einer .kzset-Datei auf das Fenster.</p>
<h3 id="sets-panel">Der Sets-Bereich</h3>
<p class="where">Ansicht &gt; Sets-Bereich; Registerkarte Ansicht, unter dem Pfeil der Gruppe Bereiche; sein Symbol auf der
Bereichsleiste</p>
<p>Er listet jede Datei mit ihren Seiten darunter auf.</p>
<ul>
<li>Auf Seiten im Zeichnungsformat (11x17 und größer) werden Blattnummer und Titel aus dem Schriftfeld
gelesen (SHEET NO, SHEET TITLE), sodass A-101 GRUNDRISS aufgeführt wird; andere Seiten mit ihrer Seitenbezeichnung oder
Nummer.</li>
<li>Eine Datei, die nicht gefunden wird, erscheint ausgegraut.</li>
<li>Geben Sie in <b>Blätter filtern</b> etwas ein, um ein Blatt nach Nummer oder Titel zu finden.</li>
</ul>
<h3 id="sets-browse">Ein Set durchblättern</h3>
<p>Klicken Sie auf ein Blatt, um seine Datei auf dieser Seite zu öffnen.</p>
<p><b>&#9654;</b> (Nächstes Blatt) und <b>&#9664;</b> (Vorheriges Blatt) gehen Seite für Seite über die
Dateien hinweg: Nach der letzten Seite einer Datei kommt die erste der nächsten.</p>
<p class="tip">Eine vom Set geöffnete Datei wird wieder geschlossen, wenn Sie zur nächsten Datei wechseln, es sei denn, Sie
haben sie geändert; so hinterlässt das Durchblättern eines Sets mit 60 Blättern keine 60 Registerkarten.</p>
<h3 id="sets-manage">Ein Set ändern</h3>
<ul>
<li>Klicken Sie mit der rechten Maustaste auf eine Datei im Bereich, um <b>Nach oben</b>, <b>Nach unten</b> oder <b>Aus dem
Set entfernen</b> zu wählen.</li>
<li>Die Schaltfläche Set enthält <b>Dateien hinzufügen...</b>, <b>Set umbenennen...</b>, <b>Set schließen</b> und <b>Zu einem
PDF kombinieren...</b> (Dateien kombinieren mit den Dateien des Sets, in der Reihenfolge des Sets).</li>
</ul>
<p>Eine Änderung am Set wird sofort in seiner Datei gespeichert.</p>


<h2 id="bookmarks">Lesezeichen und Inhaltsverzeichnis</h2>
<p class="intro">Lesezeichen (die Gliederung des PDFs) führen zu Stellen im Dokument. Fügen Sie sie von
Hand hinzu oder lassen Sie KanzonasPDF sie finden, und listen Sie sie dann auf einer Inhaltsverzeichnisseite auf.</p>
<h3 id="bookmarks-panel">Der Lesezeichenbereich</h3>
<p class="shortcut">F9</p>
<p class="where">Ansicht &gt; Lesezeichen; Dokument &gt; Lesezeichen; Registerkarte Seiten &gt; Dokument</p>
<p>Der Bereich <b>Lesezeichen</b> listet die Lesezeichen auf; F9 öffnet und schließt ihn. Klicken Sie auf eines, um zu seiner
Stelle zu gelangen.</p>
<p>Die Schaltflächen über der Liste:</p>
<ul>
<li><b>+</b> fügt der aktuellen Seite ein Lesezeichen hinzu;</li>
<li><b>Umbenennen</b> benennt das ausgewählte Lesezeichen um, und <b>✕</b> löscht es;</li>
<li><b>↑</b> und <b>↓</b> verschieben es nach oben und unten;</li>
<li><b>→</b> rückt es ein (macht es zum Unterelement des darüberliegenden), und <b>←</b> rückt es aus.</li>
</ul>
<p>Die Schaltfläche <b>⋯</b>, ein Rechtsklick in die Liste und <b>Dokument &gt; Lesezeichen-Werkzeuge</b> bieten
den Rest. Jede Änderung ist ein Rückgängig-Schritt (Strg+Z), und das Bearbeiten eines Lesezeichens lässt Ziele,
Zoom und Stile der anderen unverändert.</p>
<h3 id="bookmarks-0">Lesezeichen an aktueller Ansicht hinzufügen</h3>
<p class="shortcut">Strg+B</p>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge &gt; Lesezeichen an aktueller Ansicht hinzufügen</p>
<p>Fügt nach dem ausgewählten Lesezeichen ein Lesezeichen zu der Stelle hinzu, die das Fenster zeigt. Ist Text ausgewählt,
führt das Lesezeichen zu diesem Text und wird nach ihm benannt.</p>
<p class="tip">Strg+B fügt nur dann ein Lesezeichen hinzu, wenn Sie gerade keinen Text bearbeiten: Beim Bearbeiten von Text
formatiert es die ausgewählten Wörter fett.</p>
<h3 id="bookmarks-1">Lesezeichenziel auf aktuelle Ansicht setzen</h3>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge &gt; Lesezeichenziel auf aktuelle Ansicht setzen</p>
<p>Das ausgewählte Lesezeichen führt jetzt zu der Stelle, die das Fenster zeigt. Name und Stil bleiben.</p>
<h3 id="bookmarks-2">Lesezeichen nach Seite sortieren</h3>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge</p>
<ul>
<li><b>Lesezeichen nach Seite sortieren</b>: in Seitenreihenfolge, dann von oben nach unten auf der Seite.</li>
<li><b>Lesezeichen nach Name sortieren</b>: Zahlen in numerischer Reihenfolge (A-2 vor A-10).</li>
</ul>
<p>Die Unterelemente jedes Lesezeichens wandern mit und werden ebenfalls sortiert.</p>
<h3 id="bookmarks-3">Alle Lesezeichen erweitern</h3>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge</p>
<p><b>Alle Lesezeichen erweitern</b> und <b>Alle Lesezeichen reduzieren</b> klappen die ganze Liste auf oder zu. Nur
der Bereich ändert sich, das Dokument nicht.</p>
<h3 id="bookmarks-4">Lesezeichen fett (ein/aus)</h3>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge</p>
<p><b>Lesezeichen fett (ein/aus)</b>, <b>Lesezeichen kursiv (ein/aus)</b> und <b>Lesezeichenfarbe...</b>
formatieren das ausgewählte Lesezeichen. Die Formatierung wird im PDF gespeichert, sodass auch Acrobat und andere Reader sie
anzeigen.</p>
<h3 id="bookmarks-make">Lesezeichen aus dem Dokument erstellen</h3>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge; die Schaltfläche ⋯ des Lesezeichenbereichs</p>
<ol>
<li>Wählen Sie einen der drei Befehle unten. Er liest die Seiten mit einer Fortschrittsanzeige (Abbrechen hält
ihn an).</li>
<li>Prüfen Sie, was gefunden wurde, als Baum dargestellt. Noch hat sich nichts geändert.</li>
<li>Klicken Sie auf <b>Lesezeichen erstellen</b>. Alle werden in einem Rückgängig-Schritt erstellt.</li>
</ol>
<p>Im Baum:</p>
<ul>
<li>deaktivieren Sie, was kein Lesezeichen werden soll;</li>
<li>doppelklicken Sie auf einen Namen, um ihn zu ändern;</li>
<li>wählen Sie Lesezeichen aus und klicken Sie auf <b>Ebene höher</b> oder <b>Ebene tiefer</b>;</li>
<li>wählen Sie, wie viele <b>Ebenen</b> bleiben (1 bis 3);</li>
<li>aktivieren Sie <b>Namen in Großbuchstaben mit großen Anfangsbuchstaben schreiben</b>, um GRUNDRISS ERDGESCHOSS als Grundriss
Erdgeschoss zu schreiben.</li>
</ul>
<p>Ein Klick auf ein Lesezeichen dort zeigt seine Stelle auf der Seite. Hat das Dokument bereits
Lesezeichen, wählen Sie, ob die neuen sie ersetzen oder nach ihnen kommen.</p>
<h3 id="bookmarks-5">Lesezeichen aus Überschriften erstellen...</h3>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge &gt; Lesezeichen aus Überschriften erstellen...</p>
<p>Findet die Überschriften anhand ihres Aussehens:</p>
<ul>
<li>Text, der deutlich größer ist als der Fließtext;</li>
<li>fette Zeilen, die allein in ihrer Reihe stehen;</li>
<li>nummerierte Überschriften (1.2 Scope, SECTION 08 71 00, PART 2 - PRODUCTS, Chapter 3).</li>
</ul>
<p>Die Ebenen sind im ganzen Dokument gleich: Größerer Text ist eine höhere Ebene, dann fett,
dann die Nummerierung (SECTION über PART über 1.1 über 1.1.1). Das Fenster zeigt, welches Aussehen zu
welcher Ebene wurde.</p>
<p>Kopfzeilen, Fußzeilen und Seitenzahlen, die sich Seite für Seite wiederholen, werden ausgelassen, ebenso die
Zeilen einer Inhaltsverzeichnisseite. Eine einzelne Zeile am Anfang, die größer ist als alles andere (der
Titel des Dokuments), wird deaktiviert aufgeführt.</p>
<p>Es geht auch bei langen Dokumenten schnell: ein bis zwei Sekunden für 500 Seiten.</p>
<h3 id="bookmarks-6">Lesezeichen aus Tag-Struktur...</h3>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge &gt; Lesezeichen aus Tag-Struktur...</p>
<p>Für PDFs mit Tags (die meisten aus Word gespeicherten PDFs und barrierefreie PDFs): Ihre Überschriften sind als H1
bis H6 markiert, sodass die Lesezeichen genau den Überschriften und Ebenen des Dokuments entsprechen. Bei einem PDF ohne Tags
wird darauf hingewiesen.</p>
<h3 id="bookmarks-7">Lesezeichen aus Blattnummern...</h3>
<p class="where">Dokument &gt; Lesezeichen-Werkzeuge &gt; Lesezeichen aus Blattnummern...</p>
<p>Für Plansätze: ein Lesezeichen pro Blatt, benannt nach Blattnummer und Titel (A-101  GRUNDRISS
ERDGESCHOSS), aus den Schriftfeldern gelesen wie bei Blattverweise verknüpfen.</p>
<p>Aktivieren Sie <b>Blätter nach Fachbereich gruppieren</b>, um sie unter G - Allgemein, A - Architektur,
S - Tragwerk, M - Heizung, Lüftung, Klima usw. einzuordnen (die Buchstaben des U.S. National CAD Standard).</p>
<h3 id="bookmarks-toc">Inhaltsverzeichnis einfügen...</h3>
<p class="where">Dokument &gt; Inhaltsverzeichnis einfügen...; Seiten &gt; Inhaltsverzeichnis
einfügen...; die Schaltfläche ⋯ des Lesezeichenbereichs</p>
<ol>
<li>Wählen Sie <b>Dokument &gt; Inhaltsverzeichnis einfügen...</b>.</li>
<li>Wählen Sie den Titel, wie viele Ebenen aufgeführt werden, wohin es kommt (an den Anfang des Dokuments oder
vor die aktuelle Seite) und die Seitengröße (die Größe der Seite, vor die es kommt, Letter oder
A4).</li>
<li>Klicken Sie auf <b>Einfügen</b>.</li>
</ol>
<p>Es fügt Seiten hinzu, die die Lesezeichen auflisten: einen Titel, jedes Lesezeichen mit Punktlinie und seiner
Seitenzahl, Ebenen eingerückt und in kleinerer Schrift, und jede Zeile ist ein Link auf ihre Seite. Die Seitenzahlen
sind die Nummern der Seiten nach dem Einfügen der neuen Seiten.</p>
<p>Der Text wird in Schriftarten geschrieben, die in die Seiten eingebettet sind, sodass das Verzeichnis in jedem Reader gleich aussieht
und die Prüfung von Als PDF/A speichern besteht. Jeder Titel ist ein Textblock, den <b>Text bearbeiten</b>
als Ganzes öffnet (umbrochen wie zuvor).</p>
<p>Führen Sie es nach einer Änderung der Lesezeichen erneut aus und wählen Sie <b>Anstelle des zuvor erstellten
Inhaltsverzeichnisses</b>: Die alten Seiten werden durch neue ersetzt, statt ein weiteres Verzeichnis hinzuzufügen.</p>
<ul>
<li>Lesezeichen, die zu einer Webseite oder einer anderen Datei führen, werden nicht aufgeführt.</li>
<li>Die Überschriften auf den Seiten des Verzeichnisses selbst werden nie zu Lesezeichen.</li>
<li>Der Link jeder Zeile ist für Bildschirmleseprogramme beschrieben („Ergebnisse, Seite 4“), und die Punktlinien
sind als Dekoration gekennzeichnet. In einem Dokument mit Tags wird das Verzeichnis als Ganzes getaggt: ein Inhaltsverzeichnis
mit einem Eintrag pro Zeile, jeder ein Link mit den Wörtern und der Seitenzahl der Zeile.</li>
</ul>
<p>Es ist ein Rückgängig-Schritt, und es fragt, ob die Seitenreihenfolge entsperrt werden soll, wenn die Seitenliste gesperrt ist.</p>


<h2 id="scan">Scannen</h2>
<p class="intro">Scannen Sie Seiten von einem Scanner oder einem Drucker mit Scanfunktion in ein PDF. KanzonasPDF kommuniziert
mit den meisten Netzwerkdruckern, ohne deren Treiber zu installieren.</p>
<h3 id="scan-start">Seiten scannen</h3>
<p class="where">Datei &gt; Scannen...; Registerkarte Seiten &gt; Erstellen &gt; Scannen; die Befehlspalette</p>
<ol>
<li>Wählen Sie <b>Datei &gt; Scannen...</b>.</li>
<li>Wählen Sie einen Scanner in der Liste. Der zuletzt verwendete Scanner wird aufgeführt und ist bereits ausgewählt.</li>
<li>Wählen Sie <b>Quelle</b>, <b>Farbe</b>, <b>Auflösung</b> und <b>Seitengröße</b>.</li>
<li>Klicken Sie auf <b>Scannen</b>. Beim Dokumenteinzug wird jede eingelegte Seite gescannt.</li>
<li>Klicken Sie auf <b>Weitere Seiten scannen</b>, um weitere hinzuzufügen (legen Sie die nächste Seite auf das Glas oder den nächsten Stapel in
den Einzug), dann auf <b>Fertig</b>, um alle in ein PDF zu übernehmen.</li>
</ol>
<p>Das Fenster listet jeden gefundenen Drucker und Scanner einmal auf, mit seiner Adresse. <b>Aktualisieren</b> sucht
erneut.</p>
<ul>
<li>Neben einem Gerät, das auf mehreren Wegen gefunden wurde, listet eine Dropdownliste die Wege auf, es zu erreichen: Netzwerk: AirScan
(eSCL), Netzwerk: Windows (WSD), Windows-Treiber (WIA), Linux-Treiber (SANE). Ein Drucker, der auf nur einem Weg gefunden wurde,
zeigt stattdessen diesen Weg.</li>
<li><b>(empfohlen)</b> kennzeichnet den besten: den Weg, über den sein letzter Scan lief, sonst AirScan, dann
WSD, dann den Treiber.</li>
<li>Funktioniert ein Weg nicht, wählen Sie dort einen anderen (auch eine Fehlermeldung weist darauf hin).</li>
</ul>
<p>Die Einstellungen werden für das nächste Mal gespeichert:</p>
<ul>
<li><b>Quelle</b>: Flachbett (Glas), Dokumenteinzug oder Dokumenteinzug, beidseitig, sofern der
Scanner diese hat.</li>
<li><b>Farbe</b>: Farbe, Graustufen, Schwarzweiß.</li>
<li><b>Auflösung</b>: was der Scanner anbietet; 300 dpi eignet sich für Dokumente und OCR.</li>
<li><b>Seitengröße</b>: Letter, Legal, A4 oder die größte, die der Scanner zulässt.</li>
</ul>
<p>Während des Scannens zeigt das Fenster den Fortschritt an (nach einigen Sekunden auf einer Seite auch, wie lange
es schon dauert: eine Seite mit 600 dpi in Farbe kann einige Minuten dauern), und <b>Abbrechen</b> hält
ihn an.</p>
<p>Scanner werden auf jedem der unten beschriebenen Wege erreicht. Unter macOS vorerst eSCL und WSD (USB-Scanner
werden dort noch nicht unterstützt). Beim ersten Scan auf einem Mac wird gefragt, ob KanzonasPDF Geräte in Ihrem
lokalen Netzwerk finden darf: Wählen Sie <b>Erlauben</b> (um das später zu ändern: Systemeinstellungen &gt; Datenschutz &amp;
Sicherheit &gt; Lokales Netzwerk).</p>
<p class="tip">Wenn es nicht funktioniert, nennt das Fenster den Grund in einfachen Worten und was Sie versuchen können. Die
letzten Themen dieses Kapitels behandeln die üblichen Fälle.</p>
<h3 id="scan-0">eSCL (AirScan)</h3>
<p>Das treiberlose Scannen von Druckern mit Mopria und Apple AirPrint (die meisten Drucker der letzten
zehn Jahre). Wird im Netzwerk automatisch gefunden.</p>
<h3 id="scan-1">WSD</h3>
<p>Web Services on Devices: das Netzwerkscannen von Microsoft, das viele Drucker anbieten (Dell, Brother,
Canon, Epson, HP, Kyocera, Xerox...). Wird automatisch gefunden.</p>
<p class="tip">Bei vielen Druckern muss WSD zuerst auf der Webseite des Druckers eingeschaltet werden (WSD auf
Aktivieren (Enable) setzen).</p>
<h3 id="scan-2">WIA</h3>
<p>Unter Windows: die Scanner, die Windows selbst kennt, einschließlich USB-Scannern und Scannern, deren Herstellertreiber
installiert ist.</p>
<h3 id="scan-3">SANE</h3>
<p>Unter Linux: die Scanner, die der Befehl scanimage kennt. Installieren Sie das Paket sane-utils;
sane-airscan fügt ihm treiberlose Netzwerkscanner hinzu.</p>
<h3 id="scan-6">Über Adresse hinzufügen...</h3>
<p class="where">Das Fenster Scannen</p>
<p>Wenn Ihr Drucker nicht gefunden wird (Gast-WLAN, manche Router und unterschiedliche Subnetze blockieren die
Erkennung), klicken Sie auf <b>Über Adresse hinzufügen...</b> und geben Sie seine IP-Adresse ein, die auf seinem Bedienfeld oder in seinem
Netzwerkkonfigurationsbericht angezeigt wird (zum Beispiel 192.168.1.20).</p>
<p>KanzonasPDF versucht zuerst eSCL, dann WSD.</p>
<h3 id="scan-9">Den Scan am Drucker starten</h3>
<p>Solange das Fenster einen WSD-Drucker zeigt, bittet KanzonasPDF ihn, diesen Computer als Scanziel aufzuführen
(„KanzonasPDF - “ und der Name des Computers).</p>
<ol>
<li>Wählen Sie im Fenster Scannen den WSD-Drucker und legen Sie die Einstellungen fest (zuerst die Quelle).</li>
<li>Wählen Sie am Bedienfeld des Druckers Scannen, dann Scannen an Computer (WSD).</li>
<li>Wählen Sie den Namen dieses Computers und drücken Sie Start.</li>
</ol>
<p>Die Seiten kommen in das Fenster, mit den Einstellungen des Fensters. Der Drucker vergisst diesen Computer,
wenn das Fenster geschlossen wird.</p>
<p class="tip">Windows fragt einmal, ob KanzonasPDF in privaten Netzwerken zugelassen werden soll: Lassen Sie es zu, sonst kann der
Drucker das Fenster nicht erreichen.</p>
<h3 id="scan-10">Seiten einfügen in</h3>
<ul>
<li><b>Ein neues Dokument</b>: eine nicht gespeicherte Registerkarte; Speichern fragt, wo sie gespeichert werden soll.</li>
<li><b>Dieses Dokument, nach der aktuellen Seite</b>: Strg+Z nimmt sie alle in einem Schritt wieder
heraus.</li>
</ul>
<p>Aktivieren Sie <b>Seiten durchsuchbar machen</b>, um Text erkennen (OCR) auf den neuen Seiten auszuführen.</p>
<h3 id="scan-11">Ordner überwachen...</h3>
<p>Für einen Drucker, der nur in einen Netzwerkordner (Scannen in Netzwerkordner, SMB) oder per FTP scannen kann.</p>
<ol>
<li>Klicken Sie im Fenster Scannen auf <b>Ordner überwachen...</b> und wählen Sie den Ordner, in den der Drucker
scannt.</li>
<li>Scannen Sie am Drucker. Jedes neue PDF oder Bild (JPEG, PNG, TIFF), das dort eintrifft, während das
Fenster geöffnet ist, wird als gescannte Seiten hinzugefügt.</li>
<li>Klicken Sie auf <b>Fertig</b>, wenn alle da sind.</li>
</ol>
<ul>
<li>Eine Datei wird hinzugefügt, sobald sie nicht mehr wächst und vollständig aussieht; eine Datei, die eine Minute lang
unvollständig bleibt, wird als unvollständig gemeldet.</li>
<li>Verknüpfungen zu Dateien an anderen Orten werden ignoriert.</li>
<li>Ein PDF (aus dem Ordner oder vom Scanner) bringt nur Zeichnung und Text seiner Seiten mit, ohne Links,
Formularfelder oder Kommentare.</li>
</ul>
<h3 id="scan-12">Keine Scanner gefunden</h3>
<p>Computer und Drucker müssen im selben Netzwerk sein (nicht in einem Gast-WLAN); versuchen Sie Über Adresse
hinzufügen mit der IP-Adresse des Druckers.</p>
<p>Wenn Windows fragt, ob KanzonasPDF private Netzwerke verwenden darf, lassen Sie es zu: Nur so kommen die Antworten
der Drucker zurück.</p>
<h3 id="scan-13">Das WSD-Scannen ist ausgeschaltet</h3>
<ol>
<li>Öffnen Sie die Webseite des Druckers: Geben Sie in einem Webbrowser http:// und seine IP-Adresse ein.</li>
<li>Suchen Sie WSD (oft unter Netzwerk, Protokolle oder Dienste) und setzen Sie es auf Aktivieren (Enable).</li>
<li>Speichern Sie, und klicken Sie dann im Fenster Scannen auf <b>Aktualisieren</b>.</li>
</ol>
<h3 id="scan-14">Der Scanner nimmt keinen Scan vom Computer an</h3>
<p>Manche Drucker scannen nur, wenn der Scan an ihrem eigenen Bedienfeld gestartet wird: Lassen Sie das Fenster Scannen geöffnet,
mit dem gewählten Drucker, und wählen Sie dann am Drucker Scannen an Computer (WSD) und den Namen dieses
Computers.</p>
<h3 id="scan-15">Ein Dell E525w oder ein ähnlicher Drucker</h3>
<ol>
<li>Schalten Sie WSD auf seiner Webseite ein (siehe oben).</li>
<li>Klicken Sie in KanzonasPDF auf Scannen (vom Computer aus gestartet).</li>
<li>Nimmt der Drucker den Scan nicht an, starten Sie ihn am Bedienfeld des Druckers mit Scannen an Computer
(WSD) und dem Namen dieses Computers (vom Drucker aus gestartet).</li>
</ol>
<p>Wenn beides nicht funktioniert, verwenden Sie Details kopieren.</p>
<h3 id="scan-16">Details kopieren</h3>
<p>Kopiert, was gefunden wurde, und die Antworten des Scanners selbst (nichts Persönliches; Seriennummern werden
weggelassen). Wenn Ihr Scanner weiterhin nicht funktioniert, fügen Sie sie in ein Issue auf der GitHub-Seite von KanzonasPDF ein, damit
er unterstützt werden kann.</p>
<h3 id="scan-safety">Sicherheit</h3>
<p>KanzonasPDF kommuniziert nur mit dem Scanner, den Sie wählen (oder der Adresse, die Sie eingeben), liest seine Antworten mit
strengen Grenzen für Größe und Zeit und sendet nichts an andere Stellen. Netzwerkscanner verwenden für HTTPS eigene,
selbstsignierte Zertifikate; ein solches wird nur für seinen Scanner akzeptiert.</p>
<p>Eine gescannte Datei (etwa ein mehrseitiges TIFF) darf insgesamt höchstens 6.000 Megapixel haben, weit mehr als 100
Letter-Seiten in Farbe mit 600 dpi: Scannen Sie weniger Seiten auf einmal oder mit geringerer Auflösung.</p>


<h2 id="printprod">Druckproduktion (Registerkarte Drucken)</h2>
<p class="intro">Was ein Blatt braucht, bevor es zum Plotter oder in die Druckerei geht. Die
Registerkarte <b>Drucken</b> enthält diese Befehle neben Drucken und Zuschneiden; sie stehen auch unter <b>Seiten &gt; Druckproduktion</b>.</p>
<h3 id="printprod-0">Seitenrahmen festlegen</h3>
<p class="where">Seiten &gt; Druckproduktion &gt; Seitenrahmen festlegen...; Registerkarte Drucken &gt; Vorbereiten &gt;
Seitenrahmen</p>
<ol>
<li>Wählen Sie <b>Seiten &gt; Druckproduktion &gt; Seitenrahmen festlegen...</b>.</li>
<li>Wählen Sie für jeden Rahmen <b>Unverändert lassen</b>, <b>Festlegen</b> oder <b>Entfernen</b>.</li>
<li>Legen Sie einen Rahmen über seine Abstände vom Seitenrand fest, so wie die Seite angezeigt wird (positive Abstände gehen nach innen), in Punkt,
Zoll oder Millimeter.</li>
<li>Wählen Sie die Seiten: alle Seiten, die aktuelle Seite oder eine Liste von Seiten.</li>
</ol>
<p>Neben dem Zuschnittrahmen (dem, was angezeigt wird) kann eine PDF-Seite Folgendes haben:</p>
<ul>
<li>einen <b>Endformat-Rahmen</b>: das fertige Format, an dem das Blatt geschnitten wird;</li>
<li>einen <b>Anschnitt-Rahmen</b>: wie weit die Zeichnung über das Endformat hinausreicht, damit nach dem
Schneiden kein weißer Rand bleibt;</li>
<li>einen <b>Objekt-Rahmen</b>: den eigentlichen Inhalt.</li>
</ul>
<p>Ein Rahmen muss innerhalb des ganzen Blatts der Seite liegen (ihres Medienrahmens), und der Anschnitt-Rahmen muss
den Endformat-Rahmen enthalten: Andernfalls wird ein Hinweis angezeigt und nichts geändert. Strg+Z macht es rückgängig.</p>
<h3 id="printprod-1">Seitenrahmen anzeigen</h3>
<p class="where">Seiten &gt; Druckproduktion &gt; Seitenrahmen anzeigen; Ansicht &gt; Seitenrahmen anzeigen;
Registerkarte Drucken &gt; Anzeigen</p>
<p>Umrandet die Rahmen, die eine Seite hat, jeweils mit ihrem Namen in einer Ecke (Endformat-Rahmen, Anschnitt-Rahmen, Objekt-Rahmen), nur auf dem
Bildschirm:</p>
<ul>
<li>den Endformat-Rahmen in Grün;</li>
<li>den Anschnitt-Rahmen in Rot;</li>
<li>den Objekt-Rahmen in Blau.</li>
</ul>
<h3 id="printprod-2">Haarlinien korrigieren</h3>
<p class="where">Seiten &gt; Druckproduktion &gt; Haarlinien korrigieren...; Registerkarte Drucken &gt; Vorbereiten</p>
<ol>
<li>Wählen Sie <b>Seiten &gt; Druckproduktion &gt; Haarlinien korrigieren...</b>.</li>
<li>Legen Sie <b>Linien dünner als</b> und <b>Zeichnen mit</b> fest (standardmäßig 0.25 pt).</li>
<li>Wählen Sie die Seiten: alle Seiten, die aktuelle Seite oder eine Liste von Seiten.</li>
</ol>
<p>Linien, die dünner als die gewählte Breite gezeichnet sind, werden mit der gewählten Breite gezeichnet. Eine Breite von 0 ist
eingeschlossen: Sie bedeutet „so dünn, wie das Gerät zeichnen kann“, auf einem Plotter oft zu blass.</p>
<p>Es wirkt auf die eigene Zeichnung der Seite und auf die Zeichnungsgruppen, die sie platziert (eine Gruppe, die auch andere Seiten
platzieren, erhält ihre breiteren Linien auch dort); alles andere an jeder Linie bleibt gleich.
Markierungen behalten ihre eigenen Breiten. Strg+Z macht es rückgängig.</p>
<h3 id="printprod-3">Für Druck prüfen</h3>
<p class="where">Seiten &gt; Druckproduktion &gt; Für Druck prüfen...; Registerkarte Drucken &gt;
Vorbereiten</p>
<p>Listet nach Art geordnet auf, was in der Druckerei häufig schiefgeht, jeweils mit der Seite. Doppelklicken Sie auf eine Zeile, um
dorthin zu springen.</p>
<ul>
<li>Nicht eingebettete Schriften (der Drucker setzt eine andere ein).</li>
<li>Bilder mit weniger als 150 Pixel pro Zoll in ihrer Druckgröße.</li>
<li>Bilder in RGB-Farben (eine Vierfarbdruckmaschine wandelt sie um).</li>
<li>Gemischte Blattformate.</li>
<li>Seiten ohne Endformat-Rahmen oder ohne Anschnitt darüber hinaus.</li>
<li>Linien dünner als 0.25 pt, mit einer Schaltfläche für Haarlinien korrigieren.</li>
</ul>
<p class="tip">Es ist eine schnelle Prüfung auf häufige Probleme, kein Preflight nach einem Druckstandard
wie PDF/X.</p>
<h3 id="printprod-4">Schnittmarken</h3>
<p class="where">Datei &gt; Drucken..., Schnittmarken</p>
<p>Marken an den Ecken des Endformat-Rahmens jeder Seite, außerhalb davon, und die Zeichnung bis zum
Anschnitt-Rahmen gedruckt. Eine Seite ohne Endformat-Rahmen wird an ihren Rändern markiert.</p>
<p>Sie stehen nur auf dem Papier: Die Datei wird nicht geändert. Der Endformat-Rahmen samt Platz für die Marken wird
in der dort eingestellten Größe gedruckt (An Papier anpassen, Originalgröße oder Benutzerdefinierter Maßstab).</p>


<h2 id="forms">Formulare</h2>
<p class="intro">Füllen Sie Formulare aus und erstellen Sie eigene: Felder, Berechnungen, Formate und Prüfungen, die
auch Acrobat und andere Reader beachten.</p>
<h3 id="forms-0">Ausfüllen</h3>
<ol>
<li>Wählen Sie Auswählen oder Hand.</li>
<li>Klicken Sie auf ein Feld und füllen Sie es aus.</li>
</ol>
<ul>
<li>Optionsfelder mit demselben Gruppennamen schließen sich gegenseitig aus: Wenn Sie eines wählen, werden die anderen seiner
Gruppe abgewählt.</li>
<li>Die maximale Länge eines Felds wird eingehalten.</li>
<li>Eine Dropdownliste, die es erlaubt, nimmt auch einen eingegebenen Wert an (<b>Wert eingeben...</b>).</li>
</ul>
<p>KanzonasPDF führt nie das JavaScript eines Formulars aus. Es erkennt die Standardberechnungen, -formate
und -prüfungen, die Acrobat schreibt, und führt sie selbst aus (siehe unten). Jedes andere Skript bleibt in der Datei,
wird aber nicht ausgeführt, sodass sich das, was es berechnen würde, nicht aktualisiert: Prüfen Sie es, oder füllen Sie ein solches Formular in Acrobat
Reader aus.</p>
<h3 id="forms-1">Nächstes Formularfeld</h3>
<p class="shortcut">Tab / Umschalt+Tab</p>
<p class="where">Formulare &gt; Nächstes Formularfeld; Formulare &gt; Vorheriges Formularfeld</p>
<p><b>Formulare &gt; Nächstes Formularfeld</b> (Tab) und <b>Formulare &gt; Vorheriges Formularfeld</b> (Umschalt+Tab)
durchlaufen die Felder in der Tab-Reihenfolge der Seite. Sofern sie nicht mit Tab-Reihenfolge festlegen... anders festgelegt wurde,
ist das Seite für Seite, von oben nach unten und von links nach rechts, so wie die Seite angezeigt wird, auch auf einer gedrehten
Seite.</p>
<ul>
<li>Das aktuelle Feld erhält einen orangefarbenen Umriss. Esc entfernt den Umriss.</li>
<li>Ein Textfeld wird zur Eingabe geöffnet: Tab geht weiter, Umschalt+Tab geht zurück.</li>
<li>Drücken Sie bei einem Kontrollkästchen, Optionsfeld, einer Dropdownliste, einem Unterschrifts- oder Initialenfeld <b>Leertaste</b> oder
<b>Enter</b>, um es auszufüllen.</li>
</ul>
<p>Tab durchläuft die Felder mit Auswählen oder der Hand auch nach einem Klick auf eine Schaltfläche der Symbolleiste oder des
Menübands.</p>
<h3 id="forms-2">Formularfelder hervorheben</h3>
<p class="where">Ansicht &gt; Formularfelder hervorheben; Formulare &gt; Formularfelder hervorheben; Registerkarte Formulare &gt;
Anzeigen; Einstellungen &gt; Seiten und Anzeige</p>
<p>Standardmäßig eingeschaltet. Es hinterlegt jedes ausfüllbare Feld blau mit einem blauen Umriss; Pflichtfelder erhalten einen
roten Umriss. Die Hinterlegung erscheint nur auf dem Bildschirm.</p>
<h3 id="forms-3">Erstellen</h3>
<p class="where">Menü Formulare; Registerkarte Formulare &gt; Felder hinzufügen; Werkzeuge &gt; Formularfelder</p>
<ol>
<li>Wählen Sie ein Feldwerkzeug: <b>Formulare &gt; Textfeld</b>, <b>Kontrollkästchen</b>, <b>Optionsfeld</b>,
<b>Dropdownliste</b>, <b>Unterschriftsfeld</b> oder <b>Initialenfeld</b>.</li>
<li><b>Klicken</b> Sie auf das, was das Formular für die Antwort vorgedruckt hat: Das Feld übernimmt dessen Größe. Oder
<b>ziehen</b> Sie, um ein Feld genau in der gezogenen Größe zu erstellen.</li>
</ol>
<p>Während Sie zeigen, zeigt ein grüner gestrichelter Rahmen, was ein Klick erstellen würde. Ein Klick passt:</p>
<ul>
<li>ein Kontrollkästchen oder Optionsfeld an ein gedrucktes Quadrat oder Kästchenzeichen an (auch an die Kontrollkästchen von
Word);</li>
<li>ein Text-, Dropdown-, Unterschrifts- oder Initialenfeld an eine leere Linie an, gezeichnet oder als Unterstriche getippt
(das Feld sitzt darauf, auf ihrer ganzen Länge, nicht höher als der Platz darüber), oder an ein leeres Kästchen oder eine leere
Tabellenzelle.</li>
</ul>
<p>Wo nichts gedruckt ist, erstellt ein Klick ein Feld in der üblichen Größe. Doppelklicken Sie auf ein Feld (mit einem
Formularwerkzeug) oder klicken Sie mit der rechten Maustaste darauf, um seine Feldeigenschaften zu öffnen.</p>
<p class="tip">Auf der Registerkarte Formulare des Menübands enthält die Gruppe <b>Intelligente Formulare</b> Felder erkennen, Feldeigenschaften, Tab-Reihenfolge und Pflichtfelder prüfen (die Befehle unten).</p>
<h3 id="forms-sign">Unterschrifts- und Initialenfelder</h3>
<p>Ein <b>Initialenfeld</b> funktioniert wie ein Unterschriftsfeld: Wer das Formular ausfüllt, klickt darauf, um
dort seine gespeicherten Initialen zu setzen.</p>
<ul>
<li>Mit dem Werkzeug Auswählen wählt ein Klick ein Unterschrifts- oder Initialenfeld aus (Entf entfernt es), und
ein Doppelklick unterschreibt es.</li>
<li>Die Hand unterschreibt es mit einem Klick.</li>
</ul>
<p>Ein Feld wird einmal unterschrieben: Wenn Sie es erneut unterschreiben, werden Sie gefragt, ob die Unterschrift (oder die Initialen) darin
ersetzt werden soll. Ja nimmt die alte heraus und setzt die neue ein (ein Rückgängig bringt die alte zurück); Nein lässt
es, wie es ist.</p>
<h3 id="forms-select">Felder auswählen und löschen</h3>
<p class="shortcut">Entf</p>
<ul>
<li>Ein gerade platziertes Feld ist ausgewählt: <b>Entf</b> entfernt es wieder.</li>
<li>Objekte bearbeiten und der CAD-Mausmodus wählen ein Feld ebenfalls mit einem Klick aus, vor dem Text oder der
Zeichnung der Seite darunter: Das Feld liegt obenauf.</li>
<li>Ein Auswahlrahmen (Auswählen, Objekte bearbeiten oder ein CAD-Fenster- oder Kreuzungsrahmen oder Lasso) nimmt die
Felder darin zusammen mit dem Rest auf. Ein CAD-Rahmen oder Lasso hebt sie beim Aufziehen hervor, wie alles
andere, was er aufnimmt. Entf entfernt sie alle.</li>
<li><b>Strg+Klick</b> auf ein weiteres Feld (mit einem Formularwerkzeug, Objekte bearbeiten oder dem CAD-Mausmodus) wählt
es zusätzlich aus oder nimmt es aus der Auswahl heraus.</li>
</ul>
<p>Um <b>ein Feld zu löschen</b>, klicken Sie mit der rechten Maustaste darauf &gt; <b>Feld löschen</b> (mit jedem Werkzeug, auch bei einem
Unterschriftsfeld), oder wählen Sie es mit einem Formularwerkzeug aus und drücken Sie Entf.</p>
<h3 id="forms-arrange">Felder ausrichten, kopieren und einfügen</h3>
<p class="where">Registerkarte Anordnen &gt; Ausrichten und Verteilen; Menü Bearbeiten</p>
<p>Wenn mehrere Felder ausgewählt sind, richten <b>Ausrichten</b> und <b>Verteilen</b> (Anordnen) sie aus.</p>
<p><b>Kopieren</b> (Strg+C) und <b>Einfügen</b> (Strg+V) erstellen neue Felder derselben Arten und Einstellungen
dort, wo sich die Maus befindet, jedes mit einem eigenen Namen (ein eingefügtes Optionsfeld tritt seiner Gruppe bei).
<b>Ausschneiden</b> (Strg+X) entfernt die Felder.</p>
<h3 id="forms-4">Formularfelder erkennen...</h3>
<p class="where">Formulare &gt; Formularfelder erkennen...; Rechtsklick auf die Seite mit einem Formularwerkzeug; Registerkarte
Formulare &gt; Intelligente Formulare &gt; Felder erkennen</p>
<p>Findet, wohin in einem flachen Formular Felder gehören: einem PDF ohne Felder oder einem gescannten nach
Text erkennen (OCR).</p>
<ol>
<li>Wählen Sie <b>Formulare &gt; Formularfelder erkennen...</b>.</li>
<li>Prüfen Sie die Liste der Funde; jeder wird auch auf der Seite als orangefarbener gestrichelter Rahmen angezeigt.
Deaktivieren Sie, was Sie nicht möchten (<b>Alles auswählen</b> / <b>Nichts auswählen</b>), und ändern Sie einen Namen oder eine
Art.</li>
<li>Klicken Sie auf <b>Felder erstellen</b>. Es erstellt sie in einem Schritt (Strg+Z macht es rückgängig).</li>
</ol>
<p>Es sucht nach:</p>
<ul>
<li>leeren Linien nach einer Beschriftung („Name: ____“, gezeichnet oder als Unterstriche getippt) oder mit ihrer Beschriftung
darunter;</li>
<li>leeren Kästchen und Tabellenzellen neben einer Beschriftung oder unter einer Spaltenüberschrift (Menge 1, Menge 2,
...);</li>
<li>Kästchen mit einer kleinen Beschriftung darin;</li>
<li>kleinen Quadraten mit einer Beschriftung daneben: Kontrollkästchen, auch die Kästchen eines in Word erstellten Formulars,
die Buchstaben der Schriftart Wingdings sind;</li>
<li>Linien ohne eigene Beschriftung direkt unter einer Linie, die ein Feld erhalten hat (die zweite Zeile einer Adresse,
die Linien unter „Bitte beschreiben Sie ...“), die nach ihr benannt werden.</li>
</ul>
<p>Jedes Feld wird nach seiner Beschriftung benannt. Eine Beschriftung „Signature“ oder „Initials“ erstellt ein Unterschrifts- oder
Initialenfeld und eine Beschriftung „Date“ ein Datumsfeld.</p>
<p class="tip">Es geht eher vorsichtig als eifrig vor: Eine Linie oder ein Kästchen ohne Beschriftung in der Nähe, unterstrichener Text
(auch eine Überschrift), die Linien zwischen Absätzen und der Rahmen der Seite bleiben unberührt; fügen Sie daher jedes
übersehene Feld mit den Werkzeugen oben hinzu.</p>
<h3 id="forms-5">Feldeigenschaften...</h3>
<p class="where">Formulare &gt; Feldeigenschaften...; Rechtsklick auf ein Feld; Registerkarte Formulare &gt; Intelligente
Formulare</p>
<p>Wählen Sie das Feld zuerst mit einem Formularwerkzeug aus oder springen Sie mit Tab dorthin. Jede Änderung ist ein Rückgängig-Schritt. Die
Registerkarten:</p>
<ul>
<li><b>Allgemein</b>: Name, QuickInfo (angezeigt, wenn der Zeiger auf dem Feld ruht), Erforderlich,
Schreibgeschützt, die Auswahlmöglichkeiten einer Dropdownliste und ihre Position in der Tab-Reihenfolge.</li>
<li><b>Format</b> (Textfelder): Zahl, Prozent, Datum oder Spezial (unten). Der Wert wird unformatiert gespeichert
(1234.5) und formatiert angezeigt ($1,234.50).</li>
<li><b>Validierung</b>: ein Bereich, in dem der Wert liegen muss (Von / Bis; bei einem Prozentfeld bezogen auf den
gespeicherten Bruch: 0 bis 1 für 0% bis 100%, wie in Acrobat).</li>
<li><b>Berechnung</b>: Der Wert des Felds ist die Summe, das Produkt, der Durchschnitt, das Minimum oder Maximum der
Felder, die Sie aktivieren, oder eine Formel (unten).</li>
</ul>
<p>Die Formate:</p>
<ul>
<li><b>Zahl</b>: Dezimalstellen, Trennzeichenformat wie 1,234.56 oder 1.234,56, ein Währungssymbol
vor oder nach der Zahl, negative Zahlen mit Minuszeichen oder in Klammern.</li>
<li><b>Prozent</b>: Eine eingegebene Zahl ist ein Prozentwert, also wird 25 oder 25% als 25.00% angezeigt und 0.5 als 0.50%.
Der Wert wird als Bruch gespeichert, 0.25, sodass die Prozentberechnungen von Acrobat weiterhin funktionieren; Acrobat
selbst würde eine bloße 25 als 2500.00% anzeigen.</li>
<li><b>Datum</b>: ein Format wie mm/dd/yyyy: d Tag, m Monat, mmm Jan, mmmm Januar, yy oder yyyy
Jahr.</li>
<li><b>Spezial</b>: Postleitzahl (ZIP), ZIP+4-Code, Telefonnummer, Sozialversicherungsnummer.</li>
</ul>
<p>Eine Formel, etwa <b>Preis * Menge + Versand</b>, besteht aus Feldnamen, Zahlen, + - * / und
Klammern.</p>
<ul>
<li>Ein Name mit Leerzeichen erhält vor jedem Leerzeichen einen Backslash: Position\\ 1.</li>
<li>Bis zu 50 ineinander verschachtelte Klammern oder Vorzeichen und 250 Terme hintereinander. Eine längere Formel in einem
Formular von anderswo wird als Benutzerdefinierte Berechnung (wird nicht ausgeführt) angezeigt.</li>
</ul>
<h3 id="forms-6">Berechnete Felder</h3>
<p>Sie werden berechnet, sobald ein Feld, das sie verwenden, ausgefüllt ist (Enter, Tab oder ein Klick an eine andere Stelle),
jedes nach den Feldern, die es verwendet, sodass eine Zwischensumme in eine Gesamtsumme einfließt.</p>
<ul>
<li>Ein leeres Feld zählt als 0, und eine Division durch null lässt das Ergebnis leer.</li>
<li>Wenn ein Feld (oder die Seite, auf der es steht) gelöscht wird, werden die Felder, die es verwendet haben, ohne es neu
berechnet.</li>
<li>In ein berechnetes Feld wird nichts eingegeben.</li>
</ul>
<p>KanzonasPDF berechnet sie mit einem eigenen kleinen Formelleser und speichert sie so, wie Acrobat es
tut (mit seinem Standard AFSimple_Calculate und der vereinfachten Feldnotation, mit der Berechnungsreihenfolge des Formulars),
sodass Acrobat und andere Reader sie ebenfalls berechnen. Ein in Acrobat erstelltes Formular mit solchen
Berechnungen wird hier genauso berechnet. Jedes andere Berechnungsskript wird in den
Feldeigenschaften als Benutzerdefinierte Berechnung (wird nicht ausgeführt) angezeigt.</p>
<h3 id="forms-7">Prüfung der Eingaben</h3>
<p>Ein Zahlen-, Prozent-, Telefon-, Postleitzahlen- oder Sozialversicherungsfeld nimmt beim Tippen nur die passenden Zeichen
an. Ein Wert, der nicht zum Format des Felds passt (ein Datum, das es nicht gibt, eine Telefonnummer
mit zu wenigen Ziffern) oder nicht in seinem Bereich liegt, wird abgelehnt: Eine Meldung nennt den Grund, das Feld behält seinen alten Wert
und öffnet sich erneut mit Ihrer Eingabe, damit Sie sie korrigieren können.</p>
<p>Formate und Prüfungen werden als die Standardformate und -prüfungen von Acrobat gespeichert (AFNumber_Format, AFDate_FormatEx,
AFRange_Validate und ähnliche), sodass andere Reader sie ebenfalls anwenden.</p>
<h3 id="forms-8">Pflichtfelder</h3>
<p class="where">Formulare &gt; Pflichtfelder prüfen; Registerkarte Formulare &gt; Intelligente Formulare &gt; Pflichtfelder
prüfen</p>
<p>Beim Speichern und Drucken werden Pflichtfelder, die noch leer sind, rot markiert und in einem
Hinweis oben im Dokument genannt (<b>Zum ersten wechseln</b> führt Sie dorthin). Die Datei wird trotzdem gespeichert oder
gedruckt.</p>
<p><b>Formulare &gt; Pflichtfelder prüfen</b> tut jederzeit dasselbe. Das Ausfüllen eines markierten Felds
entfernt seine Markierung.</p>
<h3 id="forms-9">Tab-Reihenfolge festlegen...</h3>
<p class="where">Formulare &gt; Tab-Reihenfolge festlegen...; Rechtsklick mit einem Formularwerkzeug; Registerkarte Formulare &gt; Intelligente
Formulare &gt; Tab-Reihenfolge</p>
<p>Die Reihenfolge, in der Tab die Felder einer Seite durchläuft:</p>
<ul>
<li><b>Nach Zeilen</b> oder <b>Nach Spalten</b>, für diese Seite oder alle Seiten;</li>
<li><b>Manuell</b>: Ziehen Sie die Felder in der Liste, oder verwenden Sie Nach oben und Nach unten.</li>
</ul>
<p>Sie wird in der Seite gespeichert, sodass andere Reader ihr ebenfalls folgen. <b>Position in der Tab-Reihenfolge</b> in den
Feldeigenschaften verschiebt ein einzelnes Feld.</p>


<h2 id="sign">Unterschriften, Kennwörter, Schwärzung</h2>
<p class="intro">Unterschreiben Sie von Hand oder mit einem Zertifikat, fügen Sie ein Datum ein, schwärzen Sie, was nicht gesehen werden darf, und legen Sie
Kennwörter fest. Alles hier finden Sie im Menü <b>Schützen</b> und auf der Registerkarte Schützen.</p>
<h3 id="sign-0">Handschriftliche Unterschrift / Initialen</h3>
<p class="shortcut">G / I</p>
<p class="where">Schützen &gt; Unterschrift; Schützen &gt; Initialen; Registerkarte Schützen &gt; Unterschreiben; Registerkarte Start &gt;
Unterschrift (Initialen unter dem Pfeil)</p>
<ol>
<li>Wählen Sie <b>Unterschrift</b> (G) oder <b>Initialen</b> (I).</li>
<li>Richten Sie sie beim ersten Mal ein: Zeichnen Sie sie oder laden Sie ein Bild davon, optional mit einer PIN.</li>
<li>Klicken Sie dorthin, wo sie hingehört, oder <b>ziehen Sie einen Rahmen auf</b>, um ihre Größe zu wählen: Sie wird so breit platziert, wie Sie ziehen
(die Höhe folgt ihren Proportionen).</li>
</ol>
<p>Danach ist wieder das eigene Werkzeug des Mausmodus aktiv (Hand, Auswählen oder Objekte bearbeiten im CAD-Modus),
damit Sie nicht versehentlich eine zweite platzieren.</p>
<ul>
<li><b>Alt+Mausrad</b> über der Seite vor dem Klick macht die durchscheinende Unterschrift oder die Initialen größer oder kleiner, um 10 % je
Raste (von einem Viertel bis zum Vierfachen der üblichen Größe), und die untere Leiste zeigt, wie groß. Jede behält ihre
eigene Größe, in allen Dokumenten, bis Sie KanzonasPDF schließen.</li>
<li>Um Ihre Unterschrift oder Initialen später zu ersetzen, verwenden Sie Datei &gt; Einstellungen &gt; Sie &gt; Meine Unterschrift einrichten... oder Meine
Initialen einrichten....</li>
<li>Die Größe für einen Klick wird unter Datei &gt; Einstellungen &gt; Sie festgelegt (anfangs 2 in für eine Unterschrift und
0.75 in für Initialen).</li>
<li>Wie jedes Bild auf der Seite kann eine platzierte Unterschrift mit Objekte bearbeiten verschoben oder gelöscht werden
(oder mit Strg+Z direkt nach dem Platzieren).</li>
</ul>
<p>Die erste Unterschrift in einem Dokument fragt, ob es auch geschützt werden soll:</p>
<ul>
<li><b>Nur unterschreiben</b> (Eingabe) lässt es, wie es ist, und das brauchen die meisten
unterschriebenen Dokumente.</li>
<li><b>Mit Kennwort schützen...</b> setzt beim Speichern ein Berechtigungskennwort, wie es
Schützen &gt; Sicherheitseigenschaften (Kennwörter und Berechtigungen)... jederzeit tut.</li>
<li><b>Nicht mehr fragen</b>, aktiviert, beendet die Frage dauerhaft; Sicherheitseigenschaften
schützt ein Dokument trotzdem, wann immer Sie wollen.</li>
</ul>
<p><b>Was ein Kennwort nicht beweist:</b> Ein Berechtigungskennwort bittet PDF-Programme, keine
Änderungen zuzulassen, beweist aber nicht, dass nichts geändert wurde. Eine Unterschrift mit
Schützen &gt; Mit Zertifikat digital signieren... tut das.</p>
<h3 id="sign-1">Datum</h3>
<p class="shortcut">Strg+;</p>
<p class="where">Schützen &gt; Datum; Registerkarte Schützen &gt; Unterschreiben</p>
<ol>
<li>Wählen Sie <b>Datum</b>.</li>
<li>Klicken Sie dorthin, wo das heutige Datum hingehört, zum Beispiel neben eine Unterschrift oder in das eigene Datumsfeld
eines Dokuments.</li>
</ol>
<p>Vor dem Klick erscheint das heutige Datum halbtransparent unter dem Mauszeiger, genau dort, wo
der Klick es schreibt: Der Mauszeiger zeigt, wo seine Buchstaben beginnen, auf der Linie, auf der
sie stehen.</p>
<p>Es ist vom Unterschreiben getrennt, sodass ein Formular, das bereits ein Datum druckt, keines doppelt erhält. Das Format
(etwa 10/08/2026 oder October 08, 2026) wird unter Datei &gt; Einstellungen &gt; Sie festgelegt.</p>
<p>Das Datieren eines Formularfelds (und das Unterschreiben eines Unterschrifts- oder Initialenfelds) funktioniert in einem geschützten Formular, das
das Ausfüllen von Formularfeldern und Unterschreiben erlaubt.</p>
<h3 id="sign-2">Unterschrift oder Initialen an mehreren Stellen</h3>
<p class="where">Schützen &gt; Unterschrift oder Initialen an mehreren Stellen...; Registerkarte Schützen &gt; Unterschreiben</p>
<p>Setzt Ihre Initialen (oder Unterschrift) in einem Schritt auf viele Seiten:</p>
<ul>
<li>auf alle Seiten, alle außer der ersten oder letzten oder auf Seiten, die Sie auflisten;</li>
<li>an dieselbe Stelle wie die zuletzt platzierte oder in eine Ecke (oder unten in die Mitte).</li>
</ul>
<h3 id="sign-3">Unterschreiben als</h3>
<p class="where">Schützen &gt; Unterschreiben als; Registerkarte Schützen &gt; Unterschreiben (die Schaltfläche zeigt den Namen der
unterschreibenden Person)</p>
<p>Wenn mehr als eine Person auf diesem Computer unterschreibt (etwa Sie und Ihr Ehepartner), behält jede ihre
eigene Unterschrift, ihre Initialen und ihre PIN.</p>
<ul>
<li>Unterschreiben als listet alle auf: Wählen Sie, wer jetzt unterschreibt. Unterschrift, Initialen, Unterschriftsfelder, Mehrfach
und Platzhalter verwenden die Angaben dieser Person.</li>
<li><b>Person hinzufügen...</b> fragt nach einem Namen und unterschreibt als diese Person; ihre Unterschrift und Initialen werden
beim ersten Unterschreiben eingerichtet.</li>
<li><b>Personen und ihre Unterschriften...</b> öffnet Datei &gt; Einstellungen &gt; Sie.</li>
</ul>
<p>Die PIN jeder Person wird bei jedem Start der App einmal abgefragt.</p>
<h3 id="sign-4">Platzhalter für Unterschrift hinzufügen</h3>
<p class="where">Schützen &gt; Platzhalter für Unterschrift hinzufügen; Registerkarte Schützen &gt; Platzhalter</p>
<ol>
<li>Wählen Sie <b>Platzhalter für Unterschrift hinzufügen</b>.</li>
<li>Ziehen Sie Rahmen dort auf, wo Unterschriften oder Initialen hingehören (welche davon, wählen Sie unter Eigenschaften).</li>
<li>Wählen Sie <b>Schützen &gt; Alle Unterschriftsplatzhalter anwenden</b>: Es füllt jeden mit Ihrer gespeicherten
Unterschrift oder Ihren Initialen und dem Datum.</li>
</ol>
<h3 id="sign-5">Mit Zertifikat digital signieren</h3>
<p class="where">Schützen &gt; Mit Zertifikat digital signieren...; Registerkarte Schützen &gt; Digitale
Signaturen</p>
<p>Signiert das Dokument mit einem Zertifikat, optional mit einer Sperre gegen Änderungen (Zertifizieren). Die
signierte Kopie wird als neue Datei gespeichert und geöffnet. Wählen Sie, woher das Zertifikat stammt:</p>
<ul>
<li><b>In Windows gespeichertes Zertifikat</b> (nur Windows; unter Linux oder macOS nicht angezeigt): Die Liste
zeigt die Signaturzertifikate in Ihrem Windows-Zertifikatspeicher „Eigene Zertifikate“, dieselben, die Adobe Acrobat und
PDF-XChange Editor verwenden (öffnen Sie certmgr.msc &gt; Eigene Zertifikate &gt; Zertifikate, um sie zu sehen). Windows
übernimmt das Signieren, daher funktionieren auch Zertifikate, deren Schlüssel nicht kopiert werden kann, Smartcards und USB-Token;
Windows fragt nach der PIN, wenn der Schlüssel eine benötigt. Um dort eine .pfx/.p12-Datei hinzuzufügen, doppelklicken Sie darauf.
KanzonasPDF merkt sich das zuletzt verwendete Zertifikat.</li>
<li><b>Mein persönliches Zertifikat</b>: eines, das KanzonasPDF beim ersten Mal für Sie erstellt. Es signiert
nur Dokumente. Es ist keine Zertifizierungsstelle und kann keine anderen Zertifikate ausstellen.</li>
<li><b>Zertifikatsdatei</b>: eine .pfx/.p12-Datei einer Zertifizierungsstelle oder Ihrer Firma, mit
ihrem Kennwort.</li>
</ul>
<p>Signierte Dateien werden schreibgeschützt geöffnet, damit die Signatur gültig bleibt (eine Datei, deren Signaturfelder
alle leer sind, ist nicht signiert und wird normal geöffnet).</p>
<ul>
<li><b>Schützen &gt; Details der digitalen Signatur...</b> zeigt, wer signiert hat und ob die Signatur noch
gültig ist.</li>
<li><b>Schützen &gt; Alle digitalen Signaturen löschen...</b> entfernt sie (die leeren Felder bleiben).</li>
</ul>
<h3 id="sign-6">Dokument mit Zeitstempel versehen</h3>
<p class="where">Schützen &gt; Dokument mit Zeitstempel versehen...; Registerkarte Schützen &gt; Digitale Signaturen</p>
<ol>
<li>Speichern Sie zuerst Ihre Änderungen.</li>
<li>Wählen Sie <b>Schützen &gt; Dokument mit Zeitstempel versehen...</b> und wählen Sie einen Zeitserver (kostenlos; er benötigt eine
Internetverbindung).</li>
<li>Wählen Sie, wo die Kopie mit Zeitstempel gespeichert werden soll.</li>
</ol>
<p>Holt einen vertrauenswürdigen Zeitstempel von einem kostenlosen Zeitserver im Internet, der belegt, dass die Datei zu diesem Zeitpunkt unverändert
existierte. Er wird als neue Kopie gespeichert, die dann geöffnet wird.</p>
<h3 id="sign-7">Schwärzung</h3>
<p class="shortcut">Umschalt+R</p>
<p class="where">Schützen &gt; Schwärzung (auch Dokument &gt; Schwärzung); Registerkarte Schützen &gt;
Schwärzen</p>
<ol>
<li>Markieren Sie Bereiche mit dem Werkzeug <b>Schwärzen (Text oder Bereich markieren)</b>, oder suchen Sie Text mit <b>Suchen und schwärzen...</b>.</li>
<li>Wählen Sie die Schwärzungsmarkierungen nach Bedarf aus, verschieben Sie sie und ändern Sie ihre Größe.</li>
<li>Wenden Sie sie an: <b>Ausgewählte Schwärzungen anwenden</b> wendet nur die ausgewählten an, <b>Schwärzungen
anwenden...</b> wendet alle an.</li>
</ol>
<p><b>Anwenden entfernt, statt nur abzudecken:</b></p>
<ul>
<li>den Text, die Bilder und die Strichgrafik unter einer Markierung;</li>
<li>jedes <b>Formularfeld und jede Markierung</b>, die eine Schwärzungsmarkierung überlappt (sie behalten eine eigene Kopie des Texts). Ein
entferntes Feld hinterlässt nichts von sich in der Datei, und ein berechnetes Feld, das es verwendet hat, wird ohne es neu
berechnet (als leer gezählt), sodass eine Summe keinen geschwärzten Preis verrät; ein geschwärztes
berechnetes Feld wird aus den verbleibenden Feldern nicht neu berechnet;</li>
<li>einen Vektorpfad, der eine Markierung berührt, über den Rahmen hinaus, einschließlich des Teils außerhalb davon;</li>
<li>die Miniaturansicht einer geschwärzten Seite und die private Kopie der Seite, die manche Programme (Illustrator) in der
Datei aufbewahren;</li>
<li>in einem getaggten Bereich (die Wörter noch einmal als ActualText gespeichert, zum Vorlesen und Kopieren), den eine Markierung
auch nur teilweise abdeckt, diese Kopie seiner Wörter.</li>
</ul>
<p>Beim Anwenden werden außerdem Metadaten, Anhänge, verborgener Text, Skripte und die privaten Daten solcher Programme entfernt,
sofern Sie das in der Bestätigung nicht ausschalten (das Kontrollkästchen ist anfangs aktiviert).</p>
<p><b>Suchen und schwärzen</b> markiert den Text auf den Seiten, auch wo eine ausgeblendete Ebene ihn enthält
oder wo die Seite weggeschnitten ist. Es findet ihn auch dort, wo kein Rahmen hingehen kann:</p>
<ul>
<li>Formularfelder (Werte, Listenoptionen, QuickInfos und Namen, auch von Feldern auf keiner Seite);</li>
<li>Links (Web- und E-Mail-Adressen) und Linknotizen;</li>
<li>Notizen von Markierungen (auch ihr formatierter Text);</li>
<li>Lesezeichentitel und Webadressen;</li>
<li>Dokumenteigenschaften (auch die eines Programms selbst);</li>
<li>den Alternativtext getaggter PDFs, Seitenbeschriftungen, Ebenennamen, Zielnamen und den Titel, den ein
Inhaltsverzeichnis speichert.</li>
</ul>
<p>Beim Anwenden werden Felder, Links, Stempel und angehängte Dateien, die ihn enthalten, gelöscht (und ein
XFA-Formular, das ihn enthält: seine normalen Felder bleiben). In Notizen und Kommentaren (sie bleiben), Lesezeichen und
Eigenschaften (und den übrigen Stellen) wird er durch [redacted] ersetzt.</p>
<p>Steht der Text nur an diesen Stellen, sagt Suchen und schwärzen, wo es ihn gefunden hat (die Felder,
Notizen, Links, Lesezeichen und Eigenschaften und an wie vielen anderen Stellen in der Datei, etwa Ebenennamen,
Webadressen, Formulardaten und Alternativtext), und bietet an, ihn sofort zu entfernen.</p>
<p>Eine <b>Legende</b> wird im selben Schritt aus den verbleibenden Markierungen neu gezeichnet: Ihre Zeilen zeigen nicht mehr,
was geschwärzt wurde, und der Text in ihrem Titel wird durch [redacted] ersetzt (ein Rahmen über einer Legende
entfernt sie).</p>
<p class="tip">Prüfen Sie das Ergebnis vor dem Weitergeben; Rückgängig funktioniert, bis Sie die Datei schließen.</p>
<h3 id="sign-8">Dokument bereinigen</h3>
<p class="where">Schützen &gt; Dokument bereinigen...; Registerkarte Schützen &gt; Sicherheit</p>
<p>Entfernt die verborgenen Daten, die Sie wählen:</p>
<ul>
<li>Dokumentinformationen (mit den privaten Daten, die manche Programme wie Illustrator in der
Datei aufbewahren);</li>
<li>Skripte, auch die in anderen Aktionen (Multimedia), javascript:-Links und die Skripte eines
XFA-Formulars (die normalen Formularfelder bleiben);</li>
<li>angehängte Dateien, verborgenen Text, Links und Kommentare;</li>
<li><b>Kommentare und Markierungen außerhalb der Seite</b> (im Arbeitsbereich aufbewahrt: Nur KanzonasPDF
zeigt sie an, daher sind sie zum Entfernen aktiviert);</li>
<li>Formulardaten (bei einem XFA-Formular, das die Daten noch einmal enthält; seine normalen Felder bleiben);</li>
<li>Miniaturansichten.</li>
</ul>
<h3 id="sign-9">Sicherheitseigenschaften (Kennwörter und Berechtigungen)</h3>
<p class="where">Schützen &gt; Sicherheitseigenschaften (Kennwörter und Berechtigungen)...; Registerkarte Schützen
&gt; Sicherheit</p>
<p>Schützt das Dokument mit AES-256-Verschlüsselung. Änderungen werden beim Speichern wirksam. Wenn Sie bei einem geschützten Dokument auf OK klicken,
ohne dass eines der Kontrollkästchen aktiviert ist, werden Sie gefragt, bevor sein Schutz entfernt wird.</p>
<ul>
<li><i>Kennwort zum Öffnen:</i> Ohne dieses Kennwort kann niemand die Datei lesen. Echter Schutz; wenn Sie es vergessen,
kann die Datei nicht wiederhergestellt werden.</li>
<li><i>Berechtigungskennwort:</i> Wählen Sie, was andere tun dürfen (drucken, kopieren, kommentieren, Formulare ausfüllen,
Inhalt ändern, Seiten ändern). Acrobat, PDF-XChange, Bluebeam und diese App beachten es, aber manche
kostenlosen Programme ignorieren es; verlassen Sie sich daher bei Geheimnissen nicht darauf.</li>
<li><i>Ausgefüllte Formulare:</i> Wenn <b>Ausfüllen von Formularfeldern und Unterschreiben</b> nicht erlaubt ist, werden die
Felder des Formulars außerdem sofort schreibgeschützt gemacht (Strg+Z macht es rückgängig), was jeder PDF-Reader
beachtet, auch Webbrowser, sodass die Antworten nicht geändert werden können. Bei einem ausgefüllten Formular oder
wenn Sie ein gerade unterschriebenes Dokument schützen, ist dieses Kontrollkästchen anfangs deaktiviert; aktivieren Sie es, um ein Formular
zum Ausfüllen an andere weiterzugeben. Wenn Sie das Ausfüllen von Formularen wieder erlauben oder Sicherheit entfernen wählen, werden die auf diese Weise gesperrten Felder
freigegeben (Felder, die schon vorher schreibgeschützt waren, bleiben es). KanzonasPDF füllt schreibgeschützte Felder
ebenfalls nicht aus.</li>
<li><i>Richtlinien:</i> Speichern Sie Ihre üblichen Einstellungen als benannte Richtlinie (Kennwörter werden nie gespeichert).</li>
</ul>
<p><b>Schützen &gt; Sicherheit entfernen</b> entfernt den Schutz (Sie benötigen das Berechtigungskennwort).
<b>Schützen &gt; Mit Kennwort entsperren...</b> ermöglicht das Bearbeiten einer eingeschränkten Datei und nimmt auch das
Berechtigungskennwort einer Datei an, die das Bearbeiten bereits erlaubt, damit ihr Schutz geändert werden kann.
Sicherheitseigenschaften und Sicherheit entfernen fragen zuerst nach diesem Kennwort, wenn die Datei eines hat.</p>
<p>Eine gegen Änderungen geschützte Datei wird ohne Meldung geöffnet (der Fenstertitel zeigt [geschützt],
und die Statusleiste nennt den Grund); ein Versuch, sie zu ändern, erklärt dies und verweist auf Mit Kennwort
entsperren.</p>
<p class="tip">Digitale Signaturen und Zeitstempel können einem kennwortgeschützten PDF noch nicht hinzugefügt werden:
Entfernen Sie die Sicherheit, signieren Sie die endgültige Version und fügen Sie danach kein Kennwort hinzu (das würde
die Signatur ungültig machen).</p>
<h3 id="sign-10">Speichern behält den Schutz bei</h3>
<p>Eine kennwortgeschützte Datei bleibt beim Speichern Ihrer Änderungen geschützt, genau wie zuvor: dieselbe
Verschlüsselung, dasselbe Kennwort zum Öffnen, dasselbe Berechtigungskennwort und dieselben Einschränkungen, auch wenn Sie das
Berechtigungskennwort nicht kennen. (Nur im seltenen Fall, dass der Schutz nicht übernommen werden kann,
fragt KanzonasPDF nach den ursprünglichen Kennwörtern.)</p>
<p>Verwenden Sie Sicherheitseigenschaften (neuer Schutz verwendet AES-256) oder Sicherheit entfernen, um den Schutz
absichtlich zu ändern.</p>
<h3 id="sign-11">Speichern behält Signaturen bei</h3>
<p>Eine digital signierte Datei, die Sie nicht geändert haben, wird als exakte Kopie gespeichert (Speichern oder Speichern unter), sodass ihre
Signaturen gültig bleiben. Nur nach „Trotzdem bearbeiten“ wird sie beim Speichern geändert, und dann ist die Signatur nicht
mehr gültig.</p>


<h2 id="audit-fixes">Schutz und sicheres Bearbeiten</h2>
<p class="intro">Wie Schwärzung, Speichern, Drucken und die Berechtigungen eines Dokuments Privates
privat halten.</p>
<h3 id="audit-fixes-redaction">Schwärzung sowie Suchen und schwärzen</h3>
<p class="where">Schützen &gt; Schwärzung; Dokument &gt; Schwärzung</p>
<p>Schwärzungen anwenden entfernt jeden Vektorpfad, der eine Markierung berührt, auch den Teil dieses Pfads außerhalb
des Rahmens. Beim Anwenden werden außerdem Metadaten, Anhänge, verborgener Text und Skripte entfernt, sofern Sie das nicht
ausschalten.</p>
<p>Suchen und schwärzen ersetzt den Text in Notizen und Kommentaren durch [redacted] (sie werden neu
geschrieben, sodass keine Kopie des Texts in ihrem Erscheinungsbild oder ihren privaten Daten bleibt) und entfernt Stempel,
Bilder und angehängte Dateien, die ihn enthalten, vollständig, einschließlich privater Stempeldaten und
Erscheinungsbilder.</p>
<p>Suchen und schwärzen betrachtet nur den Text von Markierungen, den Personen sehen (Kommentare, Stempelbeschriftungen, Namen
und Datumsangaben), nicht ihre Farben oder Formen, sodass das Schwärzen eines Worts wie „fill“ keine
unbeteiligten Markierungen löscht.</p>
<p class="tip">Prüfen Sie das Ergebnis vor dem Weitergeben.</p>
<h3 id="audit-fixes-saving">Geschütztes PDF speichern</h3>
<p>Beim Speichern von Änderungen an einem bereits geschützten PDF bleibt sein eigener Schutz genau wie zuvor erhalten: dasselbe
Kennwort zum Öffnen, dasselbe Berechtigungskennwort und dieselben Berechtigungen, ohne dass ein Kennwort nötig ist. So kann ein Formular, das
mit einem Ihnen unbekannten Berechtigungskennwort gesperrt ist, trotzdem ausgefüllt und gespeichert werden und bleibt gesperrt.
(Nur im seltenen Fall, dass der Schutz nicht übernommen werden kann, fragt KanzonasPDF nach den
ursprünglichen Kennwörtern; eine fehlgeschlagene oder abgebrochene Abfrage lässt die vorhandene Datei unverändert.)</p>
<ul>
<li>Neu geschützte Dokumente sind von automatischen Sicherungen ausgeschlossen, und eine vorhandene Wiederherstellungskopie
wird entfernt, wenn ein Schutz hinzugefügt wird.</li>
<li>Jede Wiederherstellungskopie hat eine eigene, eindeutige Kennung, auch bei Dateien mit demselben Namen.</li>
</ul>
<h3 id="audit-fixes-print">Drucken</h3>
<p class="shortcut">Strg+P</p>
<p class="where">Datei &gt; Drucken...; Registerkarte Drucken; die Symbolleiste (die Symbole links von den Registerkarten des
Menübands)</p>
<p><b>Drucken</b> öffnet das Druckfenster von KanzonasPDF mit einer Vorschau jedes Blatts, wie es gedruckt wird. Verwenden Sie
die Pfeile unter der Vorschau, um jedes Blatt anzusehen. Wählen Sie darin:</p>
<ul>
<li>den Drucker und die Kopien;</li>
<li>welche Seiten: Alle, Aktuelle Seite oder eine Liste wie 1-3, 5;</li>
<li>die Ausrichtung: Automatisch dreht jedes Blatt passend zu seiner Seite;</li>
<li>die Größe: An Papier anpassen, Originalgröße (nur zu große Seiten werden verkleinert) oder
Benutzerdefinierter Maßstab;</li>
<li><b>Benutzerdefinierter Maßstab</b>: Die Seite wird genau mit dem Prozentwert gedruckt, der neben
der Größe steht, etwa 100% (ihre wahre Größe), 99,5% oder 101%, zentriert und nie angepasst, damit
eine Zeichnung oder Vorlage maßstabsgetreu bleibt. Was nicht aufs Papier passt, wird abgeschnitten,
wie die Vorschau zeigt;</li>
<li><b>Papier</b>: die Papierformate des Druckers (ohne Drucker die Büroformate sowie die ANSI- und
Architektur-Zeichnungsformate); <b>Seite einrichten...</b> legt die Ränder fest;</li>
<li>ob Markierungen und Formularfelder gedruckt werden;</li>
<li><b>Dünne Linien dunkel</b> (eingeschaltet, sofern Sie es nicht ausschalten): Jede Linie wird mindestens 0.15 pt breit und
durchgehend gedruckt, sodass die Haarlinien von Zeichnungen nicht blass oder unterbrochen herauskommen; ausgeschaltet werden Linien genau so
dünn gedruckt, wie sie sind;</li>
<li><b>Schnittmarken</b> (siehe <a href="#printprod">Druckproduktion</a>);</li>
<li><b>Markierungen außerhalb der Seiten</b> (nur angeboten, wenn eine Seite Markierungen daneben hat, im grauen Bereich):
<b>Weglassen</b> (nur die Seite wird gedruckt, wie in jedem PDF-Programm), <b>Auf demselben Blatt</b>
(das Blatt umfasst die Seite und was daneben liegt, daher wird die Seite kleiner gedruckt; mit Benutzerdefiniertem Maßstab behält sie ihren Maßstab, und was nicht passt, wird abgeschnitten) oder <b>Auf einem zusätzlichen
Blatt nach der Seite</b> (die Seite wird in ihrer Größe gedruckt, sodass eine Zeichnung maßstabsgetreu bleibt, und das nächste
Blatt zeigt sie blass mit dem, was daneben liegt, an seinem Platz).</li>
</ul>
<p>Jedes Dokument merkt sich, womit es zuletzt gedruckt wurde (Drucker, Papier, Kopien, Seiten und der
Rest), und öffnet das Druckfenster damit.</p>
<p class="tip"><b>Ein Drucker, der etwas zu klein oder zu groß druckt</b>: Drucken Sie ein Lineal oder
eine bekannte Länge mit Benutzerdefiniertem Maßstab 100%, messen Sie nach und gleichen Sie den
Unterschied mit dem Maßstab aus (1% zu kurz: mit 101% drucken).</p>
<p>Seiten werden mit der Auflösung des Druckers bis zu 600 dpi gedruckt, streifenweise gerendert, sodass auch große
Zeichnungen scharf gedruckt werden, ohne viel Speicher zu verwenden. Markierungen und Formularfelder folgen ihrer eigenen Druckeinstellung,
wie in Acrobat: Eines, das nur auf dem Bildschirm erscheinen soll, wird nicht gedruckt, und eines, das gedruckt, aber
nicht auf dem Bildschirm angezeigt werden soll, wird gedruckt.</p>
<p>Während des Druckens zeigt ein kleines Fenster, bei welcher Seite es gerade ist; <b>Abbrechen</b> dort beendet den
Auftrag.</p>
<h3 id="audit-fixes-permissions">Was Berechtigungen erlauben</h3>
<ul>
<li>Kopieren, Extrahieren und Exportieren erfordern die Kopierberechtigung, ebenso Dateien kombinieren und
Seiten aus Datei einfügen für jedes PDF, aus dem sie Seiten übernehmen: Ein PDF, das kein Kopieren erlaubt, wird
abgelehnt, sofern Sie nicht auf Nachfrage sein Berechtigungskennwort (Besitzerkennwort) eingeben.</li>
<li>Drucken erfordert die Druckberechtigung und verwendet höchstens 150 dpi, wenn Drucken in hoher Qualität
untersagt ist.</li>
<li>Das Ausfüllen von Formularen und das Hinzufügen von Markierungen beachten ihre eigenen Berechtigungen: Das Unterschreiben oder Datieren eines Formularfelds
erfordert nur <b>Ausfüllen von Formularfeldern und Unterschreiben</b>, während das Platzieren einer Unterschrift oder des Datums
an einer anderen Stelle der Seite die Seite ändert.</li>
<li>Ein Formular mit nur leeren Unterschriftsfeldern ist nicht signiert und wird daher zum Ausfüllen geöffnet, auch wenn
es geschützt ist.</li>
</ul>
<h3 id="audit-fixes-other">Reduzieren, Excel-Export und OCR</h3>
<ul>
<li>Das Reduzieren ausgewählter Seiten erhält Seitenbeschriftungen, ausgehende Links (und was einen Link mit seiner
Unterstreichung und seinen Wörtern verbindet) und die Kalibrierung von Zeichnungen.</li>
<li>Reduzieren lässt noch nicht angewendete Schwärzungsmarkierungen als Markierungen bestehen.</li>
<li>Der Excel-Export schreibt PDF-Text als wörtlichen Zellentext, auch Text, der mit einem Gleichheitszeichen
beginnt.</li>
<li>OCR deaktiviert die Telemetrie von ONNX Runtime, bevor Erkennungssitzungen erstellt werden.</li>
</ul>


<h2 id="document">Dokumentwerkzeuge</h2>
<p class="intro">Text von Scans erkennen, Kopfzeilen, Wasserzeichen und Hintergründe auf Seiten setzen,
kleinere Kopien oder Archivkopien speichern, Revisionen vergleichen und exportieren.</p>
<h3 id="document-0">Text erkennen (OCR)</h3>
<p class="where">Werkzeuge &gt; Text erkennen (OCR)...; Registerkarte Seiten &gt; Konvertieren</p>
<ol>
<li>Wählen Sie die <b>Seiten</b>: Alle, die aktuelle Seite oder eine Liste wie 1-3, 7.</li>
<li>Wählen Sie, ob <b>Seiten, die bereits Text enthalten, übersprungen</b> werden (standardmäßig
aktiviert, damit Text nicht doppelt vorkommt).</li>
<li>Wählen Sie die <b>Genauigkeit</b> (siehe unten).</li>
</ol>
<p>Macht gescannte Seiten durchsuchbar und markierbar. Jeder erkannte Buchstabe wird in die Seite geschrieben, sodass Suchen ihn findet.</p>
<p>Die Genauigkeitsstufen:</p>
<ul>
<li><b>Schnell</b> (150 dpi): saubere Scans mit Text in normaler Größe.</li>
<li><b>Normal</b> (300 dpi).</li>
<li><b>Hoch</b> (400 dpi, prüft jede Ausrichtung): kleine Schrift, schlechte Scans sowie seitlich
gedrehte oder auf dem Kopf stehende Seiten; die langsamste Stufe.</li>
<li><b>Automatisch</b> (Standard): liest jede Seite schnell und wiederholt sie nur dann mit hoher
Auflösung, wenn der Text klein oder undeutlich erkannt wurde.</li>
</ul>
<p>Höhere Genauigkeit dauert länger, und ein Scan wird nie schärfer gerendert, als er gescannt
wurde (das würde nur Unschärfe hinzufügen); bei einem 200-dpi-Scan lesen Normal und Hoch daher mit
200 dpi. Ihre Auswahl wird gespeichert.</p>
<p><b>Sprachen:</b> Erkannt werden die Sprachen in lateinischer Schrift mit ihren Akzenten (Englisch, Spanisch, Französisch, Deutsch, Italienisch, Portugiesisch, Niederländisch, die nordischen Sprachen, Polnisch, Tschechisch, Ungarisch...), Chinesisch und japanische Kana; Griechisch und Türkisch nur zum Teil, Kyrillisch, Koreanisch und Arabisch nicht.</p>
<p>Eine Seite wird kachelweise gelesen, und jede Kachel wird erst gezeichnet, wenn sie gelesen wird;
so braucht selbst ein Blatt von 42 x 30 Zoll bei Hoch etwa so viel Speicher wie eine Letter-Seite.
Den von der OCR belegten Speicher erhält das System zurück, sobald sie fertig ist, und den der
OCR-Engine selbst (etwa 65 MB) zwei Minuten nach der letzten gelesenen Seite.</p>
<p>Bei jeder Genauigkeit wird eine auf dem Kopf gescannte Seite erkannt und aufgerichtet gelesen,
und Zeilen, die auf dem Kopf oder hochkant auf der Seite stehen, erhalten ihren Text dort, wo ihre
Buchstaben stehen, sodass Suchen sowie Suchen und schwärzen die richtigen Wörter erfassen.</p>
<p>Wörter, die die Engine zusammenzieht (eine Zeile in Großbuchstaben liest sie oft als
GENERALNOTES), erhalten ihre Leerzeichen anhand der Abstände im Scan zurück, sodass Suchen, Kopieren
und der Export nach Word getrennte Wörter sehen. Leerzeichen, die die Engine gelesen hat, bleiben
immer erhalten.</p>
<p class="tip">Text bearbeiten ändert die Wörter des Scans dann in einer passenden Schriftart (siehe
<a href="#edittext">Den eigenen Text des PDFs bearbeiten</a>), und der Export nach Word macht
Absätze und Tabellen daraus (siehe <a href="#document-8">Exportieren</a>).</p>
<h3 id="document-1">Schwärzung</h3>
<p class="shortcut">Umschalt+R</p>
<p class="where">Dokument &gt; Schwärzung; Schützen &gt; Schwärzung</p>
<p>Das Werkzeug Schwärzen (Text oder Bereich markieren) oder Suchen und schwärzen markiert Bereiche;
Schwärzungen anwenden entfernt dauerhaft, was darunter liegt. Ein Vektorpfad, der eine Markierung
berührt, wird auch über den Rahmen hinaus entfernt. Beim Anwenden werden Metadaten, Anlagen,
ausgeblendeter Text und Skripte bereinigt, sofern Sie das nicht ausschalten. Die Einzelheiten
stehen unter <a href="#sign-7">Schwärzung</a>.</p>
<p class="tip">Prüfen Sie das Ergebnis, bevor Sie die Datei weitergeben.</p>
<h3 id="document-2">Kopf- und Fußzeile, Seitenzahlen, Bates</h3>
<p class="where">Dokument &gt; Kopf- und Fußzeile, Seitenzahlen, Bates...; Dokument &gt;
Wasserzeichen...; Registerkarte Seiten &gt; Dokument (Wasserzeichen unter dem Pfeil von Kopf-/Fußzeile)</p>
<p>Eine Kopfzeile, Fußzeile oder ein <b>Wasserzeichen</b> kann in jeder Sprache sein: Arabisch,
Persisch oder Hebräisch (von rechts nach links geschrieben, Buchstaben verbunden), Chinesisch,
Griechisch, Russisch... Die Schriftarten werden in das PDF eingebettet, und der Text lässt sich so
kopieren und durchsuchen, wie er eingegeben wurde.</p>
<p>Ebenso die Namen und Notizen, die Dokumente vergleichen auf seine Seiten und seine
Zusammenfassung schreibt.</p>
<h3 id="document-compress">Komprimieren (kleinere Kopie speichern)</h3>
<p class="where">Dokument &gt; Komprimieren (kleinere Kopie speichern)...; Registerkarte Seiten &gt; Dokument</p>
<p><b>Komprimieren (kleinere Kopie speichern)</b> fragt nach der Bildqualität:</p>
<ul>
<li><b>Gleiche Qualität (Bilder nicht verkleinert)</b> lässt die Pixel jedes Bilds unverändert.</li>
<li>Die anderen drei (150, 100 und 72 dpi) verringern schärfere Bilder auf diese
Auflösung.</li>
</ul>
<p>Jede Auswahl beschneidet ein Bild auf den sichtbaren Teil: Ein nur teilweise angezeigtes Bild
(ein in einen Rahmen eingefügtes gescanntes Blatt, wie es bei Aufnahmen vorkommen konnte, die
frühere Versionen von KanzonasPDF eingefügt haben) behält nur die Pixel im Rahmen, exakt kopiert;
so wird die Kopie kleiner und schneller gezeichnet. Ein Bild, das auch von einer Markierung oder
einem Muster verwendet wird, bleibt vollständig.</p>
<p>Die kleinere Kopie behält den Kennwortschutz des Dokuments (Kennwort zum Öffnen,
Berechtigungen) oder den in Sicherheitseigenschaften festgelegten, noch nicht gespeicherten
Schutz.</p>
<p>Am Ende zeigt die Meldung die Größen vorher und nachher sowie, wofür die Bytes der Kopie
verwendet werden: Bilder (die größten, mit ihrer Größe in Pixeln und ihrer Auflösung), Schriftarten,
Seitenzeichnung und Text, Anlagen und alles Übrige, und fragt, ob die kleinere Kopie jetzt geöffnet
werden soll.</p>
<h3 id="document-flatten">Reduzieren</h3>
<p class="where">Dokument &gt; Reduzieren...; Werkzeuge &gt; Reduzieren...; Registerkarte Seiten &gt; Konvertieren</p>
<p><b>Reduzieren</b> macht Markierungen, Formularfelder oder beides zum festen Bestandteil der
Seite. Sie sehen gleich aus, aber kein PDF-Programm erkennt sie mehr als Markierungen oder
Felder.</p>
<ul>
<li><b>Markierungen und Formularfelder</b>: alle Kommentare und Markierungen und alles, was im
Formular eingegeben, angekreuzt oder ausgewählt wurde.</li>
<li><b>Nur Formularfelder (Markierungen bleiben Markierungen)</b>: Die Antworten im Formular werden
Teil der Seite, Kommentare und Markierungen bleiben bearbeitbar. Damit verschicken Sie ein
ausgefülltes Formular, dessen Antworten sich im Formular nicht mehr ändern lassen.</li>
<li><b>Seiten</b>: alle Seiten oder nur die aktuelle Seite. Mit nur der aktuellen Seite bleiben die
Felder der anderen Seiten ausfüllbar.</li>
</ul>
<p><b>Schwärzungsmarkierungen</b>, die noch nicht angewendet sind, werden nie reduziert: Es fragt,
ob sie zuerst angewendet oder als Markierungen behalten werden sollen.</p>
<p><b>Rückgängig</b> funktioniert, bis Sie die Datei schließen. Wenn Sie das Formular vielleicht
noch einmal ausfüllen, speichern Sie zuerst eine Kopie (Datei &gt; Speichern unter...).</p>
<p><b>Nur Kommentare und Markierungen</b>, mit weiter ausfüllbarem Formular:
<a href="#review-10">Kommentare reduzieren</a>. Dort steht auch, warum Reduzieren keine Sperre
ist.</p>
<p><b>Viele Dateien</b>: Werkzeuge &gt; Stapelverarbeitung..., Schritt Formularfelder reduzieren
(siehe <a href="#batch-1">Schritte</a>).</p>
<h3 id="document-3">Als PDF/A speichern</h3>
<p class="where">Datei &gt; Als PDF/A speichern...</p>
<p>Speichert eine Archivkopie nach PDF/A-2b (ISO 19005-2, Stufe B), dem Standard, der ein Dokument
über Jahrzehnte lesbar und unverändert im Aussehen hält und den Gerichte, Behörden und Archive
häufig verlangen. In der Kopie:</p>
<ul>
<li>ist jede Schriftart eingebettet (eine nicht eingebettete Standardschrift wie Helvetica, Times,
Courier, Symbol und ZapfDingbats oder Arial, Times New Roman und Courier New, die mit ihnen
angezeigt werden, wird aus KanzonasPDFs eigenen Kopien eingebettet, genau den Schriftarten, mit
denen es sie anzeigt, sodass der Text genauso aussieht und dieselben Maße hat wie vorher);</li>
<li>sind Farben durch ein Farbprofil definiert (ein sRGB-Ausgabe-Intent und ein CMYK-Profil für
CMYK-Farben);</li>
<li>geben die Metadaten an, dass es sich um PDF/A handelt, mit gleichem Titel, Autor, Thema und
gleichen Stichwörtern in den Dokumenteigenschaften und den XMP-Metadaten;</li>
<li>gibt es kein JavaScript und keine Aktion, die ein Programm startet, Medien abspielt oder von
selbst ausgeführt wird (Links zu Seiten und Webadressen bleiben);</li>
<li>hat jeder Kommentar und jede Markierung ein eigenes Erscheinungsbild und ist zum Drucken
eingestellt, und ausgeblendete werden entfernt (PDF/A zeigt jede Anmerkung an, eine ausgeblendete
würde also erscheinen);</li>
<li>werden Formularfelder gezeichnet (statt dem Anzeigeprogramm überlassen) und verlieren ihre
Aktionen;</li>
<li>erhalten Ebeneneinstellungen einen Namen;</li>
<li>werden Transferfunktionen, unbekannte Füllmethoden, das Glätten vergrößerter Bilder,
LZW-Komprimierung (auch von Bildern, die in den Inhalt einer Seite geschrieben sind) und
PDF-Versionen über 1.7 durch das ersetzt, was PDF/A zulässt, ohne das Aussehen der Seiten zu
ändern.</li>
</ul>
<p><b>Angehängte Dateien</b> bleiben: Sind sie alle selbst PDF/A-Dateien, ist die Kopie PDF/A-2b;
sonst ist sie PDF/A-3b, der Teil des Standards, der beliebige angehängte Dateien zulässt (jede wird
dann als mit dem Dokument verknüpfte Datei aufgeführt, mit ihrer Art).</p>
<p><b>Digitale Signaturen</b> werden entfernt (die Felder bleiben, leer): Die Kopie ist eine neue
Datei, in der sie nicht gültig sein könnten; signieren Sie die Kopie, wenn sie eine Signatur
braucht.</p>
<p>Ein <b>kennwortgeschütztes</b> Dokument kann nicht als PDF/A gespeichert werden (ein Archiv muss
sich ohne Kennwort öffnen lassen): Entfernen Sie zuerst seinen Schutz (Schützen &gt; Sicherheit entfernen).</p>
<p>Als Name wird der des Dokuments mit angehängtem _PDFA vorgeschlagen. Wie nach Speichern unter
zeigt die Registerkarte dann die Kopie (nicht gespeicherte Änderungen sind darin enthalten; die
Originaldatei bleibt unverändert), und ein Fenster nennt, was geändert wurde, und listet auf, was
nicht behoben werden konnte, jeweils mit der Seite.</p>
<h3 id="document-4">PDF/A prüfen</h3>
<p class="where">Datei &gt; PDF/A prüfen...</p>
<p>Listet nach Art auf, was das Dokument in seinem aktuellen Zustand daran hindert, PDF/A zu sein,
jeweils mit der Seite (doppelklicken Sie auf eine Zeile, um dorthin zu gelangen) und mit der Angabe,
ob Als PDF/A speichern es behebt; eine Schaltfläche dort speichert es als PDF/A. Was sich nicht
beheben lässt:</p>
<ul>
<li>eine Schriftart, die nicht eingebettet und keine der Standardschriften ist (erstellen Sie das
PDF neu, mit eingebetteten Schriftarten);</li>
<li>eine Standardschrift, deren Zeichenbreiten in der Datei von denen der Standardschrift
abweichen;</li>
<li>eine Seite, die größer als 200 Zoll oder kleiner als 3 Punkt ist;</li>
<li>PostScript, in anderen Dateien abgelegte Teile oder eine ungewöhnliche Komprimierung;</li>
<li>ein Text, der länger als 32.767 Bytes ist (ein sehr langer Kommentar);</li>
<li>Zeichenanweisungen, die mehr als 28 Ebenen tief verschachtelt sind.</li>
</ul>
<p class="tip">Geprüft werden die üblichen Anforderungen von PDF/A-2b (und von PDF/A-3b bei einer
Datei, die angibt, eine solche zu sein), nicht alle: Verwenden Sie für eine formale Validierung
<b>veraPDF</b>, kostenlos, von der PDF Association (verapdf.org).</p>
<h3 id="document-props">Dokumenteigenschaften...</h3>
<p class="where">Datei &gt; Dokumenteigenschaften...</p>
<p>Zeigt Titel, Autor, Thema und Stichwörter des Dokuments, die Sie ändern können, sowie Angaben
zur Datei.</p>
<p><b>Titel</b>, <b>Autor</b>, <b>Thema</b> und <b>Stichwörter</b> zeigen Dokumentbibliotheken,
Dateimanager und Suchmaschinen für die Datei an und durchsuchen sie. Trennen Sie Stichwörter durch
Kommas.</p>
<p><b>OK</b> ändert sie in einem Schritt, den Rückgängig zurücknimmt. Speichern schreibt sie mit
dem Änderungsdatum in die Datei.</p>
<p><b>Ausfüllen</b> schlägt einen Titel aus der Überschrift der ersten Seite (oder dem
Dateinamen) vor, Ihren Namen als Autor (den unter Bearbeiten &gt; Autorname für Markierungen) und
die Art des Dokuments als Stichwort. Gespeichert wird erst, wenn Sie auf OK klicken.</p>
<p><b>Was es ändert</b>:</p>
<ul>
<li><b>Ein leeres Feld</b> oder eines mit einem nichtssagenden Wert, den ein Programm eingetragen
hat (Untitled, "Microsoft Word - Document1.docx", Administrator), erhält den Vorschlag, als
Vorgeschlagen markiert.</li>
<li><b>Ein Feld mit einem eigenen Wert</b> behält ihn, mit dem Vorschlag darunter: Klicken Sie
darauf, um ihn zu übernehmen.</li>
<li><b>Stichwörter</b>: Die Art des Dokuments wird zu den vorhandenen Stichwörtern
hinzugefügt.</li>
</ul>
<p><b>Arten von Dokumenten</b>: Rechnung, Quittung, Bestellung, Angebot, Kontoauszug, Vertrag,
Brief, Visitenkarte, Zeichnung und Formular, erkannt an den Wörtern der ersten Seiten und an der
Seitengröße (eine Visitenkarte an ihrer Größe, ein Kassenbon an seiner schmalen Seite, eine
Zeichnung an ihrem großen Blatt). Ist es nicht eindeutig, wird keine vorgeschlagen. Ein Scan
braucht zuerst seinen Text (Werkzeuge &gt; Text erkennen (OCR)...).</p>
<p>Eine Datei kann ihre Eigenschaften zweimal enthalten: in ihren Dokumentinformationen und in
ihren XMP-Metadaten (eine PDF/A-Datei muss das). Beide werden geändert, sodass sie immer
übereinstimmen.</p>
<p>Darunter: Name, Ordner und Größe der Datei, ihre Seiten und die Größe der ersten Seite, ihre
PDF-Version, das Programm, mit dem sie erstellt wurde (<b>Anwendung</b>), und das, das das PDF
geschrieben hat (<b>PDF-Produzent</b>), wann sie erstellt und zuletzt geändert wurde, ihr Schutz,
ob sie angibt, PDF/A zu sein, und ob sie für Bildschirmleseprogramme getaggt ist.</p>
<p>Um sie in vielen Dateien auf einmal zu ändern, verwenden Sie den Schritt Dokumenteigenschaften
festlegen der <a href="#batch-properties">Stapelverarbeitung</a>.</p>
<p class="tip">Ein gegen Änderungen geschütztes PDF zeigt seine Eigenschaften an, kann sie aber
nicht ändern.</p>
<h3 id="document-5">Dokumente vergleichen...</h3>
<p class="where">Datei &gt; Dokumente vergleichen...; Dokument &gt; Dokumente vergleichen...; Registerkarte Seiten
&gt; Dokument</p>
<ol>
<li>Wählen Sie die frühere Revision (ist sie kennwortgeschützt, fragt KanzonasPDF nach dem
Kennwort).</li>
<li>Wählen Sie die Vergleichsart. Die passende ist bereits ausgewählt (Text, wenn beide Dokumente
auf den meisten Seiten eine Textebene haben); beide können gewählt werden.</li>
</ol>
<p><b>Text, Wort für Wort</b> eignet sich für alles mit fließendem Text (Briefe, Spezifikationen,
Genehmigungen, Berichte): Die Wörter beider Dokumente werden in Lesereihenfolge verglichen, sodass
Text, der nur eine Zeile oder Seite nach unten gerutscht ist, nicht als Änderung gilt.</p>
<ul>
<li>Das Ergebnis ist eine Kopie dieses Dokuments, in der hinzugefügte Wörter blau hervorgehoben
sind, eine rote Markierung dort steht, wo Wörter des früheren entfernt wurden (der Kommentar der
Markierung nennt die Wörter), und ein Rahmen jedes Bild umgibt, das hinzugefügt, entfernt oder in
der Größe geändert wurde.</li>
<li>Jede Änderung ist eine Markierung, deren Kommentar sagt, was sich geändert hat („Vorher: July 13  |  Jetzt: draft“),
aufgeführt in der Markierungsliste.</li>
<li>Eine Zusammenfassungsseite am Ende listet alle auf; eine Änderung, die sich auf jeder Seite
wiederholt (eine Kopfzeile), einmal mit ihren Seiten.</li>
<li>Ein verschobener Absatz gilt an der einen Stelle als entfernt und an der anderen als
hinzugefügt.</li>
<li>Eine gescannte Seite ohne Textebene wird nur als Bild verglichen (führen Sie zuerst für beide
Dokumente OCR aus, um ihre Wörter zu vergleichen).</li>
</ul>
<p><b>Zeichnungen, übereinandergelegt</b> eignet sich für Pläne und Blätter: Ein neues Dokument
legt die beiden auf jeder Seite übereinander: Rot = nur im früheren, Blau = nur in diesem, Grau =
unverändert; jeder geänderte Bereich ist mit einer Wolke umrandet und in der Markierungsliste
aufgeführt.</p>
<ul>
<li>Wurde die Zeichnung zwischen den Revisionen auf dem Blatt verschoben (etwa mit einem anderen
Rand neu geplottet), werden die Seiten zuerst ausgerichtet, sodass nur echte Änderungen erscheinen;
oben auf der Seite steht, wie weit sie verschoben wurde.</li>
<li>Eine auf einem anderen Papierformat geplottete Revision (ein 24x36-Blatt und sein 11x17-Druck)
wird zuerst auf die Größe der früheren skaliert, mit etwas Toleranz für die dickeren Linien eines
verkleinerten Drucks, und oben auf der Seite steht das.</li>
</ul>
<p class="tip">Zwei Drucke derselben Zeichnung sollten dann keine Änderungen zeigen; hat ein
Ergebnis überall Änderungen, sind die beiden Dateien nicht dieselbe Zeichnung im selben Maßstab.</p>
<h3 id="document-6">Wasserzeichen entfernen...</h3>
<p class="where">Dokument &gt; Wasserzeichen entfernen...</p>
<p>Entfernt Wasserzeichen von der aktuellen Seite, allen Seiten oder Seiten wie 1-3, 7. Strg+Z macht
es rückgängig. Es findet:</p>
<ul>
<li>mit Dokument &gt; Wasserzeichen hinzugefügte Wasserzeichen;</li>
<li>solche von Anwendungen, die sie als Wasserzeichen kennzeichnen (Adobe Acrobat, PDF-XChange und
andere);</li>
<li>Wasserzeichen-Anmerkungen.</li>
</ul>
<p class="tip">Ein „Wasserzeichen“, das nur gewöhnlicher Text oder ein Bild in der Seite ist, lässt
sich vom Rest der Seite nicht unterscheiden; entfernen Sie es mit Inhalt löschen oder Objekte
bearbeiten.</p>
<h3 id="document-7">Hintergrund...</h3>
<p class="where">Dokument &gt; Hintergrund...; Registerkarte Seiten &gt; Dokument, unter dem Pfeil von
Kopf-/Fußzeile</p>
<p>Legt eines der folgenden hinter alles auf der Seite, mit der gewählten Deckkraft:</p>
<ul>
<li>eine <b>Volltonfarbe</b>;</li>
<li>einen <b>Farbverlauf</b>: zwei Farben, von oben nach unten, von unten nach oben, von links nach
rechts oder diagonal;</li>
<li>ein <b>Bild</b>: Einpassen, Füllen, Auf Seite strecken oder In Originalgröße zentrieren.</li>
</ul>
<p>Wenden Sie ihn auf die aktuelle Seite, alle Seiten oder Seiten wie 1-3, 7 an. Er wird in der
Datei gespeichert, sodass alle ihn sehen, und er wird nicht als Text erfasst. Ein Hintergrund, der
einer Seite hinzugefügt wird, die schon einen hat, ersetzt diesen.</p>
<p><b>Dokument &gt; Hintergrund entfernen...</b> entfernt ihn von der aktuellen Seite, allen Seiten
oder den angegebenen Seiten; Strg+Z macht beides rückgängig.</p>
<p class="tip">Ein Hintergrund kann durch eine gescannte Seite nicht durchscheinen, weil der Scan
ein Bild ist, das die ganze Seite bedeckt; verwenden Sie dafür ein Wasserzeichen.</p>
<h3 id="document-8">Exportieren</h3>
<p class="where">Datei &gt; Exportieren nach</p>
<ul>
<li>Microsoft Word (.docx), Microsoft Excel (.xlsx), Microsoft PowerPoint (.pptx);</li>
<li>AutoCAD-Zeichnung (.dxf);</li>
<li>Bilder (PNG), Bilder (JPEG);</li>
<li>Nur-Text (.txt).</li>
</ul>
<p>Word macht Absätze, Tabellen und Bilder aus der Seite, zum Bearbeiten in Word. Eine mit Seiten
drehen gedrehte Seite wird so ausgegeben, wie sie angezeigt wird.</p>
<p><b>Zeichnungen</b> auf einer Seite (ein Bauteil, ein Schaltplan, ein Logo) werden als Bilder
übernommen, mit ihren Beschriftungen darauf.</p>
<p><b>Zeichen</b> aus einer Symbolschrift (eine eingekreiste Zahl, ein Wingdings-Symbol) werden als
kleine Bilder übernommen, da Word sie in einer anderen Schriftart, als Buchstaben oder Kästchen,
anzeigen würde.</p>
<p><b>Tabellen mit schattierten Zeilen</b> (jede zweite Zeile grau, keine Linien) werden zu
Word-Tabellen mit ausgerichteten Spalten.</p>
<p><b>Gescannte Seiten</b> brauchen zuerst eine Texterkennung (Werkzeuge &gt; Text erkennen (OCR)...
oder die OCR Ihres Scanners). Dann:</p>
<ul>
<li>wird jede Zeile als Text geschrieben, in der Schriftart, Größe und Farbe, die dem Scan
angepasst sind; fette und kursive Wörter bleiben Wort für Wort fett und kursiv, und eine
unterstrichene Überschrift bleibt unterstrichen;</li>
<li>werden die Linien einer Tabelle oder eines Formulars zu einer Word-Tabelle;</li>
<li>werden die Schreiblinien eines Formulars (neben einer Beschriftung oder darüber wie bei einer
Unterschrift) an ihrer Stelle zu Unterstrichen (______) und seine Kontrollkästchen zu
Kästchenzeichen (&#9744;, &#9746; wenn angekreuzt), sodass Sie das Formular in Word ausfüllen
können;</li>
<li>wird alles andere Gedruckte (ein Logo, eine Unterschrift, ein Stempel) als Bild
übernommen.</li>
</ul>
<p>Prüfen Sie den Text anhand des Scans: Die Erkennung kann Buchstaben falsch lesen. Eine gescannte
Seite ohne erkannten Text wird als ein einziges Bild übernommen. Die Meldung nach dem Export listet
die gescannten Seiten jeder Art auf.</p>
<p>PowerPoint macht eine Folie pro Seite:</p>
<ul>
<li>den Text der Seite in bearbeitbaren Textfeldern (eines pro Zeile), in seiner Schriftart,
Größe und Farbe, dort, wo er auf der Seite steht;</li>
<li>über einem Bild vom Rest der Seite: ihren Zeichnungen, Bildern und Markierungen, die sich nicht
als PowerPoint-Formen bearbeiten lassen;</li>
<li>den Text der Seite noch einmal in den Notizen der Folie.</li>
</ul>
<p>Text, der nicht waagerecht ist (gedreht oder an einer Zeichnung entlang geschrieben), bleibt im
Bild. Gescannte Seiten mit erkanntem Text werden wie für Word gelesen, sodass ihr Text ebenfalls
als Text ausgegeben wird. Eine Schriftart, die auf dem Computer fehlt, zeigt PowerPoint in einer
ähnlichen an.</p>
<p>Bilder erstellt ein Bild pro Seite, benannt nach dem gewählten Namen plus der Seitenzahl
(plan_p1.png, plan_p2.png...); gibt es eines davon schon, werden Sie einmal gefragt, bevor sie
ersetzt werden.</p>


<h2 id="accessibility">Barrierefreiheit</h2>
<p class="intro">Blinde und sehbehinderte Menschen lesen PDFs mit Bildschirmleseprogrammen, die
den <b>Tags</b> des Dokuments folgen: seiner Struktur (Überschriften, Absätze, Listen, Tabellen,
Abbildungen), der Reihenfolge, in der sie gelesen werden, und den Beschreibungen der Bilder.</p>
<p>Gesetze verlangen zunehmend barrierefreie PDFs (in den USA ADA Title II für Bundesstaaten und
Kommunen sowie Section 508 für Bundesbehörden; in der EU der European Accessibility Act); die
Standards, auf die sie verweisen, sind WCAG 2.1 und, für PDF, <b>PDF/UA</b> (ISO 14289-1).</p>
<p>Die Befehle befinden sich unter <b>Dokument &gt; Barrierefreiheit</b>; Barrierefreiheit prüfen,
Automatisch Tags hinzufügen und Alternativtext gibt es auch auf der Registerkarte Seiten, unter dem
Pfeil der Gruppe Dokument, und die Befehlspalette (Strg+Umschalt+P) findet alle diese Befehle nach
Namen. Jede Änderung ist ein Schritt, den Strg+Z rückgängig macht, und die Seiten sehen genauso aus
wie vorher.</p>
<h3 id="accessibility-0">Barrierefreiheit prüfen...</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Barrierefreiheit prüfen...; Registerkarte Seiten &gt; Dokument,
unter dem Pfeil der Gruppe</p>
<ol>
<li>Wählen Sie eine Zeile in der Liste aus, und klicken Sie auf <b>Korrigieren...</b>.</li>
<li>Die Prüfung läuft erneut.</li>
</ol>
<p>Listet nach Art auf, was das Dokument in seinem aktuellen Zustand daran hindert, barrierefrei zu
sein (das Dokument, Seiteninhalt und Tags, Überschriften, Listen, Tabellen und Abbildungen, Links
und Kommentare, Formularfelder, Schriftarten), jeweils mit der Seite (doppelklicken Sie auf eine
Zeile, um dorthin zu gelangen), der verletzten Regel (der Klausel von PDF/UA und der
Fehlerbedingung des <b>Matterhorn Protocol</b>, der Checkliste der PDF Association zu PDF/UA) und
der Korrektur hier, die sie behebt.</p>
<p>Geprüft wird, was ein Programm prüfen kann:</p>
<ul>
<li>getaggt, wobei jeder Inhalt getaggt oder als Artefakt (Dekoration) gekennzeichnet ist;</li>
<li>Titel und Sprache;</li>
<li>Abbildungen und Formeln mit Alternativtext;</li>
<li>Tabellen mit Kopfzellen, die angeben, wofür sie Kopf sind;</li>
<li>Überschriften, die bei H1 beginnen und keine Ebene überspringen;</li>
<li>Listen und Tabellen, die so aufgebaut sind, wie PDF es vorschreibt;</li>
<li>getaggte und beschriebene Links, Formularfelder und Kommentare;</li>
<li>Tab-Reihenfolge;</li>
<li>eingebettete Schriftarten und Text, der sich als Buchstaben lesen lässt (Unicode);</li>
<li>Sicherheitseinstellungen, die Bildschirmleseprogrammen das Lesen erlauben;</li>
<li>Lesezeichen in Dokumenten mit mehr als 20 Seiten (die zugehörige Korrektur, <b>Lesezeichen
erstellen</b>, erstellt sie in einem getaggten Dokument aus den Überschriften der Tags, sonst aus
dem Aussehen der Überschriften, über dieselbe Vorschau wie Dokument &gt; Lesezeichen-Werkzeuge).</li>
</ul>
<p>Die letzte Gruppe listet auf, was nur ein Mensch beurteilen kann: ob die Lesereihenfolge
sinnvoll ist, der Alternativtext sagt, was jedes Bild zeigt, die Farben genug Kontrast haben (WCAG
verlangt 4.5:1, 3:1 für großen Text), Kopf- und Fußzeilen Artefakte sind und erkannter Text
korrekt ist.</p>
<p class="tip">Verwenden Sie für eine formale Validierung <b>PAC 2024</b> (kostenlos, für Windows,
pac.pdf-accessibility.org) oder das PDF/UA-Profil von <b>veraPDF</b> (verapdf.org).</p>
<h3 id="accessibility-1">Automatisch Tags hinzufügen...</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Automatisch Tags hinzufügen...; Registerkarte Seiten &gt; Dokument, unter dem
Pfeil der Gruppe</p>
<p>Gibt einem nicht getaggten Dokument seine Tags, gebildet aus dem, was die Seiten zeichnen:</p>
<ul>
<li><b>Überschriften</b> (größere oder fette kurze Zeilen; ihre Ebenen nach Größe über das ganze
Dokument eingestuft, beginnend bei H1 und ohne eine zu überspringen);</li>
<li><b>Absätze</b>;</li>
<li><b>Listen</b> (Zeilen, die mit einem Aufzählungszeichen oder einer Nummer wie 1., a) oder (iv)
beginnen: das Aufzählungszeichen oder die Nummer als Bezeichnung des Eintrags);</li>
<li><b>Tabellen</b>, die mit Linien um jede Zelle gezeichnet sind (ihre erste Zeile als
Spaltenköpfe, wenn sie sich abhebt: fett, größer oder Wörter über Zahlen);</li>
<li><b>Abbildungen</b> (Bilder; ein Scan mit darübergelegtem erkanntem Text ist Dekoration, sein
Text wird gelesen);</li>
<li><b>Links</b> (mit den Wörtern, die sie abdecken), <b>Formularfelder</b> und
<b>Kommentare</b>;</li>
<li><b>Artefakte</b>, die Bildschirmleseprogramme überspringen: <b>Kopfzeilen, Fußzeilen und
Seitenzahlen</b> (dieselben Wörter oben oder unten auf vielen Seiten) sowie gezeichnete Linien,
Kästen und andere Zeichnungen.</li>
</ul>
<p>Die <b>Lesereihenfolge</b> verläuft von oben nach unten, wobei Spalten nacheinander von links
nach rechts gelesen werden. Es fragt nach Titel und Sprache des Dokuments (beide zusammen
festgelegt).</p>
<p>Es eignet sich für einfache Layouts und geht vorsichtig vor: Was es nicht sicher erkennt, wird
als Absatz getaggt. Es erkennt keine verschachtelten Listen (sie werden als eine gelesen), keine
Tabellen ohne Linien oder mit verbundenen Zellen (als Absätze gelesen), keine Beschriftungen,
Fußnoten, Formeln oder mit Linien gezeichneten Diagramme (Artefakte: Beschreiben Sie sie im Text
oder im Alternativtext einer Abbildung).</p>
<ul>
<li>Ein bereits getaggtes Dokument bleibt unverändert.</li>
<li>Eine Seite, deren Zeichen sich nicht ihren Zeichenanweisungen zuordnen lassen (eine
ungewöhnliche Schriftart), wird als ein Absatz getaggt, und das Fenster am Ende weist darauf
hin.</li>
<li>Eine Seite, die bereits markierten Inhalt hat (ein Programm hat sie getaggt, und ihre Tags
wurden seitdem entfernt, wie es manche Werkzeuge tun), wird anhand dieser Markierung getaggt: Jedes
markierte Stück wird ein Element des Typs, den seine Markierung nennt (ein Absatz, wenn das kein
Standardtyp ist), der Rest wie jeder Inhalt, der einer getaggten Seite hinzugefügt wird; das
Fenster nennt die Seiten.</li>
</ul>
<p class="tip">Beschreiben Sie anschließend die Abbildungen (Alternativtext), und führen Sie Barrierefreiheit prüfen aus.</p>
<h3 id="accessibility-2">Alternativtext...</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Alternativtext...; Registerkarte Seiten &gt; Dokument, unter dem
Pfeil der Gruppe</p>
<p>Listet die Abbildungen des Dokuments auf, jede mit ihrem Bild: Geben Sie eine Beschreibung ein
(was es zeigt oder wozu es dient, in ein oder zwei Sätzen), oder aktivieren Sie <b>Dekorativ</b>
für ein Bild, das nur schmückt: Es wird zu einem Artefakt und verlässt die Tags.</p>
<p>Einem Dokument ohne Tags wird zuerst Automatisch Tags hinzufügen angeboten (die Beschreibungen
werden in den Tags gespeichert).</p>
<h3 id="accessibility-3">Lesereihenfolge...</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Lesereihenfolge...</p>
<ol>
<li>Ziehen Sie ein Tag in der Liste (oder verwenden Sie Nach oben und Nach unten), um die
Reihenfolge zu ändern.</li>
<li>Klicken Sie auf OK.</li>
</ol>
<p>Zeigt die Tags der aktuellen Seite, nummeriert in der Reihenfolge, in der
Bildschirmleseprogramme sie lesen, jedes als Rahmen über einem Bild der Seite. Tags in
verschiedenen Abschnitten des Dokuments bleiben in ihren Abschnitten.</p>
<h3 id="accessibility-4">Titel und Sprache...</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Titel und Sprache...</p>
<p>Der Titel, den Bildschirmleseprogramme ansagen, wird in die Dokumenteigenschaften und die
XMP-Metadaten geschrieben und in der Titelleiste des Fensters statt des Dateinamens angezeigt.</p>
<p>Die Sprache des Dokuments (English (United States), Español (España)... oder ein beliebiges
eingegebenes Sprachtag) bestimmt Stimme und Aussprache. Vorgeschlagen wird die Sprache von
KanzonasPDF selbst.</p>
<h3 id="accessibility-5">QuickInfos für Formularfelder...</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; QuickInfos für Formularfelder...</p>
<p>Der Name, den Bildschirmleseprogramme für jedes Feld sagen, vorgeschlagen aus den Wörtern direkt
links davon oder darüber (sonst sein lesbar gemachter Feldname): Prüfen und korrigieren Sie sie in
der Liste, dann OK.</p>
<h3 id="accessibility-6">Linkbeschreibungen...</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Linkbeschreibungen...</p>
<p>Was Bildschirmleseprogramme für jeden Link sagen, vorgeschlagen aus den Wörtern, die er abdeckt,
sonst seine Webadresse oder die Seite, zu der er führt.</p>
<h3 id="accessibility-7">Tab-Reihenfolge folgt den Tags</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Tab-Reihenfolge folgt den Tags</p>
<p>Auf jeder Seite durchläuft Tab Links und Felder in der Reihenfolge der Tags.</p>
<h3 id="accessibility-8">Als dekorativ markieren</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Als dekorativ markieren</p>
<p>Die mit Objekte bearbeiten ausgewählten Bilder und Formen werden zu Artefakten (ein Bild, das
allein als Abbildung getaggt ist, verlässt die Tags). Ein zusammen mit Text getaggtes Bild lässt
sich hier nicht davon trennen.</p>
<h3 id="accessibility-9">Schriften einbetten</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Schriften einbetten</p>
<p>Bettet die nicht eingebetteten Standardschriften (Helvetica, Times, Courier, Symbol,
ZapfDingbats sowie Arial, Times New Roman und Courier New, die mit ihnen angezeigt werden) aus
KanzonasPDFs eigenen Kopien ein, wie Als PDF/A speichern, sodass der Text gleich aussieht und
dieselben Maße hat.</p>
<p class="tip">Andere Schriftarten lassen sich nachträglich nicht einbetten: Erstellen Sie das PDF
neu, mit eingebetteten Schriftarten.</p>
<h3 id="accessibility-10">Als PDF/UA kennzeichnen...</h3>
<p class="where">Dokument &gt; Barrierefreiheit &gt; Als PDF/UA kennzeichnen...</p>
<p>Gibt in den XMP-Metadaten der Datei an, dass sie PDF/UA-1 erfüllt; tun Sie das, sobald
Barrierefreiheit prüfen nichts mehr findet (sonst erscheint eine Warnung).</p>
<h3 id="accessibility-editing">Ein getaggtes Dokument bearbeiten</h3>
<p>Jede Bearbeitung hält die Tags mit den Seiten in Einklang, im selben Strg+Z-Schritt:</p>
<ul>
<li>mit Text bearbeiten hinzugefügter, eingefügter oder umgeschriebener Text wird getaggt (als
Absatz, in der Lesereihenfolge dort, wo die Seite ihn zeigt; eine umgeschriebene Überschrift, ein
Listeneintrag oder eine Tabellenzelle bleibt, was sie war);</li>
<li>ein mit Objekte bearbeiten oder im CAD-Modus verschobenes Bild, auch auf eine andere Seite,
behält seine Abbildung und seinen Alternativtext, und ein eingefügtes Bild ist eine neue Abbildung
(Barrierefreiheit prüfen fragt nach seiner Beschreibung);</li>
<li>hinzugefügte Linien und Formen sind Artefakte;</li>
<li>hinzugefügte Markierungen, Links und Felder werden getaggt (das Popup einer Notiz zusammen mit
der Notiz, beschrieben durch deren Text, wie es die PDF/UA-Prüfung von veraPDF verlangt) und
verlassen beim Löschen die Tags;</li>
<li>duplizierte, eingefügte, ersetzte (Seiten ersetzen: die neue Zeichnung wird neu getaggt) oder
gelöschte Seiten nehmen ihre Tags mit;</li>
<li>Kopf- und Fußzeile sowie Bates-Nummern sind Paginierungsartefakte.</li>
</ul>
<p>Schwärzungen anwenden (und der ausgeblendete Text von Dokument bereinigen) entfernt auch
Alternativtext, ActualText und Erweiterung des getaggten Inhalts, den eine Markierung berührt,
sowie die Tags von vollständig entferntem Inhalt, sodass nichts in den Tags noch verrät, was
geschwärzt wurde.</p>
<p>Wenn in einer von einem anderen Programm geänderten Datei die Tags nicht mehr zu den Seiten
passen (Inhalt, den kein Tag enthält, Tags von Inhalt, der nicht da ist, ein falsch verweisender
Parent Tree), weist Barrierefreiheit prüfen darauf hin, und die Korrektur <b>Tags reparieren</b>
bringt sie in Ordnung.</p>


<h2 id="batch">Stapelverarbeitung</h2>
<p class="intro">Dieselben Schritte auf viele PDFs auf einmal anwenden. Sie brauchen kein
geöffnetes Dokument, und das Fenster bleibt offen, während Sie weiterarbeiten.</p>
<h3 id="batch-0">Dateien</h3>
<p class="where">Datei &gt; Stapelverarbeitung...; Werkzeuge &gt; Stapelverarbeitung...</p>
<ol>
<li>Öffnen Sie <b>Werkzeuge &gt; Stapelverarbeitung...</b>.</li>
<li>Fügen Sie die PDFs hinzu: <b>Dateien hinzufügen...</b>, <b>Ordner hinzufügen...</b>, oder legen
Sie Dateien und Ordner auf der Liste ab.</li>
<li>Fügen Sie die Schritte hinzu, oder wählen Sie eine Sequenz (siehe <a href="#batch-1">Schritte</a> und
<a href="#batch-2">Sequenzen</a>).</li>
<li>Wählen Sie, wohin die Ergebnisse gehen (siehe <a href="#batch-3">Ausgabe</a>), und klicken Sie dann auf <b>Ausführen</b>.</li>
</ol>
<p>Einige Aufgaben, die sie erledigt:</p>
<ul>
<li>Ein Büro macht 200 gescannte Rechnungen durchsuchbar und archiviert sie als PDF/A;</li>
<li>eine Anwaltskanzlei versieht eine Reihe von Offenlegungsdokumenten mit Bates-Nummern;</li>
<li>VERTRAULICH kommt auf jede Datei in einem Ordner;</li>
<li>die Markierungen auf 40 Blättern werden reduziert;</li>
<li>ein Ordner wird klein genug für den E-Mail-Versand gemacht.</li>
</ul>
<p><b>Die Dateiliste:</b></p>
<ul>
<li><b>Ordner hinzufügen...</b> fügt die PDFs des Ordners hinzu; aktivieren Sie <b>Unterordner
einbeziehen</b>, um auch die seiner Unterordner hinzuzufügen.</li>
<li>Die Liste zeigt die Seitenzahl jeder Datei oder „geschützt“ bei einer Datei, die zum Öffnen
ein Kennwort braucht.</li>
<li>Die Dateien werden in der Reihenfolge der Liste verarbeitet. <b>Nach oben</b>, <b>Nach unten</b> und <b>Nach
Name sortieren</b> (nach Ordner, dann Name) legen sie fest, und Bates-Nummern und Kombinieren folgen ihr.</li>
<li><b>Entfernen</b> nimmt die ausgewählten Dateien aus der Liste; <b>Leeren</b> leert sie.</li>
<li>Eine in einer Registerkarte geöffnete Datei wird so gelesen, wie sie zuletzt gespeichert wurde.</li>
</ul>
<h3 id="batch-passwords">Kennwortgeschützte Dateien</h3>
<p>Wählen Sie unter <b>Kennwortgeschützte Dateien:</b>, was mit einer Datei geschieht, die zum
Öffnen ein Kennwort braucht:</p>
<ul>
<li><b>Nach dem Kennwort fragen</b>: Es wird einmal abgefragt. Das Kennwort wird dann bei den
nächsten geschützten Dateien zuerst probiert, sodass bei Dateien mit gemeinsamem Kennwort nur einmal
gefragt wird. <b>Diese Datei überspringen</b> oder <b>Alle geschützten Dateien überspringen</b>
lassen sie aus.</li>
<li><b>Überspringen</b>: Geschützte Dateien werden ausgelassen.</li>
</ul>
<p>Eine Datei, die sich öffnen lässt, aber keine Änderungen erlaubt, braucht ihr
Berechtigungskennwort, das auf dieselbe Weise abgefragt wird.</p>
<p class="tip">Eine digital signierte Datei wird übersprungen, wenn ein Schritt sie ändern würde:
Die Signatur wäre dann nicht mehr gültig.</p>
<h3 id="batch-1">Schritte</h3>
<ol>
<li>Klicken Sie auf <b>Schritt hinzufügen</b>, und wählen Sie einen aus.</li>
<li>Klicken Sie auf einen Schritt, um seine Optionen zu sehen, und legen Sie sie fest.</li>
<li>Ordnen Sie die Schritte mit <b>Nach oben</b> und <b>Nach unten</b>; <b>Entfernen</b> nimmt einen
heraus.</li>
</ol>
<p>Die Schritte laufen in der aufgeführten Reihenfolge. Jeder tut genau das, was der gleichnamige
Befehl bei einem geöffneten Dokument tut:</p>
<ul>
<li><b>Text erkennen (OCR)</b>: überspringt Seiten, die bereits Text haben, sofern Sie das nicht
deaktivieren. Genauigkeit wie im OCR-Fenster. Die Seiten werden von derselben OCR wie bei Text
erkennen gelesen, in denselben kleinen Stücken und mit demselben Speicher.</li>
<li><b>Als PDF/A speichern</b>: nach den Schritten, die das Dokument ändern; nur Exportieren und
Kombinieren können folgen. Eine kennwortgeschützte Datei braucht zuerst Kennwort entfernen.</li>
<li><b>Wasserzeichen</b>: Text oder ein Bild.</li>
<li><b>Kopf-/Fußzeile</b>: mit den Platzhaltern {page} {pages} {date} {file} {bates}.</li>
<li><b>Seitenzahlen</b>.</li>
<li><b>Bates-Nummerierung</b>: Präfix, erste Nummer, Stellen, Position. Die Nummern laufen von einer
Datei zur nächsten in der Reihenfolge der Liste weiter: Die erste Datei beginnt bei der ersten
Nummer, jede weitere dort, wo die vorige aufgehört hat. Eine Datei, die fehlschlägt oder
übersprungen wird, verbraucht keine Nummern. Der Bericht nennt die erste und letzte Nummer jeder
Datei.</li>
<li><b>Kommentare reduzieren</b>: Noch nicht angewendete Schwärzungsmarkierungen bleiben
Markierungen, sofern Sie nicht Zuerst anwenden wählen.</li>
<li><b>Formularfelder reduzieren</b>: und, falls aktiviert, auch Kommentare und Markierungen.</li>
<li><b>Schwärzungen anwenden</b> und <b>Suchen und schwärzen</b>: siehe
<a href="#batch-redact">Viele Dateien schwärzen</a>.</li>
<li><b>Dokument bereinigen</b>: dieselben Optionen wie <b>Schützen &gt; Dokument bereinigen</b>.</li>
<li><b>Dateigröße reduzieren</b>: wie Komprimieren. Eine Datei, die nicht kleiner würde, bleibt
unverändert.</li>
<li><b>Seiten drehen</b>: alle, ungerade, gerade, Quer- oder Hochformatseiten oder eine Liste.</li>
<li><b>Leere Seiten löschen</b>: Seiten ohne Text und fast ohne Druckfarbe, etwa die leeren
Rückseiten eines beidseitigen Scans. Eine Seite mit Markierungen, Formularfeldern, einer Seitenzahl
oder ein paar geschriebenen Wörtern bleibt erhalten, und eine Datei bleibt nie ohne Seiten. Der
Bericht listet die gelöschten Seiten auf: Prüfen Sie sie.</li>
<li><b>Kennwort hinzufügen</b> und <b>Kennwort entfernen</b>: wie Sicherheitseigenschaften. Um ein
Berechtigungskennwort zu entfernen, geben Sie es ein.</li>
<li><b>Dokumenteigenschaften festlegen</b>: Titel, Autor, Thema, Stichwörter; {name} ist der
Name der Datei. Siehe <a href="#batch-properties">Dokumenteigenschaften vieler Dateien</a>.</li>
<li><b>Exportieren</b>: Word, Excel, PowerPoint, PNG- oder JPEG-Bilder oder Text, erstellt aus dem
Dokument in dem Zustand, den die vorherigen Schritte hinterlassen haben, und neben dem PDF
gespeichert. Der Schritt muss nach Suchen und schwärzen und Schwärzungen anwenden kommen, sonst
enthielte die Kopie noch die Wörter.</li>
<li><b>Alles in einem PDF kombinieren</b>: der letzte Schritt. Die verarbeiteten Dateien in der
Reihenfolge der Liste, mit einem Lesezeichen für jede; aktivieren Sie Auch jede Datei speichern, um
sie zusätzlich zu behalten. Eine übersprungene oder fehlgeschlagene Datei ist nicht enthalten und
verbraucht keine Bates-Nummern. Wenn Suchen und schwärzen nur markiert, heißt die Datei
Kombiniert-markiert.</li>
</ul>
<p>Das PDF jeder Datei wird geschrieben, wenn die Schritte Dokumente ändern. Gibt es nur
Exportschritte, werden nur die exportierten Dateien geschrieben.</p>
<h3 id="batch-redact">Viele Dateien schwärzen</h3>
<p><b>Schwärzungen anwenden</b> wendet die Markierungen an, die bereits in jeder Datei sind, genau
wie Schwärzungen anwenden. Die von Suchen und schwärzen markierten Wörter werden auch aus den
anderen Stellen der Datei entfernt, und von dem, was unter einer Markierung lag, bleibt nichts in
der Datei: weder im ActualText eines getaggten Bereichs noch in der Miniaturansicht der Seite oder
in der privaten Kopie der Seite eines Programms.</p>
<p><b>Suchen und schwärzen</b> nimmt eine Liste von Wörtern oder Ausdrücken entgegen, einen pro Zeile:</p>
<ul>
<li>Jedes Vorkommen wird markiert, auch in ausgeblendeten Ebenen und dort, wo eine Seite
zugeschnitten ist, und die Markierungen werden angewendet.</li>
<li>Die Wörter werden aus Feldern, Notizen, Links, Lesezeichen, Eigenschaften und den anderen
Stellen der Datei entfernt, etwa Ebenennamen, Webadressen, Formulardaten und Alternativtext, wie
es Suchen und schwärzen und Schwärzungen anwenden tun. Ein Wort, das nur an diesen Stellen
vorkommt, wird dort entfernt.</li>
<li><b>Schwärzungen anwenden</b> ist anfangs aktiviert: Die Originale bleiben unverändert, und die
geschwärzten Kopien kommen in den Ausgabeordner. Der Bericht nennt für jede Datei, was wo entfernt
wurde: die Seiten und wie viele der anderen Stellen.</li>
<li>Deaktivieren Sie es, um sie nur zur Überprüfung zu markieren. Noch wird nichts entfernt, und
der Bericht sagt das („noch wurde nichts entfernt: Öffnen Sie die Datei, und verwenden Sie
Schwärzungen anwenden“). Jede Datei, die Markierungen behält, erhält -markiert am Ende des Namens,
etwa bericht-markiert.pdf, sofern Sie kein eigenes Dateinamensmuster gewählt haben.</li>
</ul>
<p>Ist <b>Ausgeblendete Informationen entfernen</b> aktiviert (in beiden Schritten, und anfangs
aktiviert), werden Metadaten, angehängte Dateien, ausgeblendeter Text, Skripte und die vollständig
außerhalb der Seiten liegenden Markierungen jeder Datei (siehe <a href="#start-12">Markierungen
außerhalb der Seite</a>) entfernt, auch wenn nichts zum Schwärzen gefunden wurde. Ist es
deaktiviert, bleiben angehängte Dateien erhalten und werden nicht durchsucht, und der Bericht
warnt davor.</p>
<h3 id="batch-properties">Dokumenteigenschaften vieler Dateien</h3>
<p>Der Schritt <b>Dokumenteigenschaften festlegen</b> hat drei Optionen:</p>
<ul>
<li><b>Wenn die Datei schon einen hat</b>: behalten und nur Fehlendes ausfüllen (ein
nichtssagender Wert wie Untitled zählt als fehlend) oder ersetzen.</li>
<li><b>Einen Titel von der ersten Seite...</b>: angehakt erhalten leere Felder die Vorschläge von
<a href="#document-props">Ausfüllen</a> in den Dokumenteigenschaften.</li>
<li><b>Änderungen vor dem Speichern zeigen</b>: Zuerst kommt eine Liste aller Änderungen. Die
angehakten werden gespeichert, und ein neuer Wert lässt sich per Doppelklick ändern.</li>
</ul>
<p><b>Sequenzen</b>, die vor Version 1.24 gespeichert wurden, ersetzen weiterhin, was da ist, ohne
Vorschläge und ohne Liste.</p>
<h3 id="batch-2">Sequenzen</h3>
<p>Eine Sequenz speichert eine Liste von Schritten mit ihren Optionen unter einem Namen.</p>
<ul>
<li>Wählen Sie eine unter <b>Sequenz</b> aus.</li>
<li><b>Sequenz speichern...</b> speichert die aktuellen Schritte; <b>Sequenz löschen</b> entfernt
eine Ihrer eigenen.</li>
<li>Vorgefertigte: <b>Durchsuchbar machen (OCR)</b>, <b>Archivieren (OCR + PDF/A)</b>, <b>Vertraulich
(Wasserzeichen + reduzieren)</b>, <b>Bates-Nummerierung für die Herausgabe</b> und <b>Für E-Mail verkleinern</b>.</li>
</ul>
<p>Die letzten Schritte und Ausgabeoptionen werden für das nächste Mal gespeichert.</p>
<p class="tip">In Schritten eingegebene Kennwörter werden nie in einer Sequenz gespeichert.</p>
<h3 id="batch-3">Ausgabe</h3>
<p>Wohin die Ergebnisse gehen:</p>
<ul>
<li><b>Ein Ordner "Verarbeitet" neben jeder Datei</b> (Standard).</li>
<li><b>Dieser Ordner</b>: ein Ordner für alle. <b>Ordnerstruktur beibehalten</b> legt die Dateien
aus den Unterordnern eines Ordners dort in dieselben Unterordner.</li>
</ul>
<p><b>Dateiname</b>: {name} (der eigene Name der Datei), {n} (ihre Nummer in der Liste: 001, 002...),
{date} (heute) und {bates} (ihre erste Bates-Nummer), etwa {name}_ocr. Ein Name ergibt immer eine
Datei im Ausgabeordner: Schrägstriche, Doppelpunkte, .. und Laufwerksbuchstaben werden Teil des
Namens, Windows-Gerätenamen (CON, NUL, LPT1...) erhalten ein _ vorangestellt, und ein zu langer
Name wird gekürzt.</p>
<p><b>Wenn die Datei bereits vorhanden ist:</b> Fragen (Ersetzen, Alle ersetzen, Überspringen, Alle überspringen), Nummer anhängen
(Name (2).pdf), Ersetzen oder Datei überspringen.</p>
<p>Was nie überschrieben wird:</p>
<ul>
<li>Ergebnisse ersetzen nie die Dateien, aus denen sie erstellt wurden, es sei denn, Sie aktivieren
<b>Ersetzen der Originaldateien zulassen</b> (bei jedem Öffnen des Fensters ausgeschaltet).</li>
<li>Zwei Dateien mit demselben Namen überschreiben einander nie.</li>
<li>Nichts wird je außerhalb des Ausgabeordners geschrieben: Eine dort bereits vorhandene Datei,
die eine Verknüpfung ist, wird ersetzt, nicht durch sie hindurch beschrieben, und ein Ordner dort,
der eine Verknüpfung zu einem anderen Ort ist, wird übersprungen.</li>
<li>Ein Ergebnis, dessen Datei in einer Registerkarte geöffnet ist, wird übersprungen (schließen
Sie die Registerkarte, um sie zu ersetzen).</li>
</ul>
<p class="tip">Ein Ordner „Verarbeitet“ wird ausgelassen, wenn ein Ordner erneut hinzugefügt wird,
ebenso die Dateien im Ausgabeordner, wenn dieser im hinzugefügten Ordner liegt (die Ergebnisse
eines früheren Durchlaufs).</p>
<h3 id="batch-4">Ausführen</h3>
<p>Klicken Sie auf <b>Ausführen</b>. Das Fenster zeigt den Fortschritt der gerade verarbeiteten
Datei und aller Dateien.</p>
<ul>
<li><b>Abbrechen</b> stellt die gerade verarbeitete Datei fertig und hält dann an. Klicken Sie
erneut darauf (<b>Sofort anhalten</b>), um sofort anzuhalten; diese Datei wird dann ausgelassen.</li>
<li>Die Ergebnisse einer Datei erscheinen alle zusammen oder gar nicht: Nie bleibt etwas halb
Geschriebenes zurück.</li>
<li>Es ist jeweils ein Dokument geöffnet, und sein Speicher wird vor dem nächsten freigegeben,
sodass ein langer Durchlauf im Lauf der Zeit nicht mehr Speicher belegt.</li>
</ul>
<h3 id="batch-report">Der Bericht</h3>
<p>Am Ende listet der <b>Bericht</b> jede Datei als Fertig, Übersprungen, Fehlgeschlagen oder
Abgebrochen (nicht verarbeitet, weil der Durchlauf angehalten wurde) auf, mit dem Grund (ein
falsches Kennwort, eine Datei, die kein PDF ist, ein Schritt, der nicht ausgeführt werden konnte)
und dem, was geschrieben wurde.</p>
<ul>
<li><b>Bericht speichern...</b> speichert ihn als CSV-Datei (lässt sich in Excel öffnen) oder als Text.</li>
<li><b>Ausgabeordner öffnen</b> öffnet den Ordner, in den die Ergebnisse geschrieben wurden.</li>
<li><b>Bericht...</b> im Stapelverarbeitungsfenster zeigt ihn erneut an.</li>
</ul>
<p class="tip">Ist nach dem Schwärzen ein Wort noch in der Datei zu finden, wird das als Warnung
gemeldet: Prüfen Sie diese Datei.</p>


<h2 id="preferences">Einstellungen</h2>
<p class="intro">Die Optionen, die KanzonasPDF sich merkt, gesammelt in einem Fenster, dessen Bereiche links
aufgeführt sind.</p>
<h3 id="preferences-0">Datei &gt; Einstellungen...</h3>
<p class="shortcut">Strg+K</p>
<p class="where">Datei &gt; Einstellungen...; auf einem Mac das Menü KanzonasPDF</p>
<p><b>Datei &gt; Einstellungen...</b> öffnet das Fenster. Eine Option, für die es auch einen Menübefehl gibt, bewirkt
genau dasselbe wie dieser Befehl, Sie können sie also an beiden Stellen ändern.</p>
<ul>
<li><b>OK</b> übernimmt Ihre Änderungen und schließt das Fenster.</li>
<li><b>Anwenden</b> übernimmt sie sofort und lässt das Fenster geöffnet, sodass Sie die Wirkung sehen und
weiter anpassen können.</li>
<li><b>Abbrechen</b> schließt es ohne die Änderungen seit dem letzten Anwenden.</li>
</ul>
<h3 id="preferences-1">Allgemein</h3>
<ul>
<li><b>Design</b>: Wie in Windows (unter Linux und macOS Wie im System), Hell oder Dunkel.</li>
<li><b>Sprache</b>: Automatisch (die Sprache von Windows bzw. unter Linux und macOS die des Systems),
English, Español, Italiano, 简体中文 (vereinfachtes Chinesisch), Deutsch oder Français: die Menüs,
Meldungen und dieses Handbuch. Automatisch wählt Chinesisch auf einem chinesischen System mit vereinfachten Schriftzeichen. Eine Änderung
wird beim nächsten Start von KanzonasPDF wirksam.</li>
<li><b>Menüband (statt Symbolleisten)</b>, <b>Gruppennamen im Menüband anzeigen</b>, <b>Menüleiste
anzeigen</b> (nicht auf einem Mac, wo die Menüleiste immer oben am Bildschirm ist), <b>Textbeschriftungen
in Symbolleisten anzeigen</b> und <b>Automatisch nach Updates suchen</b>.</li>
<li>Unter Linux <b>KanzonasPDF zum Anwendungsmenü hinzufügen und PDFs damit öffnen</b> (siehe
<a href="#linux">KanzonasPDF unter Linux</a>).</li>
</ul>
<p>Hier steht auch, wo Ihre Einstellungen gespeichert werden: in Ihrem Windows-Benutzerprofil; unter Linux und macOS
die Einstellungsdatei und der Ordner Ihrer Unterschriften, Stempel und anderen Dateien; im portablen Modus
der Ordner data.</p>
<p class="tip">Eine gespeicherte Einstellung, die sich nicht verwenden lässt (etwa eine von Hand bearbeitete), wird durch ihren
Standardwert ersetzt. Sollte eine KanzonasPDF trotzdem am Starten hindern, startet es mit den Standardeinstellungen,
weist darauf hin und führt die alten in settings-before-reset.txt im Ordner data auf.</p>
<h3 id="preferences-2">Sie</h3>
<ul>
<li><b>Autorname für Markierungen</b>: wird bei neuen Markierungen vermerkt und auf Stempeln angezeigt (wie
Bearbeiten &gt; Autorname für Markierungen...).</li>
<li><b>Unterschreiben als</b>: die Person, deren Unterschrift und Initialen die Zeilen darunter zeigen. <b>Hinzufügen...</b>
fügt eine weitere Person hinzu, <b>Umbenennen...</b> benennt die gewählte um, <b>Entfernen...</b> entfernt sie mit ihrer gespeicherten
Unterschrift und ihren Initialen, nach Eingabe ihrer PIN, falls sie eine hat. Die erste Person lässt sich umbenennen, aber
nicht entfernen; bis sie umbenannt ist, zeigt sie den Autornamen.</li>
<li><b>Ihre Unterschrift</b> und <b>Ihre Initialen</b>: ob sie bereits gespeichert sind, mit <b>Meine Unterschrift
einrichten...</b> und <b>Meine Initialen einrichten...</b>.</li>
<li><b>Breite der Unterschrift</b> und <b>Breite der Initialen</b>: wie breit sie beim Klicken platziert werden (in
Zoll). Ziehen Sie beim Platzieren einen Rahmen auf, um sie genau so breit zu machen.</li>
<li><b>Datumsformat</b>: wie das Werkzeug Datum das heutige Datum schreibt.</li>
<li><b>Unterschrifts-PIN</b>: <b>PIN ändern...</b> legt die PIN fest, die Ihre Unterschrift und Ihre Initialen schützt, ändert
oder entfernt sie. Lassen Sie die neue PIN leer, um sie zu entfernen.</li>
</ul>
<p>Ihre Unterschrift und Ihre Initialen werden nur auf diesem Computer gespeichert (im portablen Modus im Ordner
data).</p>
<h3 id="preferences-3">Markierungsstile</h3>
<p>Wählen Sie links ein Werkzeug, um seine Standardfarben, Linienstärke, Schriftgröße, Füllung, Deckkraft und
Weiteres festzulegen: dieselben Einstellungen, die der Eigenschaftenbereich zeigt, wenn dieses Werkzeug aktiv ist. <b>Standardwerte
wiederherstellen</b> setzt ein Werkzeug auf den Auslieferungszustand von KanzonasPDF zurück.</p>
<h3 id="preferences-4">Start und Öffnen</h3>
<ul>
<li><b>Dokumente wieder öffnen, die beim Beenden von KanzonasPDF geöffnet waren</b> (standardmäßig aus). Das
funktioniert auch, wenn ein Setup KanzonasPDF zum Aktualisieren schließt oder Windows es beim Herunterfahren oder
Abmelden schließt.</li>
<li><b>Vor dem Beenden von KanzonasPDF mit mehreren geöffneten Dokumenten fragen</b> (standardmäßig ein). Bei
nicht gespeicherten Änderungen in einem davon fragt KanzonasPDF immer.</li>
<li><b>Zoom beim Öffnen</b>: Seitenbreite (der Standard), Ganze Seite (die ganze Seite im Fenster),
Originalgröße (100%) oder Der Zoom beim letzten Schließen.</li>
<li><b>Auf der zuletzt angezeigten Seite wieder öffnen</b> (standardmäßig ein).</li>
</ul>
<h3 id="preferences-5">Speichern</h3>
<ul>
<li><b>Nicht gespeicherte Änderungen sichern alle</b>: standardmäßig 5 Minuten, bis zu 60; Aus schaltet es ab.</li>
<li><b>Sicherungsordner</b>: <b>Ändern...</b> wählt einen anderen Ordner (wenn KanzonasPDF dort nicht schreiben
kann, meldet es das); <b>Standard verwenden</b> kehrt zum Standardordner zurück (im portablen Modus im Ordner
data); <b>Sicherungsordner öffnen</b> zeigt ihn an.</li>
</ul>
<p>Von jedem Dokument mit nicht gespeicherten Änderungen wird eine Kopie im Sicherungsordner aufbewahrt und gelöscht, wenn Sie
es speichern oder schließen. Wenn KanzonasPDF oder der Computer unerwartet beendet wird, bietet der nächste Start an,
die Kopien zu öffnen.</p>
<p>Wenn ein Setup oder das Herunterfahren von Windows (unter Linux das Abmelden oder Herunterfahren)
KanzonasPDF schließt, kann nichts gefragt werden. Daher werden die neuesten nicht gespeicherten Änderungen jedes Dokuments zuerst
in seine Kopie geschrieben, und der nächste Start bietet sie auf dieselbe Weise an.</p>
<p>Jede Kopie öffnet sich in einer Registerkarte, die nach ihrer Originaldatei benannt ist, mit dem Zusatz „(wiederhergestellt)“, und ist als
nicht gespeichert gekennzeichnet. Speichern fragt, wo sie abgelegt werden soll, und schlägt die Originaldatei vor (oder Unbenannt bei einer
nie gespeicherten PDF-Datei). Angebotene Kopien bleiben 30 Tage im Sicherungsordner.</p>
<p>Sicherungen geöffneter Dokumente werden in einen neuen Sicherungsordner verschoben; früher wiederhergestellte Kopien bleiben im
alten. Kennwortgeschützte Dokumente werden nicht gesichert, weil die Kopie das Kennwort nicht
hätte.</p>
<p class="tip">Wählen Sie einen Sicherungsordner auf diesem Computer. Ein Netzwerkordner oder ein mit der Cloud synchronisierter Ordner funktioniert auch,
aber Ihre nicht gespeicherten Änderungen werden dann dorthin kopiert.</p>
<h3 id="preferences-6">Messen</h3>
<ul>
<li><b>Standardeinheiten für einen neuen Maßstab</b>: die Einheiten, die für eine Seite ohne Maßstab angeboten werden
(standardmäßig Fuß und Zoll).</li>
<li><b>Fuß und Zoll runden auf</b>: 1/2" bis 1/64" (standardmäßig 1/16").</li>
<li><b>Dezimalstellen</b> für die anderen Einheiten: Automatisch (2, ganze Millimeter), der Standard, oder
0 bis 4.</li>
</ul>
<p>Vorhandene Messbeschriftungen werden aktualisiert, sobald Sie sie das nächste Mal verschieben oder bearbeiten.</p>
<h3 id="preferences-7">Maus</h3>
<p>Wählen Sie den Mausmodus: <b>Standard</b>, <b>Hand</b> oder <b>CAD</b>. Das Werkzeug des Modus ist dasjenige, mit dem
KanzonasPDF startet und zu dem Esc zurückkehrt. Jeder Modus hat eigene Optionen (anfangs ein
oder aus):</p>
<ul>
<li>Standard: Eine Seite pro Mausradschritt blättern (ein), Freie Seitenbewegung (aus).</li>
<li>Hand: Freie Seitenbewegung (ein), Eine Seite pro Mausradschritt blättern (ein).</li>
<li>CAD: Das Mausrad zoomt am Cursor (Strg+Mausrad blättert), Fadenkreuz, Offene Arbeitsfläche um die
Seiten, Fenster- (blau) und Kreuzen-Auswahl (grün), Klicken, bewegen, klicken, ohne die Taste je gedrückt zu halten
(Auswahlrahmen, Griffe, Verschieben der Auswahl, Zeichnen; aus: ziehen), Maustaste gedrückt halten und ziehen,
um ein Lasso zu zeichnen, Registerkarte CAD anzeigen, Über der Zeichnung eingegebene Buchstaben gehen an die Befehlszeile. Alle sind
ein außer dem Lasso: Im CAD-Modus wird keine Taste gedrückt gehalten, außer Sie wünschen es.</li>
<li><b>Mittelklick auf einen Link öffnet</b>: Jedes Mal fragen, Eine neue Registerkarte oder Die geteilte Ansicht (siehe
<a href="#navigate-2">Das Ziel eines Links nebenbei ansehen</a>).</li>
</ul>
<p>Ist Klicken, bewegen, klicken aus, wird im CAD-Modus wie in den anderen Modi gezogen: Drücken, Ziehen und Loslassen
zieht einen Auswahlrahmen (oder ein Lasso) auf, verschiebt die Auswahl, einen Griff oder eine Form.</p>
<p>Der Hinweis unter Eine Seite pro Mausradschritt blättern sagt, wann die Option gilt: nur solange die ganze Seite
ins Fenster passt, wie nach Ganze Seite.</p>
<p class="tip">Wer vor Version 1.5 die Maus im CAD-Stil verwendet hat, hat Über der Zeichnung eingegebene Buchstaben
gehen an die Befehlszeile ausgeschaltet, sodass die gewohnten Werkzeug-Tastenkürzel mit einem Buchstaben weiter funktionieren.</p>
<h3 id="preferences-8">Seiten und Anzeige</h3>
<ul>
<li><b>Seitenreihenfolge sperren</b> (Seitenbereich).</li>
<li><b>Kommentarfelder anzeigen</b>, <b>Formularfelder hervorheben</b>, <b>Nachtmodus (weiße Linien auf
Schwarz)</b>, <b>Dünne Linien verbessern</b>, <b>Linienstärken anzeigen</b> und <b>Maßstabsleiste anzeigen</b>.</li>
<li><b>Seitengröße für neue PDFs</b>: die Größe und Ausrichtung (Hochformat oder Querformat), die Datei &gt; Neues PDF
verwendet, oder Jedes Mal fragen. Eine benutzerdefinierte Größe wird direkt in Datei &gt; Neues PDF eingegeben; die zuletzt
eingegebene wird auch hier angeboten.</li>
</ul>
<p><b>Raster und Fangen</b>, alles an einer Stelle (dieselben Einstellungen wie Ansicht &gt; Rastereinstellungen...;
siehe <a href="#snap">Raster und Fang</a>):</p>
<ul>
<li><b>Rasterabstand (auf Papier)</b> und seine Einheiten sowie <b>Dunklere Linie alle</b>: der Abstand der dunkleren
Linien.</li>
<li><b>Raster anzeigen</b>, <b>Am Raster fangen</b>, <b>An Objekten fangen</b> und <b>An Seite fangen</b>.</li>
</ul>
<p class="tip">Halten Sie beim Zeichnen oder Ziehen Alt gedrückt, um einen Punkt ohne Fangen zu setzen.</p>
<h3 id="preferences-9">Lesen</h3>
<ul>
<li><b>Vorlesestimme</b>: die Stimme, mit der Vorlesen liest, aus den auf dem
Computer installierten Stimmen (die Liste wird beim Aufklappen gefüllt).</li>
<li><b>Lesegeschwindigkeit</b>: nach links langsamer, nach rechts schneller; die Mitte ist die normale
Geschwindigkeit der Stimme. Mit <b>Testen</b> hören Sie Stimme und Geschwindigkeit.</li>
<li><b>Geschwindigkeit des automatischen Bildlaufs</b>: in Pixel pro Sekunde. Während der automatische Bildlauf läuft, ändern die Pfeiltasten
Hoch und Runter sie.</li>
</ul>
<p>Die Textgröße der Leseansicht stellen Sie mit ihren Schaltflächen A+ und A&minus; oder mit Strg+Mausrad ein.</p>
<h3 id="preferences-10">OCR</h3>
<p><b>Standardgenauigkeit</b>: die Genauigkeit, mit der der Dialog Text erkennen (OCR) beginnt. Automatisch (schnell, bei Bedarf
schärfer wiederholt), der Standard; Schnell (150 dpi: saubere Scans, Text in normaler Größe); Normal (300 dpi);
oder Hoch (400 dpi, prüft jede Ausrichtung: kleine Schrift, schlechte Scans).</p>


<h2 id="install">Installieren, aktualisieren und deinstallieren</h2>
<p class="intro">KanzonasPDF unter Windows installieren oder ohne Installation ausführen, auf dem neuesten Stand halten
und entfernen. Für andere Systeme siehe <a href="#linux">KanzonasPDF unter Linux</a> und
<a href="#macos">KanzonasPDF unter macOS</a>.</p>
<h3 id="install-setup">Unter Windows installieren</h3>
<p class="where"><b>KanzonasPDF-v&lt;version&gt;-setup.exe</b></p>
<ol>
<li>Führen Sie das Setup aus. Es hat ein blaues Symbol; das Programm selbst ist rot.</li>
<li>Behalten Sie auf der ersten Seite die Installation für Ihr Windows-Konto bei, oder wählen Sie „alle Benutzer“, wenn
Sie Administrator sind und das möchten.</li>
<li>Wählen Sie, ob eine Desktopverknüpfung angelegt (anfangs aus) und KanzonasPDF als App
zum Öffnen von PDF-Dateien angeboten werden soll.</li>
</ol>
<p>Administratorrechte sind nicht nötig: Es wird für Ihr Windows-Konto installiert, sofern Sie nicht
alle Benutzer wählen. Es legt eine Verknüpfung im Startmenü an.</p>
<h3 id="install-1">Als Standard-App für PDF-Dateien festlegen</h3>
<ol>
<li>Klicken Sie mit der rechten Maustaste auf eine beliebige PDF-Datei &gt; Öffnen mit &gt; Andere App auswählen.</li>
<li>Wählen Sie KanzonasPDF und aktivieren Sie „Immer diese App zum Öffnen von .pdf-Dateien verwenden“.</li>
</ol>
<p>Windows erlaubt Installationsprogrammen nicht, dies ohne Rückfrage zu tun.</p>
<p>Wenn Sie eine weitere PDF-Datei öffnen, während KanzonasPDF läuft, öffnet sie sich als neue Registerkarte im selben
Fenster.</p>
<h3 id="install-2">Miniaturansichten im Datei-Explorer</h3>
<p>Sobald KanzonasPDF Ihre Standard-App für PDF-Dateien ist, zeigen die Ordner im Explorer die erste Seite jeder PDF-Datei
statt des KanzonasPDF-Symbols (in der Ansicht Mittelgroße Symbole oder größer).</p>
<ul>
<li>Sie werden mit derselben PDF-Engine wie in KanzonasPDF gezeichnet, von Windows außerhalb des Explorers
selbst.</li>
<li>Eine PDF-Datei mit Kennwort zeigt das Symbol.</li>
<li>Die portablen Versionen fügen sie nicht hinzu (sie ändern nichts an Windows).</li>
</ul>
<p>Vorschauen (das Vorschaufenster des Explorers, Alt+P, und die Anlagenvorschau von Outlook) stammen von
der eigenen PDF-Vorschau von Windows. Outlook verwendet nur Vorschauprogramme, die für den ganzen Computer installiert sind, daher
bringt KanzonasPDF kein eigenes mit (mit einem eigenen meldete Outlook für PDF-Dateien, es sei keine Vorschau
installiert).</p>
<p class="tip">Wenn ein Ordner noch Symbole zeigt, zeigt Windows die Bilder, die es von früher
gespeichert hat: Sie werden neu gezeichnet, wenn sich Dateien ändern, oder sofort, nachdem Sie in der Datenträgerbereinigung
„Miniaturansichten“ bereinigt haben.</p>
<h3 id="install-4">Aktualisieren</h3>
<p class="where">Jetzt aktualisieren, im Update-Hinweis oder unter Hilfe &gt; Nach Updates suchen...</p>
<ol>
<li>Klicken Sie auf <b>Jetzt aktualisieren</b>.</li>
<li>Speichern Sie Ihre geöffneten Dokumente, wenn Sie dazu aufgefordert werden.</li>
</ol>
<p>KanzonasPDF lädt das neue Setup nur von GitHub herunter und führt es nur aus, wenn der sha256-Wert der Datei
mit dem Hashwert übereinstimmt, der mit dieser Version veröffentlicht wurde. Es wird geschlossen, installiert die neue Version über diese
(für Sie oder, mit der Administratorabfrage von Windows, für alle Benutzer, wenn es so
installiert wurde) und startet neu.</p>
<p>Oder führen Sie das neuere Setup selbst über dem alten aus; vorher deinstallieren ist nicht nötig. So oder
so wird es am selben Ort installiert und behält Ihre Einstellungen, Unterschriften, Stempel und Ihren
Werkzeugkasten.</p>
<p><b>COM Surrogate:</b> Sobald der Explorer die Miniaturansicht einer PDF-Datei gezeigt hat, hält Windows den Teil für die Miniaturansichten
in einem COM Surrogate geladen. Das Setup schließt ihn (Windows startet ihn wieder, wenn er das nächste Mal
gebraucht wird). Von Hand ausgeführt, führt das Setup ihn unter „Vorbereitung der Installation“ auf, mit ausgewählter Option <b>Anwendungen
automatisch schließen</b>.</p>
<p class="tip">Wenn ein Update nicht abgeschlossen wird, meldet KanzonasPDF das beim nächsten Start, mit dem
Protokoll des Setups, und bietet an, dieses Setup mit seinen Fenstern auszuführen, die zeigen, was im Weg ist.</p>
<h3 id="install-uninstall">Deinstallieren</h3>
<p class="where">Windows-Einstellungen &gt; Apps</p>
<p>Deinstallieren Sie KanzonasPDF dort oder mit dem Deinstallationsprogramm im Installationsordner.</p>
<h3 id="install-5">Portable Version</h3>
<p class="where"><b>KanzonasPDF-portable.zip</b></p>
<ol>
<li>Entpacken Sie den Ordner KanzonasPDF an einen beliebigen Ort: einen USB-Stick, ein Netzlaufwerk, Ihre Dokumente.</li>
<li>Führen Sie KanzonasPDF.exe aus.</li>
</ol>
<p>Keine Installation. Wegen der darin enthaltenen Datei portable.txt werden Ihre Einstellungen, Unterschriften, Stempelbilder
und Ihr Zertifikat in einem Ordner <b>data</b> neben dem Programm statt in der Registrierung und den Benutzerordnern
des Computers gespeichert, sodass sie mit dem Ordner mitwandern. Halten Sie den ganzen Ordner
zusammen. Der Fenstertitel und Hilfe &gt; Info zeigen <b>(portabel)</b>, wenn diese Kopie im
portablen Modus läuft.</p>
<p>Der Download hat bei jeder Version denselben Namen (KanzonasPDF-portable.zip, mit einem
Ordner KanzonasPDF darin), sodass sich der Pfad des Programms nie ändern muss.</p>
<p><b>Zum Aktualisieren</b> verwenden Sie <b>Jetzt aktualisieren</b> im Update-Hinweis oder unter Hilfe &gt; Nach
Updates suchen...: KanzonasPDF lädt die neue portable ZIP-Datei nur von GitHub herunter und installiert sie nur,
wenn der sha256-Wert der Datei mit dem Hashwert übereinstimmt, der mit dieser Version veröffentlicht wurde. Es fragt, ob geöffnete
Dokumente gespeichert werden sollen, wird geschlossen, ersetzt seine Programmdateien im selben Ordner und startet neu.</p>
<p>Oder aktualisieren Sie von Hand: Schließen Sie KanzonasPDF und entpacken Sie den neuen Download über denselben Ordner,
wobei Sie die Dateien ersetzen.</p>
<p>So oder so bleibt Ihr Ordner data erhalten, und wenn Sie KanzonasPDF.exe als Standard-App für PDF-Dateien festgelegt haben
(Windows-Einstellungen &gt; Apps &gt; Standard-Apps), bleibt es der Standard. Das Öffnen einer angehängten Datei
verwendet weiterhin den temporären Ordner von Windows.</p>
<p>Der Download <b>KanzonasPDF-windows.zip</b> ist dasselbe Programm ohne die Datei portable.txt:
Es läuft aus jedem Ordner, speichert die Einstellungen aber wie die installierte
Version auf dem Computer.</p>
<p class="tip">Wenn „Alle extrahieren“ von Windows einen neuen Ordnernamen vorschlägt, ändern Sie ihn in den Ordner, den Sie
bereits verwenden.</p>
<h3 id="install-6">Version für PortableApps.com</h3>
<p class="where">KanzonasPDF Portable, für die PortableApps.com Platform</p>
<p>Ihre Einstellungen und Dateien werden im Ordner <b>Data</b> des Pakets gespeichert. Die PortableApps.com
Platform aktualisiert es, daher sucht KanzonasPDF nicht nach Updates und bietet Jetzt aktualisieren nicht an, es sei denn, Sie schalten
Hilfe &gt; Automatisch nach Updates suchen wieder ein.</p>
<p>Beide portablen Versionen folgen Ihrem USB-Stick zu einem neuen Laufwerksbuchstaben: Wenn Zuletzt verwendet
E:\\Docs\\plan.pdf aufführt und der Stick jetzt F: ist, wird F:\\Docs\\plan.pdf geöffnet.</p>
<h3 id="install-7">Hilfe &gt; Nach Updates suchen</h3>
<p class="where">Hilfe &gt; Nach Updates suchen...; Hilfe &gt; Automatisch nach Updates suchen</p>
<p><b>Hilfe &gt; Nach Updates suchen...</b> fragt bei GitHub nach, ob eine neuere Version von KanzonasPDF
veröffentlicht wurde, und ein Fenster teilt Ihnen die Antwort mit. Gibt es eine neuere Version, führt es die <b>Neuerungen
seit Ihrer Version</b> auf: die kurzen Hinweise aller Versionen, die neuer als Ihre sind, die neueste zuerst (auf
Spanisch oder Italienisch, wenn KanzonasPDF in dieser Sprache ist und die Hinweise darin vorliegen, sonst auf
Englisch).</p>
<ul>
<li><b>Herunterladen</b> öffnet die Versionsseite in Ihrem Browser.</li>
<li><b>Jetzt aktualisieren</b> aktualisiert diese Kopie an Ort und Stelle (siehe <a href="#install-4">Aktualisieren</a>; nicht in der
Version für PortableApps.com, die von ihrer Plattform aktualisiert wird).</li>
</ul>
<p><b>Hilfe &gt; Automatisch nach Updates suchen</b>, aktiviert (der Standard), sucht im Hintergrund:</p>
<ul>
<li>beim ersten Öffnen von KanzonasPDF an jedem Tag, einige Sekunden nach dem Start (erneutes Öffnen
am selben Tag sucht nicht);</li>
<li>um 8 Uhr nach der Uhrzeit Ihres Computers, wenn KanzonasPDF dann geöffnet ist (im Ruhezustand um 8 Uhr: wenn der
Computer aufwacht).</li>
</ul>
<p>Zu anderen Zeiten sucht es nie. Gibt es eine neuere Version, bietet ein Hinweis unten im
Fenster <b>Neuerungen</b> (dieselben Hinweise), <b>Jetzt aktualisieren</b>, <b>Herunterladen</b>, <b>Diese Version
überspringen</b> und <b>Später</b> an. Gibt es nichts Neueres, meldet die Statusleiste das einige
Sekunden lang („Nach Updates gesucht: Sie haben die neueste Version“).</p>
<p>Wenn die Suche GitHub nicht erreicht (keine Verbindung, GitHub hat nicht geantwortet oder das Limit von GitHub
für Ihr Netzwerk wurde erreicht), meldet das ein Hinweis unten im Fenster, mit <b>Erneut
versuchen</b> und <b>Schließen</b>. Sie können weiterarbeiten; es versucht es nicht von selbst erneut.</p>
<p>Nichts wird heruntergeladen oder installiert, bevor Sie auf eine Schaltfläche klicken. Deaktivieren Sie die automatische Suche, dann
nimmt KanzonasPDF nie von selbst Kontakt mit GitHub auf; Hilfe &gt; Nach Updates suchen fragt weiterhin nach, wenn Sie es
wählen.</p>
<h3 id="install-8">Hilfe &gt; Problem melden oder Idee vorschlagen...</h3>
<p><b>Hilfe &gt; Problem melden oder Idee vorschlagen...</b> öffnet die Seite von KanzonasPDF auf GitHub in
Ihrem Browser, mit Formularen für einen Fehlerbericht oder eine Idee (zum Senden ist ein kostenloses GitHub-Konto
nötig). Beschreiben Sie, was Sie getan haben und was passiert ist.</p>
<p class="tip">Bitte hängen Sie keine vertraulichen PDF-Dateien an. Sicherheitsprobleme (Schwärzen, Kennwörter,
Signaturen) haben dort ein eigenes, nicht öffentliches Formular.</p>


<h2 id="linux">KanzonasPDF unter Linux</h2>
<p class="intro">Unter Linux gibt es KanzonasPDF in zwei Formen mit demselben Programm: ein <b>.deb-Paket</b> für Debian, Ubuntu und Linux Mint, das es zum Anwendungsmenü hinzufügt, und ein <b>AppImage</b>, eine einzige Datei, die auf den meisten Distributionen ohne Installation läuft. Dieses Kapitel behandelt, was sich von Windows unterscheidet.</p>
<h3 id="linux-0">Installieren</h3>
<p><b>Das .deb-Paket</b> ist für Debian 12, Ubuntu 22.04, Linux Mint 21 oder neuer und darauf aufbauende Systeme:</p>
<ol>
<li>Laden Sie <b>kanzonaspdf_&lt;Version&gt;_amd64.deb</b> von der Seite Releases herunter.</li>
<li>Führen Sie in einem Terminal, im Ordner, in den Sie es heruntergeladen haben, <code>sudo apt install ./kanzonaspdf_*_amd64.deb</code> aus. apt installiert auch die Systembibliotheken, die es braucht.</li>
<li>Starten Sie KanzonasPDF aus dem Anwendungsmenü oder mit <code>kanzonaspdf</code>.</li>
</ol>
<p><b>Das AppImage</b> läuft auf jeder Distribution, die so neu wie Ubuntu 22.04 ist (glibc 2.35 oder neuer), ohne Installation und ohne Administratorrechte:</p>
<ol>
<li>Laden Sie <b>KanzonasPDF-x86_64.AppImage</b> von der Seite Releases herunter.</li>
<li>Machen Sie es ausführbar: Rechtsklick &gt; Eigenschaften &gt; Zugriffsrechte &gt; Datei als Programm
ausführen, oder <code>chmod +x KanzonasPDF-x86_64.AppImage</code>.</li>
<li>Doppelklicken Sie darauf.</li>
</ol>
<p><b>Ein FUSE-Fehler:</b> Wenn das AppImage nicht startet und meldet, dass es sich nicht einhängen kann, installieren Sie FUSE 3 (<code>sudo apt install fuse3</code> unter Debian und Ubuntu, <code>sudo dnf install fuse3</code> unter Fedora) oder starten Sie es mit <code>--appimage-extract-and-run</code>. libfuse2 braucht es nicht.</p>
<h3 id="linux-1">Anwendungsmenü und Standard-App für PDF-Dateien</h3>
<p class="where">Datei &gt; Einstellungen... &gt; Allgemein</p>
<p><b>Das .deb-Paket:</b> KanzonasPDF ist bereits im Anwendungsmenü, und die Option heißt <b>PDFs mit KanzonasPDF öffnen</b>. Aktivieren Sie sie, damit KanzonasPDF für Sie PDF-Dateien öffnet; deaktivieren Sie sie, um sie der App zurückzugeben, die Ihr Desktop wählt.</p>
<p><b>Beim Wechsel vom AppImage zum .deb:</b> Deaktivieren Sie zuerst die Option des AppImage, sonst zeigt das Anwendungsmenü KanzonasPDF zweimal.</p>
<p><b>Das AppImage:</b> Aktivieren Sie <b>KanzonasPDF zum Anwendungsmenü hinzufügen und PDFs damit öffnen</b>. Das fügt nur für Ihren Benutzer einen Menüeintrag
und ein Symbol hinzu (in ~/.local/share) und macht KanzonasPDF zu der App, die
PDF-Dateien öffnet.</p>
<ul>
<li>Deaktivieren Sie die Option, um beides wieder zu entfernen; die App, die PDF-Dateien vorher geöffnet hat, ist dann wieder der
Standard.</li>
<li>Wenn Sie selbst einen Menüeintrag namens kanzonaspdf.desktop angelegt hatten, wird er beiseitegelegt, solange
der eigene von KanzonasPDF vorhanden ist, und kehrt zurück, wenn Sie die Option deaktivieren.</li>
<li>Wenn Sie das AppImage verschieben, starten Sie es einmal von seinem neuen Ort aus, und der Menüeintrag folgt
ihm.</li>
</ul>
<p class="tip">Manche Desktops zeigen den neuen Eintrag erst, nachdem Sie sich ab- und wieder angemeldet haben.</p>
<p><b>Der versteckte Eintrag:</b> Solange die Option nicht aktiviert ist, hält das AppImage einen versteckten Eintrag mit diesem
Namen bereit, mit dem Symbol: Kein Menü zeigt ihn, und er öffnet keine Dateien. Unter Wayland
nehmen Taskleiste, Dock und Fensterumschalter das Symbol eines Fensters nur aus einem solchen
Eintrag, ohne ihn zeigen sie ein leeres Symbol. Wenn Sie die Option aktivieren, ersetzt sie
ihn.</p>
<h3 id="linux-2">Aktualisieren</h3>
<p class="where">Jetzt aktualisieren, im Update-Hinweis oder unter Hilfe &gt; Nach Updates suchen...</p>
<p><b>Das .deb-Paket:</b> Jetzt aktualisieren lädt das neue .deb nur von GitHub herunter und prüft, ob sein sha256-Wert mit dem mit der Version veröffentlichten Hashwert übereinstimmt. Dann fragt es, ob geöffnete Dokumente gespeichert werden sollen, schließt sich, installiert es (Ihr Computer fragt nach Ihrem Passwort) und startet die neue Version.</p>
<ul>
<li>Wenn die Installation nicht fertig wird (das Passwort wurde nicht eingegeben, oder ein anderes Programm installierte gerade Software), sagt KanzonasPDF das beim nächsten Start, mit dem Befehl, um es selbst zu installieren.</li>
<li>Wenn Sie ein Dokument geöffnet lassen, wird nichts installiert.</li>
<li>Fehlen auf Ihrem Computer pkexec oder apt-get, gibt es kein Jetzt aktualisieren: Der Hinweis informiert Sie nur, und Herunterladen öffnet die Seite der Version.</li>
</ul>
<p><b>Das AppImage:</b> Jetzt aktualisieren lädt das neue AppImage nur von GitHub herunter, prüft, ob sein sha256-Wert mit
dem mit der Version veröffentlichten Hashwert übereinstimmt, und setzt es an die Stelle der alten Datei: gleicher Name und
Ort, sodass Menüeintrag und Standard-App weiter funktionieren. Dann fragt es, ob geöffnete Dokumente gespeichert werden sollen,
wird geschlossen und startet die neue Version.</p>
<ul>
<li>Wenn Sie ein Dokument geöffnet lassen, startet die neue Version beim nächsten Öffnen von
KanzonasPDF.</li>
<li>Liegt das AppImage in einem Ordner, den Sie nicht ändern können, öffnet sich stattdessen die Versionsseite: Laden Sie
die neue Datei herunter und ersetzen Sie die alte selbst.</li>
<li>Wenn Sie das AppImage mit --appimage-extract-and-run starten, wird die neue Version auf dieselbe Weise
gestartet.</li>
</ul>
<p class="tip">Aus dem Quellcode ausgeführt, weist KanzonasPDF nur auf neue Versionen hin.</p>
<h3 id="linux-3">Ihre Dateien</h3>
<ul>
<li>Einstellungen: ~/.config/KanzonasPDF/KanzonasPDF.conf</li>
<li>Unterschriften, Stempelbilder, Ihr Zertifikat und Sicherungen:
~/.local/share/KanzonasPDF/KanzonasPDF</li>
</ul>
<p>Datei &gt; Einstellungen... &gt; Allgemein zeigt beides an.</p>
<p>Beim Abmelden oder Herunterfahren (oder bei Strg+C oder beim Schließen des Terminals, aus dem KanzonasPDF gestartet wurde)
mit nicht gespeicherten Änderungen bleiben Sicherungskopien erhalten, die beim nächsten Start angeboten werden, wie unter
Windows.</p>
<h3 id="linux-4">Schriftarten</h3>
<p>Text bearbeiten verwendet die für fontconfig installierten Schriftarten (/usr/share/fonts, ~/.local/share/fonts,
~/.fonts...).</p>
<ul>
<li>TrueType- und OpenType-Schriftarten werden eingebettet, auch TrueType-Sammlungen (.ttc, wie die meisten
chinesischen, japanischen und koreanischen Schriftarten: die erste Schriftart in der Datei).</li>
<li>Eine Type-1-Schriftart nicht; stattdessen wird Helvetica verwendet.</li>
<li>Sans Serif, Serif und Monospace verwenden die Schriftart, die Ihr System dafür anzeigt.</li>
</ul>
<h3 id="linux-5">Unterschiede zu Windows</h3>
<ul>
<li>Die erste Auswahl unter Ansicht &gt; Design ist <b>Wie System</b> (die helle oder dunkle Einstellung des
Desktops).</li>
<li>Digitales Signieren verwendet Ihr persönliches Zertifikat oder eine .pfx/.p12-Datei (es gibt keinen Windows-Zertifikatspeicher).</li>
<li>Drucken erfordert einen im System eingerichteten Drucker (CUPS).</li>
<li>Die Fenster zum Öffnen und Speichern sind die des Desktops oder die von Qt.</li>
</ul>
<h3 id="linux-6">Entfernen</h3>
<p><b>Das .deb-Paket:</b> Führen Sie <code>sudo apt remove kanzonaspdf</code> aus.</p>
<p><b>Das AppImage</b> entfernen Sie in zwei Schritten:</p>
<ol>
<li>Deaktivieren Sie die Option unter Datei &gt; Einstellungen... &gt; Allgemein (siehe
<a href="#linux-1">Anwendungsmenü und Standard-App für PDF-Dateien</a>).</li>
<li>Löschen Sie das AppImage.</li>
</ol>
<p>Um auch Ihre Einstellungen und Dateien zu entfernen, löschen Sie ~/.config/KanzonasPDF und
~/.local/share/KanzonasPDF.</p>
<p><b>Der versteckte Eintrag</b> des AppImage (~/.local/share/applications/kanzonaspdf.desktop, mit
seinem Symbol in ~/.local/share/icons/hicolor/256x256/apps) bewirkt nichts mehr, sobald das
AppImage gelöscht ist: Löschen Sie ihn auch, wenn Sie möchten.</p>


<h2 id="macos">KanzonasPDF unter macOS</h2>
<p class="intro">KanzonasPDF für Macs mit Apple Chip, als Image-Datei. Dieses Kapitel behandelt,
was sich von Windows unterscheidet.</p>
<h3 id="macos-0">Installieren</h3>
<ol>
<li>Laden Sie von der Seite Releases <b>KanzonasPDF-macos-arm64.dmg</b> herunter.</li>
<li>Öffnen Sie die Image-Datei und ziehen Sie KanzonasPDF auf den Ordner Programme daneben.</li>
<li>Werfen Sie die Image-Datei aus.</li>
</ol>
<p>Es ist für Macs mit Apple Chip (M1 oder neuer: Apple-Menü &gt; Über diesen Mac zeigt Chip Apple
M...) und macOS 14.4 (Sonoma) oder neuer. Für Macs mit Intel-Prozessor gibt es noch keine Version;
eine kann später kommen, wenn danach gefragt wird.</p>
<p class="tip">Starten Sie KanzonasPDF aus Programme, nicht aus der Image-Datei.</p>
<h3 id="macos-1">Beim ersten Öffnen (Dennoch öffnen)</h3>
<ol>
<li>Öffnen Sie KanzonasPDF. macOS hält es an und meldet, Apple könne nicht überprüfen, ob es frei von Schadsoftware ist:
Klicken Sie auf <b>Fertig</b> (nicht In den Papierkorb legen).</li>
<li>Öffnen Sie Systemeinstellungen &gt; <b>Datenschutz &amp; Sicherheit</b> und scrollen Sie nach unten zu Sicherheit, wo
steht, dass KanzonasPDF blockiert wurde.</li>
<li>Klicken Sie auf <b>Dennoch öffnen</b> und bestätigen Sie mit Ihrem Passwort oder Touch ID.</li>
<li>Klicken Sie noch einmal auf <b>Dennoch öffnen</b>.</li>
</ol>
<p>macOS hält es an, weil KanzonasPDF noch nicht von Apple signiert und notarisiert ist. Danach
öffnet es sich wie jede andere App. macOS fragt erneut, nachdem Sie eine neue Version installiert haben.</p>
<p class="tip">Tun Sie das nur mit einer Image-Datei von der Seite Releases dieses Projekts. Sie können sie
vorher im Terminal mit <code>shasum -a 256 KanzonasPDF-macos-arm64.dmg</code> prüfen: Das Ergebnis muss
mit der Zeile der Datei in SHA256SUMS.txt der Version übereinstimmen.</p>
<h3 id="macos-2">PDF-Dateien öffnen</h3>
<p>Doppelklicken Sie auf eine PDF-Datei, verwenden Sie Öffnen mit im Finder, ziehen Sie PDF-Dateien auf KanzonasPDF im Dock oder verwenden Sie
<b>Datei &gt; Öffnen...</b>. Eine PDF-Datei, die Sie öffnen, während KanzonasPDF läuft, öffnet sich als neue Registerkarte im selben
Fenster.</p>
<h3 id="macos-default">Alle PDF-Dateien damit öffnen</h3>
<ol>
<li>Wählen Sie im Finder eine PDF-Datei aus und wählen Sie Ablage &gt; Informationen.</li>
<li>Wählen Sie unter Öffnen mit KanzonasPDF.</li>
<li>Klicken Sie auf <b>Alle ändern...</b>.</li>
</ol>
<h3 id="macos-3">Tasten</h3>
<p>Wo dieses Handbuch Strg schreibt, drücken Sie Command (&#8984;), und wo es Alt schreibt, Option
(&#8997;):</p>
<ul>
<li>Strg+S ist Command-S, und Strg+Mausrad ist Command mit dem Mausrad.</li>
<li>Strg+Klick ist Command-Klick, und Alt+Klick ist Option-Klick.</li>
</ul>
<p>Die Menüs, die QuickInfos und die Tabelle <a href="#shortcuts">Tastenkombinationen</a> dieses
Handbuchs zeigen die Tasten des Mac. Info, Einstellungen und <b>Beenden</b> befinden sich im Menü KanzonasPDF, links
von Datei.</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasten</th><th>Befehl</th></tr>
<tr><td>Command-K</td><td>Einstellungen</td></tr>
<tr><td>Command-Q</td><td>Beenden: schließt alle Fenster und fragt nach nicht gespeicherten Änderungen</td></tr>
<tr><td>Command-Option-F</td><td>Text ersetzen (Command-H blendet auf einem Mac die App aus)</td></tr>
</table>
<p>Für die Funktionstasten (F1 dieses Handbuch, F2 CAD-Modus, F11 Vollbild, F12 Nachtmodus...) halten Sie auf den meisten Mac-Tastaturen
fn gedrückt. Wenn macOS eine Taste selbst verwendet, ändern Sie sie unter <b>Ansicht &gt; Tastenkombinationen...</b>
oder unter Systemeinstellungen &gt; Tastatur.</p>
<p>Die Löschtaste (&#9003;) löscht das Ausgewählte.</p>
<h3 id="macos-4">Aktualisieren</h3>
<p class="where">Hilfe &gt; Nach Updates suchen...</p>
<ol>
<li>Wenn KanzonasPDF Ihnen eine neue Version meldet, klicken Sie auf <b>Herunterladen</b>: Die Versionsseite
öffnet sich.</li>
<li>Laden Sie die neue Image-Datei herunter.</li>
<li>Ziehen Sie KanzonasPDF auf Programme und wählen Sie Ersetzen.</li>
</ol>
<p>Auf einem Mac ersetzt KanzonasPDF sich nicht selbst. Ihre Einstellungen bleiben erhalten. Wenn macOS die neue
Version anhält, erlauben Sie sie erneut mit Dennoch öffnen (siehe <a href="#macos-1">Beim ersten
Öffnen</a>).</p>
<p class="tip">Ab und zu hat eine Version keinen Mac-Download (GitHub hatte keinen freien Mac, um sie zu erstellen).
KanzonasPDF auf einem Mac meldet nur Versionen, die einen haben, und wartet daher auf die nächste.</p>
<h3 id="macos-5">Ihre Dateien</h3>
<ul>
<li>Einstellungen: ~/Library/Preferences/com.kanzonaspdf.KanzonasPDF.plist</li>
<li>Unterschriften, Stempelbilder, Ihr Zertifikat und Sicherungen: ~/Library/Application
Support/KanzonasPDF/KanzonasPDF</li>
</ul>
<p>Einstellungen &gt; Allgemein zeigt beides an.</p>
<h3 id="macos-6">Schriftarten</h3>
<p>Text bearbeiten verwendet die Schriftarten in /System/Library/Fonts, /Library/Fonts und Ihrem eigenen
~/Library/Fonts.</p>
<ul>
<li>TrueType- und OpenType-Schriftarten sowie TrueType-Sammlungen (.ttc: die erste Schriftart in der Datei) werden
eingebettet.</li>
<li>Andere Arten (.dfont, Type 1) nicht; stattdessen wird Helvetica verwendet.</li>
</ul>
<h3 id="macos-7">Unterschiede zu Windows</h3>
<ul>
<li>Die erste Auswahl unter Ansicht &gt; Design ist <b>Wie System</b> (das helle oder dunkle Erscheinungsbild
des Mac).</li>
<li>Digitales Signieren verwendet Ihr persönliches Zertifikat oder eine .pfx/.p12-Datei (es gibt keinen Windows-Zertifikatspeicher, und der macOS-Schlüsselbund wird nicht verwendet).</li>
<li>Die Menüleiste ist immer oben am Bildschirm, daher wird Ansicht &gt; Menüleiste anzeigen nicht
angeboten.</li>
<li>Es gibt keine portable Version.</li>
</ul>
<h3 id="macos-8">Entfernen</h3>
<p>Ziehen Sie KanzonasPDF aus Programme in den Papierkorb. Um auch Ihre Einstellungen und Dateien zu entfernen,
löschen Sie die beiden Orte unter <a href="#macos-5">Ihre Dateien</a>.</p>


<h2 id="shortcuts">Tastenkombinationen</h2>
<p class="intro">Die Tasten der wichtigsten Befehle und Werkzeuge und was die Maus mit gedrückter Taste tut. Auf
einem Mac zeigt die Tabelle die Tasten des Mac.</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tasten</th><th>Befehl</th></tr>
<tr><td>V / H</td><td>Auswählen / Hand</td></tr>
<tr><td>Leertaste (gedrückt halten) und ziehen</td><td>Seite verschieben, mit jedem Werkzeug</td></tr>
<tr><td>Strg+E</td><td>Text bearbeiten (Klick: Absatz auswählen; Doppelklick: ihn bearbeiten; Alt+Doppelklick: eine Zeile; Klick auf eine leere Stelle: neuer Text)</td></tr>
<tr><td>Strg+B / Strg+I / Strg+U (beim Bearbeiten von Text)</td><td>Markierte Wörter fett / kursiv / unterstrichen</td></tr>
<tr><td>Strg+] / Strg+[ (beim Bearbeiten von Text)</td><td>Größerer / kleinerer Text (die markierten Wörter, jeweils um einen Punkt)</td></tr>
<tr><td>Strg+B (nicht beim Bearbeiten von Text)</td><td>Lesezeichen an aktueller Ansicht hinzufügen</td></tr>
<tr><td>Strg+P</td><td>Drucken (mit Vorschau)</td></tr>
<tr><td>Strg+N</td><td>Neues PDF (leere Seite)</td></tr>
<tr><td>Strg+O / Strg+S / Strg+Umschalt+S</td><td>Öffnen / Speichern / Speichern unter</td></tr>
<tr><td>Strg+W (oder Strg+F4)</td><td>Registerkarte schließen (fragt vorher, wenn sie nicht gespeicherte Änderungen hat)</td></tr>
<tr><td>Strg+K</td><td>Einstellungen</td></tr>
<tr><td>Strg+;</td><td>Datum (das heutige Datum dort, wo Sie klicken)</td></tr>
<tr><td>Umschalt+O</td><td>Objekte bearbeiten (die eigenen Bilder und Formen der Seite)</td></tr>
<tr><td>Strg+Umschalt+H / U / X</td><td>Hervorheben / Unterstreichen / Durchstreichen</td></tr>
<tr><td>C / N / T / K</td><td>Kommentar / Notiz / Textfeld / Legendenfeld</td></tr>
<tr><td>B</td><td>Nummerierter Punkt</td></tr>
<tr><td>R / E / O / D / Y</td><td>Rechteck / Ellipse / Kreis / Wolke / Polygon</td></tr>
<tr><td>L / A / Umschalt+L / P</td><td>Linie / Pfeil / Polylinie / Stift</td></tr>
<tr><td>M / X</td><td>Stempel / Radierer</td></tr>
<tr><td>G / I</td><td>Unterschreiben / Initialen</td></tr>
<tr><td>Umschalt+M / Umschalt+A / Umschalt+C</td><td>Länge / Fläche / Zählung</td></tr>
<tr><td>Umschalt+D</td><td>Bemaßung</td></tr>
<tr><td>Umschalt+R</td><td>Schwärzen</td></tr>
<tr><td>Umschalt+E</td><td>Inhalt löschen</td></tr>
<tr><td>Umschalt+P</td><td>Bereich aufnehmen</td></tr>
<tr><td>Strg+Mausrad</td><td>Um den Mauszeiger zoomen (im CAD-Mausmodus nach oben und unten blättern)</td></tr>
<tr><td>Umschalt+Mausrad</td><td>Nach links und rechts blättern</td></tr>
<tr><td>Alt+Mausrad</td><td>Eine Unterschrift, Initialen oder einen Stempel vor dem Platzieren vergrößern oder verkleinern</td></tr>
<tr><td>Umschalt (beim Zeichnen)</td><td>Linien in 45&deg;-Schritten, Quadrate und Kreise</td></tr>
<tr><td>Umschalt+Klick (Zeichenwerkzeug)</td><td>Eine neue Markierung über einer vorhandenen beginnen</td></tr>
<tr><td>Strg+Klick, Strg+Ziehen</td><td>Mehrere Markierungen auswählen</td></tr>
<tr><td>Strg+Klick auf einen Link (jedes Werkzeug, jeder Mausmodus)</td><td>Den Link öffnen, auch bei einer Markierung, die zum Link gemacht wurde (mit dem Werkzeug Hand ein einfacher Klick)</td></tr>
<tr><td>Strg+Mittelklick auf einen Link</td><td>Sein Ziel in einer neuen Registerkarte (nur Ansicht) oder in der geteilten Ansicht (mit dem Werkzeug Hand ein einfacher Mittelklick)</td></tr>
<tr><td>Esc</td><td>Auswahl aufheben / Werkzeug ablegen (zurück zum Werkzeug des Mausmodus: Hand, Auswählen oder im CAD-Modus Objekte bearbeiten) / einen CAD-Befehl oder einen begonnenen Auswahlrahmen abbrechen</td></tr>
<tr><td>Entf</td><td>Das Ausgewählte löschen: Markierungen und im CAD-Modus auch die Objekte der Zeichnung</td></tr>
<tr><td>Strg+Z / Strg+Umschalt+Z</td><td>Rückgängig / Wiederholen</td></tr>
<tr><td>Strg+C / Strg+X / Strg+V</td><td>Kopieren / Ausschneiden / Einfügen (Text, Markierungen, Bilder, Seiten; mit Objekte bearbeiten die eigenen Bilder, Formen und Texte der Seite, auf jede Seite und in jedes Dokument)</td></tr>
<tr><td>Strg+A</td><td>Gesamten Text der Seite auswählen (in der Seitenliste alle Seiten)</td></tr>
<tr><td>Strg+D</td><td>Ausgewählte Markierungen duplizieren (mit Objekte bearbeiten den ausgewählten Text, die Bilder und Formen; in der Seitenliste Seiten)</td></tr>
<tr><td>Entf (in der Seitenliste)</td><td>Die ausgewählten Seiten löschen</td></tr>
<tr><td>Strg+L</td><td>Auswahl sperren (die ausgewählten Markierungen)</td></tr>
<tr><td>Strg+G / Strg+Umschalt+G</td><td>Gruppieren / Gruppierung aufheben für die ausgewählten Markierungen oder die ausgewählten Linien, Formen und Bilder der Seite</td></tr>
<tr><td>Strg+Umschalt+] / Strg+] / Strg+[ / Strg+Umschalt+[</td><td>In den Vordergrund / Eine Ebene nach vorne / Eine Ebene nach hinten / In den Hintergrund</td></tr>
<tr><td>Links / Rechts, Bild auf / Bild ab</td><td>Vorherige / nächste Seite</td></tr>
<tr><td>Pos1 / Ende</td><td>Erste / letzte Seite</td></tr>
<tr><td>Strg+Alt+G</td><td>Gehe zu Seite (das Seitenfeld)</td></tr>
<tr><td>Tab / Umschalt+Tab</td><td>Nächstes / vorheriges Formularfeld (Leertaste oder Enter füllt es aus)</td></tr>
<tr><td>Pfeiltasten (etwas ausgewählt)</td><td>Um 1 pt verschieben; mit Umschalt 10 pt; mit Strg 0.1 pt</td></tr>
<tr><td>Strg+Umschalt+Plus / Minus</td><td>Seite nach rechts / links drehen</td></tr>
<tr><td>Strg+Umschalt+Hoch / Runter</td><td>Seite nach oben / unten verschieben</td></tr>
<tr><td>Strg+Plus (oder Strg+=) / Strg+Minus</td><td>Vergrößern / Verkleinern</td></tr>
<tr><td>Strg+2 / Strg+0 / Strg+3 / Strg+1</td><td>Seitenbreite / Ganze Seite / An Inhalt anpassen / Originalgröße</td></tr>
<tr><td>Strg+F, Enter / F3, Umschalt+Enter / Umschalt+F3</td><td>Suchen, nächster Treffer, vorheriger Treffer</td></tr>
<tr><td>Strg+H</td><td>Text ersetzen</td></tr>
<tr><td>Strg+Umschalt+N</td><td>Registerkarte in neues Fenster verschieben</td></tr>
<tr><td>Strg+Tab / Strg+Umschalt+Tab</td><td>Nächste Registerkarte / Vorherige Registerkarte</td></tr>
<tr><td>Alt+Runter / Alt+Hoch</td><td>Nächster / vorheriger Kommentar</td></tr>
<tr><td>Alt+Links / Alt+Rechts</td><td>Zurück / Vorwärts (wo Sie vor einem Sprung waren)</td></tr>
<tr><td>F1</td><td>Dieses Handbuch</td></tr>
<tr><td>Strg+Umschalt+P</td><td>Befehlspalette</td></tr>
<tr><td>Strg+F1</td><td>Menüband reduzieren / wieder erweitern</td></tr>
<tr><td>Strg+Umschalt+M</td><td>Menüleiste anzeigen ein / aus (Menüband-Layout)</td></tr>
<tr><td>F2</td><td>Maus: CAD ein / aus (aus kehrt zu Standard oder Hand zurück, je nachdem, was Sie hatten)</td></tr>
<tr><td>Buchstaben, Enter (CAD-Modus)</td><td>Einen Befehl in die Befehlszeile eingeben (M Verschieben, CO Kopieren, RO Drehen...); Enter führt ihn aus und wiederholt in einer leeren Zeile den letzten. Werkzeug-Tastenkürzel mit einem Buchstaben gelten im CAD-Modus nicht (die mit Umschalt+Buchstabe schon), es sei denn, Einstellungen &gt; Maus schaltet die Eingabe in die Befehlszeile aus.</td></tr>
<tr><td>F12</td><td>Nachtmodus (weiße Linien auf Schwarz) ein / aus</td></tr>
<tr><td>Strg+R</td><td>Lineale ein / aus</td></tr>
<tr><td>F11 (oder Strg+Umschalt+L) / F5</td><td>Vollbild (Esc beendet es) / Präsentation</td></tr>
<tr><td>B / W / L (Präsentation)</td><td>Schwarzer Bildschirm / weißer Bildschirm / Laserpointer</td></tr>
<tr><td>Strg+Mausrad / Strg+Plus / Strg+Minus / Strg+0 (Präsentation)</td><td>Dort zoomen, wo der Mauszeiger ist / vergrößern / verkleinern / Seite einpassen</td></tr>
<tr><td>Alt+Links / Alt+Rechts (Präsentation)</td><td>Zurück zu der Seite, die ein Link verlassen hat / wieder vorwärts</td></tr>
<tr><td>Strg+5 / Strg+6 / Strg+7 / Strg+8</td><td>Einzelne Seite / Fortlaufend / Zwei Seiten / Zwei Seiten fortlaufend</td></tr>
<tr><td>Strg+4</td><td>Leseansicht (der Text der Seite neu umbrochen)</td></tr>
<tr><td>Strg+Umschalt+V / Strg+Umschalt+B</td><td>Diese Seite / das ganze Dokument vorlesen</td></tr>
<tr><td>Strg+Umschalt+C / Strg+Umschalt+E</td><td>Vorlesen anhalten oder fortsetzen / beenden</td></tr>
<tr><td>Strg+Umschalt+A</td><td>Automatischer Bildlauf (Hoch / Runter: langsamer / schneller)</td></tr>
<tr><td>Mausrad gedrückt halten + ziehen</td><td>Verschieben (jedes Werkzeug)</td></tr>
<tr><td>Alt (beim Zeichnen oder Ziehen)</td><td>Nicht fangen</td></tr>
<tr><td>Umschalt oder Strg (beim Klicken eines Punkts eines CAD-Befehls)</td><td>Waagerecht oder senkrecht vom vorherigen Punkt aus</td></tr>
<tr><td>F4 / F6 / F7 / F8 / F9 / F10</td><td>Seitenminiaturen / Eigenschaftenbereich / Markierungsliste / Werkzeugkasten / Lesezeichen / Geteilte Ansicht</td></tr>
</table>
<p>Unter Windows und Linux ist Wiederholen auch Strg+Y, und Alt+F4 ist <b>Datei &gt; Beenden</b>.</p>
<h3 id="shortcuts-change">Tastenkombinationen ändern</h3>
<p class="where">Ansicht &gt; Tastenkombinationen...; Registerkarte Ansicht &gt; Hilfe &gt; Tastenkürzel</p>
<ol>
<li>Öffnen Sie <b>Ansicht &gt; Tastenkombinationen...</b>. Geben Sie in <b>Filtern</b> etwas ein, um einen Befehl zu finden.</li>
<li>Klicken Sie auf die Tastenkombination des Befehls und drücken Sie die neue Tastenkombination. Rücktaste löscht sie.</li>
<li>Klicken Sie auf <b>OK</b>. Die Änderungen gelten in allen Fenstern.</li>
</ol>
<ul>
<li>Eine Taste kann nur von einem Befehl verwendet werden: Teilen sich zwei Befehle eine, wird nichts geändert, bis
Sie das beheben.</li>
<li>Eine Taste, die Sie selbst einem Befehl zugewiesen haben, bleibt Ihre: Ein neuer Standard, den eine spätere Version
einem anderen Befehl gibt, nimmt sie ihm nicht weg. Dieser Befehl zeigt dann keine Tastenkombination; Alle auf Standard zurücksetzen
gibt sie ihm zurück.</li>
<li><b>Alle auf Standard zurücksetzen</b> stellt die integrierten Tastenkombinationen sofort wieder her.</li>
</ul>
<p class="tip">Strg+Umschalt+Plus und Strg+Umschalt+Minus drehen immer die Seite, unabhängig davon, was hier
eingestellt ist.</p>
"""
