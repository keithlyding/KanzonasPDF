# Release notes

Short, plain-language notes for each version. KanzonasPDF's update box shows the notes of every
version newer than the one you have, so you see everything that changed since your version.
The full details are in [CHANGELOG.md](CHANGELOG.md).

Every version gets a section `## <version>` (a few lines under **New** and **Fixed**), and its
Spanish translation under `## <version> (es)`. The Windows build fails without them. An Italian
translation under `## <version> (it)` is shown to Italian users (since 1.13), a Simplified
Chinese one under `(zh_CN)` to Chinese users (since 1.18), and German and French ones under
`(de)` and `(fr)` to German and French users (since 1.22); without one they see the English.

## 1.25.1

**Fixed**
- Security update: Pillow, a picture library that some export, OCR and signing features use, is now version 13.1.0, which fixes known security problems in reading pictures.

## 1.25.1 (es)

**Corregido**
- Actualización de seguridad: Pillow, una biblioteca de imágenes que usan algunas funciones de exportación, OCR y firma, pasa a la versión 13.1.0, que corrige problemas de seguridad conocidos al leer imágenes.

## 1.25.1 (it)

**Corretto**
- Aggiornamento di sicurezza: Pillow, una libreria di immagini usata da alcune funzioni di esportazione, OCR e firma, passa alla versione 13.1.0, che corregge problemi di sicurezza noti nella lettura delle immagini.

## 1.25.1 (zh_CN)

**修复**
- 安全更新：部分导出、OCR 和签名功能使用的图像库 Pillow 已更新到 13.1.0 版，修复了读取图片时的已知安全问题。

## 1.25.1 (de)

**Behoben**
- Sicherheitsupdate: Pillow, eine Bildbibliothek, die einige Export-, OCR- und Signaturfunktionen verwenden, ist jetzt Version 13.1.0, die bekannte Sicherheitsprobleme beim Lesen von Bildern behebt.

## 1.25.1 (fr)

**Corrections**
- Mise à jour de sécurité : Pillow, une bibliothèque d'images utilisée par certaines fonctions d'exportation, d'OCR et de signature, passe à la version 13.1.0, qui corrige des problèmes de sécurité connus dans la lecture des images.

## 1.25

**New**
- A .deb package for Debian, Ubuntu and Linux Mint: install it with `sudo apt install ./kanzonaspdf_1.25_amd64.deb` and KanzonasPDF is in the applications menu. Update now installs new versions (your computer asks for your password). The AppImage stays as it was.

**Fixed**
- The Linux help said the AppImage needs libfuse2. It doesn't: it needs FUSE 3, which most desktops have.
- On Debian 13 and other new Linux systems, KanzonasPDF now has the desktop's GTK look and file dialogs again (a library the program carried was older than the system's GLib needed).

## 1.25 (es)

**Novedades**
- Un paquete .deb para Debian, Ubuntu y Linux Mint: instálelo con `sudo apt install ./kanzonaspdf_1.25_amd64.deb` y KanzonasPDF queda en el menú de aplicaciones. Actualizar ahora instala las nuevas versiones (su equipo le pide su contraseña). La AppImage sigue como estaba.

**Corregido**
- La ayuda de Linux decía que la AppImage necesita libfuse2. No lo necesita: necesita FUSE 3, que tienen la mayoría de los escritorios.
- En Debian 13 y otros sistemas Linux recientes, KanzonasPDF vuelve a tener el aspecto GTK del escritorio y sus diálogos de archivos (una biblioteca incluida en el programa era más antigua de lo que necesita la GLib del sistema).

## 1.25 (it)

**Novità**
- Un pacchetto .deb per Debian, Ubuntu e Linux Mint: installalo con `sudo apt install ./kanzonaspdf_1.25_amd64.deb` e KanzonasPDF è nel menu delle applicazioni. Aggiorna ora installa le nuove versioni (il computer ti chiede la password). L'AppImage resta com'era.

**Corretto**
- La guida di Linux diceva che l'AppImage richiede libfuse2. Non è così: richiede FUSE 3, presente nella maggior parte dei desktop.
- Su Debian 13 e altri sistemi Linux recenti, KanzonasPDF ha di nuovo l'aspetto GTK del desktop e i suoi dialoghi dei file (una libreria inclusa nel programma era più vecchia di quanto richiede la GLib del sistema).

## 1.25 (zh_CN)

**新功能**
- 新增适用于 Debian、Ubuntu 和 Linux Mint 的 .deb 软件包：用 `sudo apt install ./kanzonaspdf_1.25_amd64.deb` 安装后，KanzonasPDF 会出现在应用程序菜单中。“立即更新”会安装新版本（计算机会要求输入您的密码）。AppImage 保持不变。

**修复**
- Linux 帮助曾说 AppImage 需要 libfuse2。其实不需要：它需要大多数桌面都已有的 FUSE 3。
- 在 Debian 13 等较新的 Linux 系统上，KanzonasPDF 重新使用桌面的 GTK 外观和文件对话框（程序自带的一个库比系统 GLib 所需的版本旧）。

## 1.25 (de)

**Neu**
- Ein .deb-Paket für Debian, Ubuntu und Linux Mint: Installieren Sie es mit `sudo apt install ./kanzonaspdf_1.25_amd64.deb`, und KanzonasPDF ist im Anwendungsmenü. Jetzt aktualisieren installiert neue Versionen (Ihr Computer fragt nach Ihrem Passwort). Das AppImage bleibt, wie es war.

**Behoben**
- Die Linux-Hilfe sagte, das AppImage brauche libfuse2. Das stimmt nicht: Es braucht FUSE 3, das die meisten Desktops haben.
- Unter Debian 13 und anderen neuen Linux-Systemen hat KanzonasPDF wieder das GTK-Aussehen des Desktops und dessen Dateidialoge (eine mitgelieferte Bibliothek war älter, als die GLib des Systems sie braucht).

## 1.25 (fr)

**Nouveautés**
- Un paquet .deb pour Debian, Ubuntu et Linux Mint : installez-le avec `sudo apt install ./kanzonaspdf_1.25_amd64.deb` et KanzonasPDF est dans le menu des applications. Mettre à jour maintenant installe les nouvelles versions (votre ordinateur vous demande votre mot de passe). L'AppImage reste telle quelle.

**Corrections**
- L'aide Linux disait que l'AppImage a besoin de libfuse2. Ce n'est pas le cas : elle a besoin de FUSE 3, présent sur la plupart des bureaux.
- Sous Debian 13 et d'autres systèmes Linux récents, KanzonasPDF retrouve l'apparence GTK du bureau et ses boîtes de dialogue de fichiers (une bibliothèque fournie avec le programme était plus ancienne que ce qu'exige la GLib du système).

## 1.24.2

**New**
- Print can print at a custom scale: choose Custom scale under Size and type a percentage, such as 100%, 99.5% or 101%. The page prints at exactly that size, never fitted, so drawings and templates keep their scale. (Thanks to @Stab-Rabbit-coding for asking, #253.)

## 1.24.2 (es)

**Novedades**
- Imprimir puede imprimir a una escala personalizada: elija Escala personalizada en Tamaño y escriba un porcentaje, como 100%, 99,5% o 101%. La página se imprime exactamente a ese tamaño, nunca ajustada, de modo que los planos y las plantillas conservan su escala. (Gracias a @Stab-Rabbit-coding por pedirlo, #253.)

## 1.24.2 (it)

**Novità**
- Stampa può stampare a una scala personalizzata: scegli Scala personalizzata in Dimensioni e scrivi una percentuale, come 100%, 99,5% o 101%. La pagina viene stampata esattamente a quella dimensione, mai adattata, così disegni e modelli mantengono la loro scala. (Grazie a @Stab-Rabbit-coding per la richiesta, #253.)

## 1.24.2 (zh_CN)

**新功能**
- 打印可以按自定义比例打印：在“大小”中选择“自定义比例”并输入百分比，例如 100%、99.5% 或 101%。页面严格按该大小打印，从不缩放，因此图纸和模板保持其比例。（感谢 @Stab-Rabbit-coding 提出，#253。）

## 1.24.2 (de)

**Neu**
- Drucken kann mit einem benutzerdefinierten Maßstab drucken: Wählen Sie unter Größe Benutzerdefinierter Maßstab und geben Sie einen Prozentwert ein, etwa 100%, 99,5% oder 101%. Die Seite wird genau in dieser Größe gedruckt, nie angepasst, sodass Zeichnungen und Vorlagen maßstabsgetreu bleiben. (Danke an @Stab-Rabbit-coding für die Anregung, #253.)

## 1.24.2 (fr)

**Nouveautés**
- Imprimer peut imprimer à une échelle personnalisée : choisissez Échelle personnalisée sous Taille et saisissez un pourcentage, comme 100 %, 99,5 % ou 101 %. La page s'imprime exactement à cette taille, jamais ajustée, pour que les plans et les gabarits gardent leur échelle. (Merci à @Stab-Rabbit-coding pour la demande, #253.)

## 1.24.1

**New**
- Document > Flatten... can flatten form fields only: what was typed, ticked or picked becomes part of the page, and comments and markups stay editable. On the current page only, the other pages' fields stay fillable.

**Fixed**
- The user manual's Flatten section now says that Flatten also flattens form fields, and what each choice does.

## 1.24.1 (es)

**Novedades**
- Documento > Acoplar... puede acoplar solo los campos de formulario: lo escrito, marcado o elegido pasa a formar parte de la página, y los comentarios y las marcas siguen siendo editables. Con solo la página actual, los campos de las demás páginas se pueden seguir rellenando.

**Corregido**
- La sección Acoplar del manual de usuario ahora dice que Acoplar también acopla los campos de formulario, y qué hace cada opción.

## 1.24.1 (it)

**Novità**
- Documento > Appiattisci... può appiattire solo i campi modulo: ciò che è stato scritto, spuntato o scelto diventa parte della pagina, e commenti e annotazioni restano modificabili. Con solo la pagina corrente, i campi delle altre pagine restano compilabili.

**Corretto**
- La sezione Appiattisci del manuale utente ora dice che Appiattisci appiattisce anche i campi modulo, e cosa fa ogni scelta.

## 1.24.1 (zh_CN)

**新功能**
- “文档 > 拼合...”可以仅拼合表单域：输入、勾选或选择的内容成为页面的一部分，注释和标注仍可编辑。选择仅当前页面时，其他页面上的表单域仍可填写。

**修复**
- 用户手册的“拼合”部分现在说明“拼合”也会拼合表单域，以及每个选项的作用。

## 1.24.1 (de)

**Neu**
- Dokument > Reduzieren... kann nur die Formularfelder reduzieren: Was eingegeben, angekreuzt oder ausgewählt wurde, wird Teil der Seite, Kommentare und Markierungen bleiben bearbeitbar. Mit nur der aktuellen Seite bleiben die Felder der anderen Seiten ausfüllbar.

**Behoben**
- Der Abschnitt Reduzieren im Benutzerhandbuch sagt jetzt, dass Reduzieren auch Formularfelder reduziert, und was jede Wahl bewirkt.

## 1.24.1 (fr)

**Nouveautés**
- Document > Aplatir... peut n'aplatir que les champs de formulaire : ce qui a été saisi, coché ou choisi fait partie de la page, et les commentaires et les annotations restent modifiables. Avec la page actuelle seulement, les champs des autres pages restent remplissables.

**Corrections**
- La section Aplatir du manuel utilisateur dit maintenant qu'Aplatir aplatit aussi les champs de formulaire, et ce que fait chaque choix.

## 1.24

**New**
- File > Document properties... has a Fill in button: it suggests a title from the first page, your name as author and what kind of document it is (invoice, receipt, business card, drawing...) as a keyword. Empty boxes and junk such as "Untitled" get the suggestion; your own values stay, with the suggestion a click away.
- Batch processing's Set document properties step can fill in only what's missing, use the same suggestions, and show every change in a list before saving, so you tick what to keep. Add a folder with its subfolders to do a whole set of PDFs.

## 1.24 (es)

**Novedades**
- Archivo > Propiedades del documento... tiene un botón Completar: sugiere un título a partir de la primera página, su nombre como autor y el tipo de documento (factura, recibo, tarjeta de visita, plano...) como palabra clave. Los cuadros vacíos y los valores sin sentido como "Untitled" reciben la sugerencia; sus propios valores se conservan, con la sugerencia a un clic.
- El paso Establecer propiedades del documento de Procesamiento por lotes puede completar solo lo que falta, usar las mismas sugerencias y mostrar todos los cambios en una lista antes de guardar, para que marque cuáles conservar. Añada una carpeta con sus subcarpetas para procesar todo un conjunto de PDF.

## 1.24 (it)

**Novità**
- File > Proprietà del documento... ha un pulsante Compila: suggerisce un titolo dalla prima pagina, il tuo nome come autore e il tipo di documento (fattura, ricevuta, biglietto da visita, disegno...) come parola chiave. Le caselle vuote e i valori inutili come "Untitled" ricevono il suggerimento; i tuoi valori restano, con il suggerimento a un clic.
- Il passo Imposta proprietà documento di Elaborazione batch può compilare solo ciò che manca, usare gli stessi suggerimenti e mostrare tutte le modifiche in un elenco prima di salvare, così spunti quelle da tenere. Aggiungi una cartella con le sue sottocartelle per elaborare un intero gruppo di PDF.

## 1.24 (zh_CN)

**新功能**
- “文件 > 文档属性...”新增“自动填写”按钮：根据第一页建议标题，以您的姓名作为作者，并将文档类型（发票、收据、名片、图纸等）作为关键词。空白的框和“Untitled”这类无意义值会填入建议；您自己的值会保留，建议只需点击即可采用。
- 批处理的“设置文档属性”步骤可以只填写缺失的内容，使用同样的建议，并在保存前列出所有更改，由您勾选要保留的。添加文件夹并包含子文件夹，即可处理一整批 PDF。

## 1.24 (de)

**Neu**
- Datei > Dokumenteigenschaften... hat eine Schaltfläche Ausfüllen: Sie schlägt einen Titel von der ersten Seite, Ihren Namen als Autor und die Art des Dokuments (Rechnung, Quittung, Visitenkarte, Zeichnung...) als Stichwort vor. Leere Felder und nichtssagende Werte wie "Untitled" erhalten den Vorschlag; Ihre eigenen Werte bleiben, mit dem Vorschlag einen Klick entfernt.
- Der Schritt Dokumenteigenschaften festlegen der Stapelverarbeitung kann nur Fehlendes ausfüllen, dieselben Vorschläge verwenden und vor dem Speichern alle Änderungen in einer Liste zeigen, in der Sie anhaken, was bleiben soll. Fügen Sie einen Ordner samt Unterordnern hinzu, um eine ganze Reihe von PDFs zu bearbeiten.

## 1.24 (fr)

**Nouveautés**
- Fichier > Propriétés du document... a un bouton Remplir : il suggère un titre tiré de la première page, votre nom comme auteur et le type de document (facture, reçu, carte de visite, plan...) comme mot-clé. Les cases vides et les valeurs vides de sens comme « Untitled » reçoivent la suggestion ; vos propres valeurs restent, avec la suggestion à un clic.
- L'étape Définir les propriétés du document du Traitement par lots peut ne remplir que ce qui manque, utiliser les mêmes suggestions et afficher toutes les modifications dans une liste avant d'enregistrer, pour que vous cochiez celles à garder. Ajoutez un dossier avec ses sous-dossiers pour traiter tout un ensemble de PDF.

## 1.23.13

**Fixed**
- Recognize text (OCR) now reads accented letters: ñ, ç, ê, œ, ö, ß, ø, å and the letters of Polish, Czech and Hungarian. Before, Spanish, French, German and other scans lost them (Muñoz came out as Munoz), so Find missed those words.

## 1.23.13 (es)

**Corregido**
- Reconocer texto (OCR) ahora lee las letras con acentos: ñ, ç, ê, œ, ö, ß, ø, å y las del polaco, el checo y el húngaro. Antes, los escaneos en español, francés, alemán y otros idiomas las perdían (Muñoz salía como Munoz), así que Buscar no encontraba esas palabras.

## 1.23.13 (it)

**Corretto**
- Riconosci testo (OCR) ora legge le lettere accentate: ñ, ç, ê, œ, ö, ß, ø, å e le lettere del polacco, del ceco e dell'ungherese. Prima le scansioni in spagnolo, francese, tedesco e altre lingue le perdevano (Muñoz diventava Munoz), quindi Trova non trovava quelle parole.

## 1.23.13 (zh_CN)

**修复**
- 识别文本（OCR）现在能识别带重音的字母：ñ、ç、ê、œ、ö、ß、ø、å，以及波兰语、捷克语和匈牙利语的字母。以前，西班牙语、法语、德语等扫描件会丢失这些字母（Muñoz 变成 Munoz），因此“查找”找不到这些词。

## 1.23.13 (de)

**Behoben**
- Text erkennen (OCR) liest jetzt Buchstaben mit Akzenten: ñ, ç, ê, œ, ö, ß, ø, å und die Buchstaben des Polnischen, Tschechischen und Ungarischen. Bisher gingen sie in spanischen, französischen, deutschen und anderen Scans verloren (aus Muñoz wurde Munoz), sodass Suchen diese Wörter nicht fand.

## 1.23.13 (fr)

**Corrections**
- Reconnaître le texte (OCR) lit désormais les lettres accentuées : ñ, ç, ê, œ, ö, ß, ø, å et les lettres du polonais, du tchèque et du hongrois. Auparavant, les numérisations en espagnol, en français, en allemand et dans d'autres langues les perdaient (Muñoz devenait Munoz), si bien que Rechercher ne trouvait pas ces mots.

## 1.23.12

**New**
- Sign, Initials and Stamp: hold Alt and turn the mouse wheel before you click to make the see-through preview larger or smaller. The bottom bar shows its size, and it stays that size until you close KanzonasPDF.

## 1.23.12 (es)

**Nuevo**
- Firmar, Iniciales y Sello: mantenga Alt y gire la rueda del ratón antes del clic para agrandar o reducir la vista previa semitransparente. La barra inferior muestra su tamaño, y lo conserva hasta que cierre KanzonasPDF.

## 1.23.12 (it)

**Novità**
- Firma, Sigla e Timbro: tieni premuto Alt e gira la rotellina del mouse prima del clic per ingrandire o rimpicciolire l'anteprima semitrasparente. La barra in basso ne mostra la dimensione, che resta tale finché non chiudi KanzonasPDF.

## 1.23.12 (zh_CN)

**新增**
- 签名、姓名缩写和图章：单击之前按住 Alt 并转动鼠标滚轮，可放大或缩小半透明预览。底部栏会显示其大小，在关闭 KanzonasPDF 之前一直保持该大小。

## 1.23.12 (de)

**Neu**
- Unterschrift, Initialen und Stempel: Halten Sie vor dem Klick Alt gedrückt und drehen Sie das Mausrad, um die durchscheinende Vorschau zu vergrößern oder zu verkleinern. Die untere Leiste zeigt ihre Größe, und sie bleibt so, bis Sie KanzonasPDF schließen.

## 1.23.12 (fr)

**Nouveautés**
- Signer, Initiales et Tampon : maintenez Alt et tournez la molette de la souris avant de cliquer pour agrandir ou réduire l'aperçu semi-transparent. La barre du bas indique sa taille, qu'il garde jusqu'à la fermeture de KanzonasPDF.

## 1.23.11

**Fixed**
- Linux with Wayland: the taskbar and the dock show KanzonasPDF's icon instead of a blank one, also before you add KanzonasPDF to the applications menu.

**Thanks** to @cloydcc-dev for reporting it (#247).

## 1.23.11 (es)

**Corregido**
- Linux con Wayland: la barra de tareas y el dock muestran el icono de KanzonasPDF en lugar de uno en blanco, también antes de agregar KanzonasPDF al menú de aplicaciones.

**Gracias** a @cloydcc-dev por informarlo (#247).

## 1.23.11 (it)

**Corretto**
- Linux con Wayland: la barra delle applicazioni e il dock mostrano l'icona di KanzonasPDF invece di una vuota, anche prima di aggiungere KanzonasPDF al menu delle applicazioni.

**Grazie** a @cloydcc-dev per averlo segnalato (#247).

## 1.23.11 (zh_CN)

**修复**
- 使用 Wayland 的 Linux：任务栏和程序坞显示 KanzonasPDF 的图标，而不是空白图标；在将 KanzonasPDF 添加到应用程序菜单之前也是如此。

**感谢** @cloydcc-dev 报告此问题（#247）。

## 1.23.11 (de)

**Behoben**
- Linux mit Wayland: Taskleiste und Dock zeigen das Symbol von KanzonasPDF statt eines leeren, auch bevor Sie KanzonasPDF zum Anwendungsmenü hinzufügen.

**Danke** an @cloydcc-dev für die Meldung (#247).

## 1.23.11 (fr)

**Corrections**
- Linux avec Wayland : la barre des tâches et le dock affichent l'icône de KanzonasPDF au lieu d'une icône vide, même avant d'ajouter KanzonasPDF au menu des applications.

**Merci** à @cloydcc-dev de l'avoir signalé (#247).

## 1.23.10

**New**
- The Date tool shows today's date see-through under the pointer before you click, like a signature, so you can put it exactly where you want it.
- After the first signature in a document, the question about protecting it now has a Just sign button (the default) and Protect with a password..., says that most signed documents don't need protecting, and has Don't ask again.

## 1.23.10 (es)

**Nuevo**
- La herramienta Fecha muestra la fecha de hoy semitransparente bajo el puntero antes de hacer clic, como una firma, para que pueda ponerla justo donde quiere.
- Después de la primera firma de un documento, la pregunta sobre protegerlo tiene ahora un botón Solo firmar (el predeterminado) y Proteger con una contraseña..., dice que la mayoría de los documentos firmados no necesitan protección, y tiene No volver a preguntar.

## 1.23.10 (it)

**Novità**
- Lo strumento Data mostra la data di oggi semitrasparente sotto il puntatore prima del clic, come una firma, così puoi metterla esattamente dove vuoi.
- Dopo la prima firma in un documento, la domanda sulla protezione ha ora un pulsante Solo firma (quello predefinito) e Proteggi con una password..., dice che la maggior parte dei documenti firmati non ha bisogno di protezione, e ha Non chiedere più.

## 1.23.10 (zh_CN)

**新增**
- “日期”工具在单击之前会在指针下方以半透明方式显示今天的日期（与签名相同），方便您把它放在想要的位置。
- 在文档中第一次签名后，询问是否保护文档的对话框现在有“仅签名”按钮（默认）和“用密码保护...”，说明大多数已签名的文档不需要保护，并提供“不再询问”。

## 1.23.10 (de)

**Neu**
- Das Werkzeug Datum zeigt das heutige Datum vor dem Klick halbtransparent unter dem Mauszeiger, wie eine Unterschrift, damit Sie es genau dort platzieren, wo Sie es möchten.
- Nach der ersten Unterschrift in einem Dokument hat die Frage, ob es geschützt werden soll, jetzt die Schaltfläche Nur unterschreiben (die Vorgabe) und Mit Kennwort schützen..., sagt, dass die meisten unterschriebenen Dokumente keinen Schutz brauchen, und bietet Nicht mehr fragen.

## 1.23.10 (fr)

**Nouveautés**
- L'outil Date affiche la date du jour en transparence sous le pointeur avant le clic, comme une signature, pour la placer exactement où vous voulez.
- Après la première signature d'un document, la question sur sa protection propose maintenant Signer seulement (par défaut) et Protéger par mot de passe..., indique que la plupart des documents signés n'ont pas besoin d'être protégés, et offre Ne plus demander.

## 1.23.9

**Fixed**
- Updated PyMuPDF, the PDF engine, to 2.3 (MuPDF 1.28.7), with its fixes.
- Save as PDF/A: a CMYK picture set to be smoothed gets its color profile, so the file passes as PDF/A.

## 1.23.9 (es)

**Corregido**
- Se actualizó PyMuPDF, el motor de PDF, a la versión 2.3 (MuPDF 1.28.7), con sus correcciones.
- Guardar como PDF/A: una imagen CMYK marcada para suavizarse recibe su perfil de color, así el archivo es PDF/A válido.

## 1.23.9 (it)

**Corretto**
- Aggiornato PyMuPDF, il motore PDF, alla versione 2.3 (MuPDF 1.28.7), con le sue correzioni.
- Salva come PDF/A: un'immagine CMYK impostata per essere smussata riceve il suo profilo colore, così il file è un PDF/A valido.

## 1.23.9 (zh_CN)

**修复**
- PDF 引擎 PyMuPDF 已更新到 2.3（MuPDF 1.28.7），包含其修复。
- 另存为 PDF/A：设置为平滑显示的 CMYK 图片会获得其颜色配置文件，文件因此符合 PDF/A。

## 1.23.9 (de)

**Behoben**
- PyMuPDF, die PDF-Engine, auf 2.3 (MuPDF 1.28.7) aktualisiert, mit ihren Korrekturen.
- Als PDF/A speichern: Ein CMYK-Bild, das geglättet werden soll, erhält sein Farbprofil, sodass die Datei als PDF/A gültig ist.

## 1.23.9 (fr)

**Corrections**
- PyMuPDF, le moteur PDF, mis à jour en 2.3 (MuPDF 1.28.7), avec ses corrections.
- Enregistrer au format PDF/A : une image CMJN réglée pour être lissée reçoit son profil de couleur, et le fichier est un PDF/A valide.

## 1.23.8

**Fixed**
- Erase content cuts curves exactly at the edge of the box instead of redrawing them as short straight pieces.
- Erase content keeps hatch patterns around the box on more pages, and says so in the status bar when it can't.
- Saving a smaller file can no longer lose part of a page if an internal safety check fails; the file is saved slightly larger instead.

## 1.23.8 (es)

**Corregido**
- Borrar contenido corta las curvas exactamente en el borde del cuadro en lugar de redibujarlas con tramos rectos cortos.
- Borrar contenido conserva las tramas alrededor del cuadro en más páginas, y lo indica en la barra de estado cuando no puede.
- Guardar un archivo más pequeño ya no puede perder parte de una página si falla una comprobación interna; el archivo se guarda un poco más grande.

## 1.23.8 (it)

**Corretto**
- Cancella area taglia le curve esattamente sul bordo del riquadro invece di ridisegnarle con brevi tratti dritti.
- Cancella area mantiene i retini intorno al riquadro su più pagine, e lo dice nella barra di stato quando non può.
- Salvare un file più piccolo non può più perdere parte di una pagina se un controllo interno fallisce; il file viene salvato un po' più grande.

## 1.23.8 (zh_CN)

**修复**
- 擦除内容会在框的边缘精确切断曲线，而不是用短直线段重新绘制。
- 擦除内容在更多页面上保留框周围的填充图案；无法保留时会在状态栏中说明。
- 保存较小文件时，即使内部安全检查失败也不会再丢失页面的部分内容；文件会保存得稍大一些。

## 1.23.8 (de)

**Behoben**
- Inhalt löschen schneidet Kurven genau am Rand des Rahmens, statt sie aus kurzen geraden Stücken neu zu zeichnen.
- Inhalt löschen erhält Schraffuren um den Rahmen auf mehr Seiten und sagt es in der Statusleiste, wenn es nicht geht.
- Beim Speichern einer kleineren Datei kann kein Teil einer Seite mehr verloren gehen, wenn eine interne Prüfung fehlschlägt; die Datei wird etwas größer gespeichert.

## 1.23.8 (fr)

**Corrections**
- Effacer contenu coupe les courbes exactement au bord du cadre au lieu de les redessiner en petits segments droits.
- Effacer contenu conserve les hachures autour du cadre sur plus de pages, et le signale dans la barre d'état quand il ne peut pas.
- Enregistrer un fichier plus petit ne peut plus perdre une partie d'une page si une vérification interne échoue ; le fichier est enregistré un peu plus gros.

## 1.23.7

**Fixed**
- When GitHub's limit on update checks is reached, the update box says so instead of showing a program error.

## 1.23.7 (es)

**Corregido**
- Cuando se alcanza el límite de GitHub para buscar actualizaciones, el cuadro de actualización lo dice en lugar de mostrar un error del programa.

## 1.23.7 (it)

**Corretto**
- Quando si raggiunge il limite di GitHub per la ricerca di aggiornamenti, la finestra degli aggiornamenti lo dice invece di mostrare un errore del programma.

## 1.23.7 (zh_CN)

**修复**
- 达到 GitHub 检查更新的次数限制时，更新窗口会说明这一点，而不是显示程序错误。

## 1.23.7 (de)

**Behoben**
- Wenn GitHubs Grenze für Update-Prüfungen erreicht ist, sagt das Update-Fenster das, statt einen Programmfehler anzuzeigen.

## 1.23.7 (fr)

**Corrections**
- Quand la limite de GitHub pour la recherche de mises à jour est atteinte, la fenêtre de mise à jour le dit au lieu d'afficher une erreur du programme.

## 1.23.6

**Fixed**
- Edit objects: a line or outline moved onto a shaded or filled area stays in front of it instead of vanishing under it. Filled shapes and pictures keep their place; Bring to front puts them on top.

## 1.23.6 (es)

**Corregido**
- Editar objetos: una línea o un contorno movido sobre una zona sombreada o rellena queda delante de ella en lugar de desaparecer debajo. Las formas rellenas y las imágenes conservan su lugar; Traer al frente las pone encima.

## 1.23.6 (it)

**Corretto**
- Modifica oggetti: una linea o un contorno spostato su un'area ombreggiata o piena resta davanti invece di sparire sotto. Le forme piene e le immagini mantengono il loro posto; Porta in primo piano le mette sopra.

## 1.23.6 (zh_CN)

**修复**
- 编辑对象：移动到底纹或填充区域上的线条或轮廓会显示在其前面，不再被遮住。填充形状和图片保持原位置；使用置于顶层可将其放到最上面。

## 1.23.6 (de)

**Behoben**
- Objekte bearbeiten: Eine Linie oder ein Umriss, auf eine schattierte oder gefüllte Fläche verschoben, bleibt davor, statt darunter zu verschwinden. Gefüllte Formen und Bilder behalten ihren Platz; In den Vordergrund legt sie nach oben.

## 1.23.6 (fr)

**Corrections**
- Modifier les objets : une ligne ou un contour déplacé sur une zone tramée ou remplie reste devant au lieu de disparaître dessous. Les formes remplies et les images gardent leur place ; Mettre au premier plan les met au-dessus.

## 1.23.5

**Fixed**
- Edit objects: a perfectly level or upright line can be moved again (it was refused as off the page).
- Edit objects: a page heading written together with its page number moves in its own font, without the number.
- Edit objects: text moved onto a shaded band or a filled box stays in front of it instead of vanishing under it.
- Edit objects: moving part of a formula no longer rewrites it in other fonts when a sign of the formula sits between its letters.

## 1.23.5 (es)

**Corregido**
- Editar objetos: una línea perfectamente horizontal o vertical se puede mover de nuevo (se rechazaba como fuera de la página).
- Editar objetos: un encabezado de página escrito junto con su número de página se mueve en su propia fuente, sin el número.
- Editar objetos: el texto movido sobre un sombreado o un recuadro relleno queda delante de él en lugar de desaparecer debajo.
- Editar objetos: mover parte de una fórmula ya no la reescribe en otras fuentes cuando un signo de la fórmula está entre sus letras.

## 1.23.5 (it)

**Corretto**
- Modifica oggetti: una linea perfettamente orizzontale o verticale si può di nuovo spostare (veniva rifiutata come fuori dalla pagina).
- Modifica oggetti: un'intestazione di pagina scritta insieme al numero di pagina si sposta nel suo carattere, senza il numero.
- Modifica oggetti: il testo spostato su un'ombreggiatura o un riquadro pieno resta davanti invece di sparire sotto.
- Modifica oggetti: spostare parte di una formula non la riscrive più in altri caratteri quando un segno della formula sta tra le sue lettere.

## 1.23.5 (zh_CN)

**修复**
- 编辑对象：完全水平或垂直的线条又可以移动了（之前会被当作超出页面而拒绝）。
- 编辑对象：与页码写在一起的页眉标题会以其原本的字体移动，页码留在原处。
- 编辑对象：移动到底纹或填充框上的文字会显示在其前面，不再消失在下面。
- 编辑对象：移动公式的一部分时，如果公式中的某个符号位于其字母之间，不再用其他字体重写该公式。

## 1.23.5 (de)

**Behoben**
- Objekte bearbeiten: Eine genau waagerechte oder senkrechte Linie lässt sich wieder verschieben (sie wurde als außerhalb der Seite abgelehnt).
- Objekte bearbeiten: Eine Seitenüberschrift, die zusammen mit ihrer Seitenzahl geschrieben ist, wird in ihrer eigenen Schrift verschoben, ohne die Zahl.
- Objekte bearbeiten: Text, der auf eine Schattierung oder ein gefülltes Feld verschoben wird, bleibt davor, statt darunter zu verschwinden.
- Objekte bearbeiten: Das Verschieben eines Teils einer Formel schreibt sie nicht mehr in anderen Schriften neu, wenn ein Zeichen der Formel zwischen ihren Buchstaben steht.

## 1.23.5 (fr)

**Corrections**
- Modifier les objets : une ligne parfaitement horizontale ou verticale peut de nouveau être déplacée (elle était refusée comme hors de la page).
- Modifier les objets : un titre de page écrit avec son numéro de page se déplace dans sa propre police, sans le numéro.
- Modifier les objets : le texte déplacé sur une trame ou un cadre rempli reste devant au lieu de disparaître dessous.
- Modifier les objets : déplacer une partie d'une formule ne la réécrit plus dans d'autres polices quand un signe de la formule se trouve entre ses lettres.

## 1.23.4

**Fixed**
- With the classic toolbars (View > Ribbon unticked), the Tools bar now has Edit objects, right after Edit text, as the ribbon does.

## 1.23.4 (es)

**Corregido**
- Con las barras de herramientas clásicas (Ver > Cinta desmarcada), la barra Herramientas ahora tiene Editar objetos, justo después de Editar texto, como la cinta.

## 1.23.4 (it)

**Corretto**
- Con le barre degli strumenti classiche (Visualizza > Barra multifunzione deselezionata), la barra Strumenti ora ha Modifica oggetti, subito dopo Modifica testo, come la barra multifunzione.

## 1.23.4 (zh_CN)

**修复**
- 使用经典工具栏时（取消勾选“视图 > 功能区”），“工具”栏现在也有“编辑对象”，紧跟在“编辑文本”之后，与功能区一致。

## 1.23.4 (de)

**Behoben**
- Mit den klassischen Symbolleisten (Ansicht > Menüband abgewählt) hat die Symbolleiste Werkzeuge jetzt Objekte bearbeiten, direkt nach Text bearbeiten, wie das Menüband.

## 1.23.4 (fr)

**Corrections**
- Avec les barres d'outils classiques (Affichage > Ruban décoché), la barre Outils a maintenant Modifier les objets, juste après Modifier le texte, comme le ruban.

## 1.23.3

**New**
- Document tabs leave out ".pdf", so more of each file's name fits. The title bar and the tab's tooltip still show the whole name.

## 1.23.3 (es)

**Nuevo**
- Las pestañas de documentos omiten ".pdf", así que cabe más del nombre de cada archivo. La barra de título y la información sobre herramientas de la pestaña siguen mostrando el nombre entero.

## 1.23.3 (it)

**Novità**
- Le schede dei documenti non mostrano ".pdf", così sta di più del nome di ogni file. La barra del titolo e il suggerimento della scheda mostrano ancora il nome intero.

## 1.23.3 (zh_CN)

**新增**
- 文档标签页不再显示“.pdf”，因此能显示更多文件名。标题栏和标签页的提示仍显示完整名称。

## 1.23.3 (de)

**Neu**
- Dokument-Registerkarten lassen „.pdf“ weg, damit mehr vom Dateinamen passt. Die Titelleiste und der Tooltip der Registerkarte zeigen weiterhin den ganzen Namen.

## 1.23.3 (fr)

**Nouveautés**
- Les onglets des documents n'affichent plus « .pdf », pour qu'il tienne davantage du nom de chaque fichier. La barre de titre et l'info-bulle de l'onglet affichent toujours le nom complet.

## 1.23.2

**Fixed**
- Moving a formula with Edit objects (or in CAD mode) garbled it: its symbols came out in another font and its pieces could run together. The page's text now moves just as the PDF wrote it, in its own fonts, wherever it can (thanks, MrWorldAr).
- Edit objects took an equation and the paragraph under it as one piece of text. Lines now join a paragraph only when they line up with the line above.

## 1.23.2 (es)

**Corregido**
- Mover una fórmula con Editar objetos (o en el modo CAD) la desordenaba: sus símbolos salían en otra fuente y sus partes podían juntarse. El texto de la página ahora se mueve tal como lo escribió el PDF, en sus propias fuentes, siempre que se puede (gracias, MrWorldAr).
- Editar objetos tomaba una ecuación y el párrafo de debajo como un solo texto. Ahora las líneas se unen a un párrafo solo cuando están alineadas con la línea de arriba.

## 1.23.2 (it)

**Corretto**
- Spostare una formula con Modifica oggetti (o in modalità CAD) la scompigliava: i suoi simboli uscivano in un altro carattere e le sue parti potevano unirsi. Il testo della pagina ora si sposta così come l'ha scritto il PDF, nei suoi caratteri, quando possibile (grazie, MrWorldAr).
- Modifica oggetti prendeva un'equazione e il paragrafo sotto come un unico testo. Ora le righe si uniscono a un paragrafo solo quando sono allineate con la riga sopra.

## 1.23.2 (zh_CN)

**修复**
- 用“编辑对象”（或在 CAD 模式下）移动公式时，公式会变乱：其中的符号换成了其他字体，各部分可能挤在一起。现在页面文本在可能的情况下会按 PDF 原本的写法、用其原有字体移动（感谢 MrWorldAr）。
- “编辑对象”曾把公式和其下方的段落当作同一段文本。现在只有与上一行对齐的行才会并入同一段落。

## 1.23.2 (de)

**Behoben**
- Wurde eine Formel mit Objekte bearbeiten (oder im CAD-Modus) verschoben, geriet sie durcheinander: Ihre Symbole erschienen in einer anderen Schrift, und ihre Teile konnten zusammenrutschen. Der Text der Seite wird jetzt, wo möglich, so verschoben, wie das PDF ihn geschrieben hat, in seinen eigenen Schriften (danke, MrWorldAr).
- Objekte bearbeiten nahm eine Gleichung und den Absatz darunter als einen Text. Zeilen gehören jetzt nur dann zu einem Absatz, wenn sie mit der Zeile darüber ausgerichtet sind.

## 1.23.2 (fr)

**Corrections**
- Déplacer une formule avec Modifier les objets (ou en mode CAO) la brouillait : ses symboles sortaient dans une autre police et ses morceaux pouvaient se tasser. Le texte de la page se déplace désormais tel que le PDF l'a écrit, dans ses propres polices, dans la mesure du possible (merci, MrWorldAr).
- Modifier les objets prenait une équation et le paragraphe en dessous pour un seul texte. Les lignes ne rejoignent plus un paragraphe que si elles sont alignées sur la ligne du dessus.

## 1.23.1

**New**
- Document tabs shrink to fit: with more files open than fit at the usual width, every tab gets narrower together to fit the window, and the scroll arrows appear only once they're as narrow as they go.
- Ctrl+G now groups (Group) and Ctrl+Shift+G ungroups (Ungroup), as in PowerPoint, Inkscape and Bluebeam. Go to page moved to Ctrl+Alt+G. A shortcut you changed yourself stays as you set it.

**Fixed**
- F1 (Help > User manual) opened nothing in 1.23 with KanzonasPDF in Spanish, Italian, Chinese, German or French: the translated manuals were left out of the program. They're back.
- On a Mac (and some Linux desktops), Find next's shortcut was the same as Go to page's, so neither worked. Find next is now F3 and Find previous Shift+F3 everywhere.

## 1.23.1 (es)

**Nuevo**
- Las pestañas de documentos se estrechan para caber: con más archivos abiertos de los que caben con el ancho normal, todas las pestañas se estrechan a la vez para caber en la ventana, y las flechas para desplazarse solo aparecen cuando ya no pueden estrecharse más.
- Ctrl+G ahora agrupa y Ctrl+Shift+G desagrupa, como en PowerPoint, Inkscape y Bluebeam. Ir a la página pasó a Ctrl+Alt+G. Un método abreviado que usted cambió se queda como lo dejó.

**Corregido**
- F1 (Ayuda > Manual del usuario) no abría nada en la 1.23 con KanzonasPDF en español, italiano, chino, alemán o francés: los manuales traducidos quedaron fuera del programa. Ya vuelven a estar.
- En Mac (y en algunos escritorios Linux), el método abreviado de Buscar siguiente era el mismo que el de Ir a la página, así que ninguno funcionaba. Buscar siguiente es ahora F3 y Buscar anterior Shift+F3 en todos los sistemas.

## 1.23.1 (it)

**Novità**
- Le schede dei documenti si restringono per starci: con più file aperti di quanti ne stiano alla larghezza normale, tutte le schede si restringono insieme per stare nella finestra, e le frecce per scorrerle compaiono solo quando non possono restringersi di più.
- Ctrl+G ora raggruppa (Raggruppa) e Ctrl+Shift+G separa (Separa), come in PowerPoint, Inkscape e Bluebeam. Vai a pagina è passato a Ctrl+Alt+G. Una scorciatoia che hai cambiato tu resta come l'hai impostata.

**Corretto**
- F1 (Guida > Manuale utente) non apriva nulla nella 1.23 con KanzonasPDF in spagnolo, italiano, cinese, tedesco o francese: i manuali tradotti erano rimasti fuori dal programma. Ora ci sono di nuovo.
- Su Mac (e su alcuni desktop Linux) la scorciatoia di Trova successivo era la stessa di Vai a pagina, quindi nessuna delle due funzionava. Trova successivo ora è F3 e Trova precedente Shift+F3 ovunque.

## 1.23.1 (zh_CN)

**新增**
- 文档标签页会缩小以适应窗口：打开的文件按正常宽度放不下时，所有标签页会一起变窄以适应窗口，只有变到最窄后才会出现滚动箭头。
- Ctrl+G 现在用于编组，Ctrl+Shift+G 用于取消编组，与 PowerPoint、Inkscape 和 Bluebeam 一致。转到页面改为 Ctrl+Alt+G。您自己更改过的快捷键保持不变。

**修复**
- 在 1.23 中，当 KanzonasPDF 使用西班牙语、意大利语、中文、德语或法语时，按 F1（帮助 > 用户手册）没有任何反应：翻译的手册没有被打包进程序。现已恢复。
- 在 Mac（以及部分 Linux 桌面）上，“查找下一个”的快捷键与“转到页面”相同，导致两者都无法使用。现在在所有系统上，“查找下一个”为 F3，“查找上一个”为 Shift+F3。

## 1.23.1 (de)

**Neu**
- Dokument-Registerkarten werden schmaler, damit sie passen: Sind mehr Dateien geöffnet, als in der normalen Breite Platz haben, werden alle Registerkarten gemeinsam schmaler, bis sie ins Fenster passen, und die Pfeile zum Blättern erscheinen erst, wenn sie nicht schmaler werden können.
- Strg+G gruppiert jetzt und Strg+Umschalt+G hebt die Gruppierung auf, wie in PowerPoint, Inkscape und Bluebeam. Gehe zu Seite liegt jetzt auf Strg+Alt+G. Eine Tastenkombination, die Sie selbst geändert haben, bleibt so, wie Sie sie eingestellt haben.

**Behoben**
- F1 (Hilfe > Benutzerhandbuch) öffnete in 1.23 nichts, wenn KanzonasPDF auf Spanisch, Italienisch, Chinesisch, Deutsch oder Französisch eingestellt war: Die übersetzten Handbücher fehlten im Programm. Sie sind wieder da.
- Auf dem Mac (und auf manchen Linux-Desktops) hatte Weitersuchen dieselbe Tastenkombination wie Gehe zu Seite, sodass keine von beiden funktionierte. Weitersuchen ist jetzt überall F3 und Rückwärts suchen Umschalt+F3.

## 1.23.1 (fr)

**Nouveautés**
- Les onglets des documents rétrécissent pour tenir : avec plus de fichiers ouverts qu'il n'en tient à la largeur normale, tous les onglets rétrécissent ensemble pour tenir dans la fenêtre, et les flèches de défilement n'apparaissent que lorsqu'ils ne peuvent plus rétrécir.
- Ctrl+G groupe désormais et Ctrl+Maj+G dissocie, comme dans PowerPoint, Inkscape et Bluebeam. Aller à la page passe à Ctrl+Alt+G. Un raccourci que vous avez modifié vous-même reste tel que vous l'avez défini.

**Corrections**
- F1 (Aide > Manuel d'utilisation) n'ouvrait rien dans la 1.23 avec KanzonasPDF en espagnol, italien, chinois, allemand ou français : les manuels traduits avaient été laissés hors du programme. Ils sont de retour.
- Sur Mac (et sur certains bureaux Linux), le raccourci de Suivant (la recherche) était le même que celui d'Aller à la page, si bien qu'aucun des deux ne fonctionnait. Suivant est maintenant F3 et Précédent Maj+F3 partout.

## 1.23

**New**
- The user manual in German and French: with the interface in Deutsch or Français, Help > User manual (F1) opens it in that language. Like the menus, it's a first version translated with AI: if something reads wrong or unnatural, please say so on GitHub.

**Fixed**
- The user manual sent you to Protect > Sign and Protect > Initials, and to Review > Comment and Review > Note, submenus that don't exist: Initials is in the Protect menu itself, and Comment and Note in the Review menu.

## 1.23 (es)

**Nuevo**
- El manual del usuario en alemán y francés: con la interfaz en Deutsch o Français, Ayuda > Manual del usuario (F1) lo abre en ese idioma. Como los menús, es una primera versión traducida con IA: si algo se lee mal o poco natural, avísenos en GitHub.

**Corregido**
- El manual del usuario indicaba Proteger > Firmar y Proteger > Iniciales, y Revisar > Comentario y Revisar > Nota, submenús que no existen: Iniciales está en el propio menú Proteger, y Comentario y Nota en el menú Revisar.

## 1.23 (it)

**Novità**
- Il manuale utente in tedesco e francese: con l'interfaccia in Deutsch o Français, Guida > Manuale utente (F1) lo apre in quella lingua. Come i menu, è una prima versione tradotta con l'IA: se qualcosa suona sbagliato o poco naturale, segnalalo su GitHub.

**Corretto**
- Il manuale utente indicava Proteggi > Firma e Proteggi > Sigla, e Revisione > Commento e Revisione > Nota, sottomenu che non esistono: Sigla è direttamente nel menu Proteggi, e Commento e Nota nel menu Revisione.

## 1.23 (zh_CN)

**新增**
- 用户手册现有德语和法语版：界面为 Deutsch 或 Français 时，“帮助 > 用户手册”（F1）会以该语言打开手册。与菜单一样，这是用 AI 翻译的第一版：如有读起来不对或不自然的地方，请在 GitHub 上告诉我们。

## 1.23 (de)

**Neu**
- Das Benutzerhandbuch auf Deutsch und Französisch: Ist die Oberfläche auf Deutsch oder Français eingestellt, öffnet Hilfe > Benutzerhandbuch (F1) es in dieser Sprache. Wie die Menüs ist es eine erste, mit KI übersetzte Version: Wenn etwas falsch oder unnatürlich klingt, sagen Sie es uns bitte auf GitHub.

**Behoben**
- In den Eigenschaften heißt das Feld für die Nummer eines nummerierten Punkts oder einer Zählmarkierung jetzt Nummer (statt Zahl).

## 1.23 (fr)

**Nouveautés**
- Le manuel d'utilisation en allemand et en français : avec l'interface en Deutsch ou Français, Aide > Manuel d'utilisation (F1) l'ouvre dans cette langue. Comme les menus, c'est une première version traduite par IA : si quelque chose sonne faux ou peu naturel, dites-le-nous sur GitHub.

**Corrections**
- Dans les propriétés, le champ du numéro d'un point numéroté ou d'un marqueur de comptage s'appelle désormais Numéro (et non Nombre).
- Les boutons de la commande CAO Miroir s'appellent Conserver et Supprimer : taper leur première lettre choisit le bon.

## 1.22

**New**
- KanzonasPDF in German and French: the menus, buttons and messages. Pick Deutsch or Français in File > Preferences > General > Language, or leave it on Automatic, which picks them on a German or French system. The user manual stays in English for now. It's a first version translated with AI: if something reads wrong or unnatural, please say so on GitHub.

**Fixed**
- In Spanish, Italian and Chinese, a keyboard shortcut you set for a few commands, Strike and Note among them, was saved under another command's name, so it could be lost when you changed the language. They now keep their own names, and shortcuts saved before carry over.

## 1.22 (es)

**Nuevo**
- KanzonasPDF en alemán y francés: los menús, los botones y los mensajes. Elija Deutsch o Français en Archivo > Preferencias > General > Idioma, o déjelo en Automático, que los elige en un sistema en alemán o francés. Por ahora el manual del usuario sigue en inglés. Es una primera versión traducida con IA: si algo se lee mal o poco natural, avísenos en GitHub.

**Corregido**
- En español, italiano y chino, un atajo de teclado que usted asignaba a algunos comandos, entre ellos Tachado y Nota, se guardaba con el nombre de otro comando, así que podía perderse al cambiar de idioma. Ahora cada uno conserva su propio nombre, y los atajos guardados antes se mantienen.

## 1.22 (it)

**Novità**
- KanzonasPDF in tedesco e francese: menu, pulsanti e messaggi. Scegli Deutsch o Français in File > Preferenze > Generale > Lingua, oppure lascia Automatica, che li sceglie su un sistema in tedesco o francese. Per ora il manuale utente resta in inglese. È una prima versione tradotta con l'IA: se qualcosa suona sbagliato o poco naturale, segnalalo su GitHub.

**Corretto**
- In spagnolo, italiano e cinese, una scorciatoia da tastiera impostata per alcuni comandi, tra cui Barrato e Nota, veniva salvata con il nome di un altro comando, quindi poteva perdersi cambiando lingua. Ora ognuno mantiene il proprio nome, e le scorciatoie salvate prima restano.

## 1.22 (zh_CN)

**新增**
- KanzonasPDF 现有德语和法语版：菜单、按钮和消息。在“文件 > 首选项 > 常规 > 语言”中选择 Deutsch 或 Français，或保留“自动”，在德语或法语系统上会自动选用。用户手册暂时仍为英文。这是用 AI 翻译的第一版：如有读起来不对或不自然的地方，请在 GitHub 上告诉我们。

**修复**
- 在西班牙语、意大利语和中文界面中，为某些命令（包括删除线和便签）设置的键盘快捷键会以另一个命令的名称保存，因此更改语言后可能丢失。现在每个命令都保留自己的名称，以前保存的快捷键也会保留。

## 1.22 (de)

**Neu**
- KanzonasPDF auf Deutsch und Französisch: Menüs, Schaltflächen und Meldungen. Wählen Sie Deutsch oder Français unter Datei > Einstellungen > Allgemein > Sprache, oder lassen Sie Automatisch eingestellt, das sie auf einem deutschen oder französischen System wählt. Das Benutzerhandbuch bleibt vorerst auf Englisch. Dies ist eine erste, mit KI übersetzte Version: Wenn etwas falsch oder unnatürlich klingt, sagen Sie es uns bitte auf GitHub.

**Behoben**
- Auf Spanisch, Italienisch und Chinesisch wurde ein Tastenkürzel, das Sie für einige Befehle festgelegt hatten (darunter Durchstreichen und Notiz), unter dem Namen eines anderen Befehls gespeichert und konnte beim Wechsel der Sprache verloren gehen. Jeder Befehl behält jetzt seinen eigenen Namen, und früher gespeicherte Tastenkürzel bleiben erhalten.

## 1.22 (fr)

**Nouveautés**
- KanzonasPDF en allemand et en français : les menus, les boutons et les messages. Choisissez Deutsch ou Français dans Fichier > Préférences > Général > Langue, ou laissez Automatique, qui les choisit sur un système en allemand ou en français. Le manuel d'utilisation reste en anglais pour l'instant. C'est une première version traduite par IA : si quelque chose sonne faux ou peu naturel, dites-le-nous sur GitHub.

**Corrections**
- En espagnol, en italien et en chinois, un raccourci clavier défini pour certaines commandes, dont Barrer et Note, était enregistré sous le nom d'une autre commande et pouvait se perdre au changement de langue. Chaque commande garde désormais son propre nom, et les raccourcis enregistrés auparavant sont conservés.

## 1.21.2

**Fixed**
- After pasting a page's own pictures and shapes from another page, a picture could be drawn on screen a pixel off, or a little off in color, from how the saved file shows it.

## 1.21.2 (es)

**Corregido**
- Después de pegar las imágenes y formas propias de una página desde otra página, una imagen podía verse en pantalla desplazada un píxel, o con el color un poco distinto, respecto a como la muestra el archivo guardado.

## 1.21.2 (it)

**Corretto**
- Dopo aver incollato le immagini e le forme proprie di una pagina da un'altra pagina, un'immagine poteva apparire sullo schermo spostata di un pixel, o con il colore leggermente diverso, rispetto a come la mostra il file salvato.

## 1.21.2 (zh_CN)

**修复**
- 从另一页粘贴页面自身的图片和形状后，屏幕上的某张图片可能比保存的文件中的位置偏移一个像素，或颜色略有不同。

## 1.21.1

**Fixed**
- F1 with a tool picked now opens that tool's topic in the user manual for every tool. Rectangle, Ellipse, Cloud, Curve, Pen, Polylength, Calibrate Tape Measure, Redact and the form-field tools opened the manual at its contents, and Line, Arrow, Underline, Area, Sign, Initials, Links and Edit text opened a topic about something else.

## 1.21.1 (es)

**Corregido**
- F1 con una herramienta elegida abre ahora el tema de esa herramienta en el manual del usuario, para todas las herramientas. Rectángulo, Elipse, Nube, Curva, Lápiz, Longitud de polilínea, Calibrar cinta métrica, Censurar y las herramientas de campos de formulario abrían el manual en el índice, y Línea, Flecha, Subrayado, Área, Firmar, Iniciales, Vínculos y Editar texto abrían un tema sobre otra cosa.

## 1.21.1 (it)

**Corretto**
- F1 con uno strumento scelto ora apre l'argomento di quello strumento nel manuale utente, per tutti gli strumenti. Rettangolo, Ellisse, Nuvola, Curva, Penna, Lunghezza polilinea, Calibra metro a nastro, Oscura e gli strumenti dei campi modulo aprivano il manuale al sommario, e Linea, Freccia, Sottolinea, Area, Firma, Sigla, Collegamenti e Modifica testo aprivano un argomento su altro.

## 1.21.1 (zh_CN)

**修复**
- 选中工具时按 F1，现在每个工具都会打开用户手册中该工具的主题。此前，矩形、椭圆、云线、曲线、画笔、多段线长度、校准卷尺、涂黑和各表单域工具会打开手册的目录，而直线、箭头、下划线、面积、签名、姓名缩写、链接和编辑文本会打开讲其他内容的主题。

## 1.21

**New**
- The user manual (Help > User manual, F1) in Simplified Chinese, when the interface is in Chinese. It's a first version translated with AI: if something reads wrong or unnatural, please say so in issue #175 on GitHub.

**Fixed**
- In Chinese, a text line's size left as it was in Properties now reads 保持该行的字号 (keep the line's font size), not 保持线条大小 (keep the line's size, as for a drawn line).

## 1.21 (es)

**Nuevo**
- El manual del usuario (Ayuda > Manual del usuario, F1) en chino simplificado, cuando la interfaz está en chino. Es una primera versión traducida con IA: si algo se lee mal o poco natural, díganos en el issue #175 de GitHub.

**Corregido**
- En chino, el tamaño de una línea de texto que se deja como estaba en Propiedades se lee ahora 保持该行的字号 (mantener el tamaño de letra de la línea), no 保持线条大小 (el tamaño de una línea dibujada).

## 1.21 (it)

**Novità**
- Il manuale utente (Guida > Manuale utente, F1) in cinese semplificato, quando l'interfaccia è in cinese. È una prima versione tradotta con l'IA: se qualcosa suona sbagliato o poco naturale, segnalalo nell'issue #175 su GitHub.

**Corretto**
- In cinese, la dimensione di una riga di testo lasciata com'era in Proprietà ora si legge 保持该行的字号 (mantieni la dimensione del carattere della riga), non 保持线条大小 (la dimensione di una linea disegnata).

## 1.21 (zh_CN)

**新增**
- 界面为中文时，用户手册（帮助 > 用户手册，F1）现在也是简体中文。这是用 AI 翻译的第一版：如果有读起来不对或不自然的地方，请在 GitHub 的 issue #175 中告诉我们。

**修复**
- 在“属性”中保持文本行原有字号时，现在显示“保持该行的字号”，而不是“保持线条大小”（那是指绘制的线条）。

## 1.20.16

**Fixed**
- Text given Strikethrough beside other selected text on the same line (a heading next to its leader of dots, for example) could show Strikethrough off in the Properties panel: the page read the two as one line and the text was selected twice.

## 1.20.16 (es)

**Correcciones**
- El texto al que se aplicaba Tachado junto a otro texto seleccionado en la misma línea (por ejemplo, un título junto a su línea de puntos) podía mostrar Tachado desactivado en el panel Propiedades: la página leía los dos como una sola línea y el texto quedaba seleccionado dos veces.

## 1.20.16 (it)

**Correzioni**
- Il testo a cui si applicava Barrato accanto ad altro testo selezionato sulla stessa riga (per esempio un titolo accanto alla sua riga di puntini) poteva mostrare Barrato come disattivato nel pannello Proprietà: la pagina leggeva i due come una sola riga e il testo risultava selezionato due volte.

## 1.20.16 (zh_CN)

**修复**
- 对与同一行上其他选中文字相邻的文字（例如标题和它旁边的点线）应用删除线后，属性面板可能显示删除线为关闭：页面把两者读成一行，该文字被选中了两次。

## 1.20.15

**New**
- Pages > Page size... gives existing pages any size: pick a paper size or type the width and height, and choose where the drawing stays (center, a corner or a side). Nothing is scaled: a bigger page gets empty space around the drawing, a smaller one hides what falls outside it (Remove crop shows it again).
- File > New PDF takes a custom size: type the width and height in inches, millimeters or points.

**Fixed**
- After Add space around page with space added at the top or bottom, Crop pages, Remove crop and Set page boxes failed with "CropBox not in MediaBox".

## 1.20.15 (es)

**Nuevo**
- Páginas > Tamaño de página... da a las páginas existentes cualquier tamaño: elija un tamaño de papel o escriba el ancho y el alto, y elija dónde queda el dibujo (centro, una esquina o un lado). Nada se escala: una página más grande recibe espacio vacío alrededor del dibujo y una más pequeña oculta lo que queda fuera (Quitar recorte lo vuelve a mostrar).
- Archivo > Nuevo PDF acepta un tamaño personalizado: escriba el ancho y el alto en pulgadas, milímetros o puntos.

**Corregido**
- Después de Agregar espacio alrededor de la página con espacio arriba o abajo, Recortar páginas, Quitar recorte y Establecer cuadros de página fallaban con "CropBox not in MediaBox".

## 1.20.15 (it)

**Novità**
- Pagine > Dimensioni pagina... dà alle pagine esistenti qualsiasi dimensione: scegli un formato di carta o scrivi larghezza e altezza, e scegli dove resta il disegno (al centro, in un angolo o su un lato). Niente viene scalato: una pagina più grande riceve spazio vuoto attorno al disegno, una più piccola nasconde ciò che resta fuori (Rimuovi ritaglio lo mostra di nuovo).
- File > Nuovo PDF accetta una dimensione personalizzata: scrivi larghezza e altezza in pollici, millimetri o punti.

**Corretto**
- Dopo Aggiungi spazio attorno alla pagina con spazio in alto o in basso, Ritaglia pagine, Rimuovi ritaglio e Imposta riquadri di pagina fallivano con "CropBox not in MediaBox".

## 1.20.15 (zh_CN)

**新增**
- 页面 > 页面大小... 可将现有页面设为任意大小：选择纸张大小或输入宽度和高度，并选择图形保留的位置（居中、某个角或某一边）。不做任何缩放：页面变大时图形周围增加空白，变小时隐藏超出的部分（取消裁剪可重新显示）。
- 文件 > 新建 PDF 支持自定义大小：以英寸、毫米或磅输入宽度和高度。

**修复**
- 使用"在页面周围添加空白"在上方或下方添加空白后，裁剪页面、取消裁剪和设置页面框会失败并提示"CropBox not in MediaBox"。

## 1.20.14

**New**
- Clicking the wrong kind of thing now says which tool picks it: Select on the page's own lines or pictures, or Edit objects on a markup, shows a hint in the status bar (not in CAD mode).

## 1.20.14 (es)

**Novedades**
- Hacer clic en algo que la herramienta no toma ahora indica cuál lo toma: Seleccionar sobre las líneas o imágenes propias de la página, o Editar objetos sobre una marca, muestra una sugerencia en la barra de estado (no en el modo CAD).

## 1.20.14 (it)

**Novità**
- Un clic sul tipo di elemento sbagliato ora dice quale strumento lo prende: Seleziona sulle linee o immagini proprie della pagina, o Modifica oggetti su un'annotazione, mostra un suggerimento nella barra di stato (non in modalità CAD).

## 1.20.14 (zh_CN)

**新功能**
- 点错对象类型时，现在会提示应使用哪个工具：用“选择”点击页面本身的线条或图片，或用“编辑对象”点击标注时，状态栏会显示提示（CAD 模式下除外）。

## 1.20.13

**New**
- F11 is Full screen, as in most programs (Ctrl+Shift+L still works); the CAD mouse mode moves to F2.
- Ctrl+Tab and Ctrl+Shift+Tab go to the next and previous tab, and every tab is the same width (a long name is shortened in the middle; point at the tab for all of it).
- The fit commands are called Fit to width, Fit to page, Fit to content and Fit to page and markups, and all four are at the end of the zoom box's list on the bottom bar. Fit to content now fills the window's width with what's on the page, leaving out the side margins: good for reading a book on a laptop.
- Line spacing for text boxes and callouts, in Properties (1 single, 1.5, 2 double...).
- Ctrl+= zooms in, as well as Ctrl+Plus.
- The bottom bar's "Scale: not set" is plain gray, not red: a page with no scale isn't an error.

**Fixed**
- The window can be snapped to half of a laptop's screen: the bottom bar hides its least needed parts when the window is narrow.
- Undoing (or redoing) back to where you saved takes the * off the tab.
- Right-to-left text (Persian, Arabic, Hebrew) written with Edit text opens again as one block, not as a separate box for each line.

## 1.20.13 (es)

**Novedades**
- F11 es Pantalla completa, como en la mayoría de los programas (Ctrl+Shift+L sigue funcionando); el modo del mouse CAD pasa a F2.
- Ctrl+Tab y Ctrl+Shift+Tab van a la pestaña siguiente y a la anterior, y todas las pestañas tienen el mismo ancho (un nombre largo se acorta por el medio; señale la pestaña para verlo entero).
- Los cuatro comandos de ajuste (Ajustar al ancho, Ajustar página, Ajustar al contenido y Ajustar página y marcas) están al final de la lista del cuadro de zoom de la barra inferior. Ajustar al contenido ahora llena el ancho de la ventana con lo que hay en la página, sin los márgenes de los lados: ideal para leer un libro en una laptop.
- Interlineado para cuadros de texto y llamadas, en Propiedades (1 sencillo, 1.5, 2 doble...).
- Ctrl+= acerca, además de Ctrl+Plus.
- "Escala: sin establecer" en la barra inferior ahora es gris, no rojo: una página sin escala no es un error.

**Correcciones**
- La ventana se puede ajustar a media pantalla de una laptop: la barra inferior oculta lo menos necesario cuando la ventana es angosta.
- Deshacer (o rehacer) hasta donde guardó quita el * de la pestaña.
- El texto de derecha a izquierda (persa, árabe, hebreo) escrito con Editar texto vuelve a abrirse como un solo bloque, no como un cuadro aparte para cada línea.

## 1.20.13 (it)

**Novità**
- F11 è Schermo intero, come nella maggior parte dei programmi (Ctrl+Shift+L funziona ancora); la modalità del mouse CAD passa a F2.
- Ctrl+Tab e Ctrl+Shift+Tab passano alla scheda successiva e alla precedente, e tutte le schede hanno la stessa larghezza (un nome lungo è accorciato nel mezzo; punta la scheda per vederlo intero).
- I comandi di adattamento si chiamano Adatta alla larghezza, Adatta alla pagina, Adatta al contenuto e Adatta alla pagina e annotazioni, e tutti e quattro sono in fondo all'elenco della casella dello zoom sulla barra in basso. Adatta al contenuto ora riempie la larghezza della finestra con ciò che c'è nella pagina, senza i margini ai lati: ideale per leggere un libro su un portatile.
- Interlinea per caselle di testo e callout, in Proprietà (1 singola, 1.5, 2 doppia...).
- Ctrl+= ingrandisce, oltre a Ctrl+Più.
- "Scala: non impostata" nella barra in basso ora è grigia, non rossa: una pagina senza scala non è un errore.

**Correzioni**
- La finestra si può agganciare a metà dello schermo di un portatile: la barra in basso nasconde le parti meno necessarie quando la finestra è stretta.
- Annullando (o ripristinando) fino a dove hai salvato, l'* sparisce dalla scheda.
- Il testo da destra a sinistra (persiano, arabo, ebraico) scritto con Modifica testo si riapre come un solo blocco, non come una casella separata per ogni riga.

## 1.20.13 (zh_CN)

**新功能**
- F11 为全屏，与大多数程序一致（Ctrl+Shift+L 仍可使用）；CAD 鼠标模式改为 F2。
- Ctrl+Tab 和 Ctrl+Shift+Tab 切换到下一个和上一个标签页；所有标签页宽度相同（过长的名称从中间省略，指向标签页可看到完整名称）。
- 四个适合命令（适合宽度、适合页面、适合内容、适合页面和标注）都在底部栏缩放框列表的末尾。“适合内容”现在让页面上的内容填满窗口宽度，去掉左右边距，适合在笔记本电脑上读书。
- 文本框和标注框可在“属性”中设置行距（1 为单倍、1.5、2 为双倍……）。
- 除 Ctrl+Plus 外，Ctrl+= 也可放大。
- 底部栏的“比例：未设置”改为普通灰色，不再是红色：没有比例的页面并不是错误。

**修复**
- 窗口可以贴靠到笔记本电脑屏幕的一半：窗口变窄时，底部栏会隐藏最不常用的部分。
- 撤销（或重做）回到上次保存的位置时，标签页上的 * 会消失。
- 用“编辑文本”写入的从右到左文字（波斯语、阿拉伯语、希伯来语）再次作为一个整体打开，而不是每行一个单独的框。

## 1.20.12

**Fixed**
- Searching the user manual no longer freezes for a few seconds: it starts searching as you type from the second letter (press Enter to search for a single letter), and lists the first 200 places found; Enter and F3 still go through them all.

**New**
- The user manual's window has minimize and maximize buttons.

## 1.20.12 (es)

**Correcciones**
- Buscar en el manual del usuario ya no se queda congelado unos segundos: busca mientras escribe a partir de la segunda letra (pulse Enter para buscar una sola letra) y muestra los primeros 200 lugares encontrados; Enter y F3 siguen recorriéndolos todos.

**Novedades**
- La ventana del manual del usuario tiene botones para minimizar y maximizar.

## 1.20.12 (it)

**Correzioni**
- La ricerca nel manuale utente non si blocca più per qualche secondo: cerca mentre scrivi a partire dalla seconda lettera (premi Invio per cercare una sola lettera) ed elenca i primi 200 punti trovati; Invio e F3 continuano a scorrerli tutti.

**Novità**
- La finestra del manuale utente ha i pulsanti per ridurre a icona e ingrandire.

## 1.20.12 (zh_CN)

**修复**
- 搜索用户手册时不再卡住几秒：从第二个字母起边输入边搜索（只搜索一个字母时请按 Enter），并列出找到的前 200 处；Enter 和 F3 仍会逐一查看全部。

**新功能**
- 用户手册窗口有最小化和最大化按钮。

## 1.20.11

**New**
- File > Document properties... shows the document's title, author, subject and keywords, which you can change, and what the file is: its size, pages, page size, PDF version, the programs that made it, its dates, its protection, and whether it is PDF/A or tagged.

## 1.20.11 (es)

**Novedades**
- Archivo > Propiedades del documento... muestra el título, el autor, el asunto y las palabras clave del documento, que puede cambiar, y qué es el archivo: su tamaño, páginas, tamaño de página, versión de PDF, los programas que lo crearon, sus fechas, su protección y si es PDF/A o está etiquetado.

## 1.20.11 (it)

**Novità**
- File > Proprietà del documento... mostra titolo, autore, oggetto e parole chiave del documento, che puoi cambiare, e che cos'è il file: dimensione, pagine, dimensioni della pagina, versione PDF, i programmi che l'hanno creato, le date, la protezione e se è PDF/A o ha i tag.

## 1.20.11 (zh_CN)

**新功能**
- 文件 > 文档属性... 显示文档的标题、作者、主题和关键词（可以更改），以及文件的信息：大小、页数、页面大小、PDF 版本、创建它的程序、日期、保护设置，以及它是否为 PDF/A 或已标记。

## 1.20.10

**Fixed**
- Text made bold or italic and underlined, when it lies on a copy of itself, showed Underline off in the Properties panel: it was read as underlined on its first letter only.

## 1.20.10 (es)

**Correcciones**
- El texto puesto en negrita o cursiva y subrayado, cuando está sobre una copia de sí mismo, mostraba Subrayado desactivado en el panel Propiedades: se leía como subrayado solo en su primera letra.

## 1.20.10 (it)

**Correzioni**
- Il testo reso grassetto o corsivo e sottolineato, quando si trova sopra una copia di sé stesso, mostrava Sottolinea come disattivato nel pannello Proprietà: veniva letto come sottolineato solo sulla prima lettera.

## 1.20.10 (zh_CN)

**修复**
- 设为粗体或斜体并加下划线的文字，当它叠在自身的一份副本上时，属性面板显示下划线为关闭：它被读成只有第一个字母带下划线。

## 1.20.9

**Fixed**
- Export to Word of pages made by a program (not scanned): drawings come in as pictures with their labels on them, instead of going missing or leaving their labels scattered over the page.
- Signs from a font of signs (circled numbers, Wingdings symbols) come in as small pictures of them, instead of letters or boxes.
- Tables told apart only by shaded rows become Word tables with their columns in line.

## 1.20.9 (es)

**Correcciones**
- Exportar a Word de páginas creadas por un programa (no escaneadas): los dibujos entran como imágenes con sus rótulos escritos en ellas, en lugar de perderse o dejar sus rótulos dispersos por la página.
- Los signos de una fuente de signos (números en un círculo, símbolos de Wingdings) entran como pequeñas imágenes de ellos, en lugar de letras o cuadros.
- Las tablas cuyas filas solo se distinguen por el sombreado se convierten en tablas de Word con sus columnas alineadas.

## 1.20.9 (it)

**Correzioni**
- Esporta in Word di pagine create da un programma (non scansionate): i disegni entrano come immagini con le etichette scritte sopra, invece di andare persi o di lasciare le etichette sparse nella pagina.
- I segni di un font di segni (numeri cerchiati, simboli di Wingdings) entrano come piccole immagini, invece di lettere o quadratini.
- Le tabelle con righe distinte solo dall'ombreggiatura diventano tabelle di Word con le colonne allineate.

## 1.20.9 (zh_CN)

**修复**
- 导出为 Word（由程序生成而非扫描的页面）：图形会作为图片导入，并带有写在上面的标注，不再丢失或把标注散落在页面上。
- 符号字体中的符号（带圈数字、Wingdings 符号）会作为小图片导入，不再显示为字母或方框。
- 仅靠底纹区分行的表格会变成列对齐的 Word 表格。

## 1.20.8

**New**
- Fit content (Ctrl+3, in the View menu and the zoom box's list) zooms to what is drawn on the page and leaves out its empty margins, so a small drawing on a big sheet fills the window. It keeps fitting when the window changes size, as Fit width and Fit page do.

## 1.20.8 (es)

**Novedades**
- Ajustar al contenido (Ctrl+3, en el menú Ver y en la lista del cuadro de zoom) ajusta el zoom a lo que está dibujado en la página y deja fuera sus márgenes vacíos, de modo que un dibujo pequeño en un plano grande llena la ventana. Sigue ajustando cuando la ventana cambia de tamaño, como Ajustar al ancho y Ajustar página.

## 1.20.8 (it)

**Novità**
- Adatta al contenuto (Ctrl+3, nel menu Visualizza e nell'elenco della casella dello zoom) adatta lo zoom a ciò che è disegnato nella pagina e lascia fuori i margini vuoti, così un piccolo disegno su una tavola grande riempie la finestra. Continua ad adattare la vista quando la finestra cambia dimensione, come Adatta alla larghezza e Adatta alla pagina.

## 1.20.8 (zh_CN)

**新功能**
- “适合内容”（Ctrl+3，位于“视图”菜单和缩放框的列表中）会缩放到页面上实际绘制的内容，并去掉空白页边距，因此大图纸上的小图形会占满窗口。窗口大小改变时它会继续适合，就像“适合宽度”和“适合页面”一样。

## 1.20.7

**Fixed**
- In the user manual, A+ and A− (Ctrl+Plus, Ctrl+Minus) now make the text itself larger or smaller; before, they only changed the margins. The text starts a little larger, and the size you pick is kept for the next time you open the manual.

## 1.20.7 (es)

**Correcciones**
- En el manual del usuario, A+ y A− (Ctrl+Plus, Ctrl+Minus) ahora agrandan o reducen el propio texto; antes solo cambiaban los márgenes. El texto empieza un poco más grande, y el tamaño que elija se mantiene la próxima vez que abra el manual.

## 1.20.7 (it)

**Correzioni**
- Nel manuale utente, A+ e A− (Ctrl+Più, Ctrl+Meno) ora ingrandiscono o rimpiccioliscono il testo stesso; prima cambiavano solo i margini. Il testo parte un po' più grande, e la dimensione che scegli viene mantenuta la prossima volta che apri il manuale.

## 1.20.7 (zh_CN)

**修复**
- 在用户手册中，A+ 和 A−（Ctrl+Plus、Ctrl+Minus）现在会放大或缩小文字本身；以前它们只改变页边距。文字默认会稍大一些，并且你选择的大小会在下次打开手册时保留。

## 1.20.6

**Fixed**
- KanzonasPDF takes up much less space: about 120 MB less once installed on Windows (from about 510 MB to about 390 MB) and about 70 MB less on Linux and the Mac, and the downloads are smaller too. The files left out came with the libraries the app is built from and were never used: AI page-layout models, files for programmers, a video plugin and Qt's translations into languages the app doesn't offer.

**New**
- In the user manual's search box, words typed in quotes are found as whole words only: "arc" finds Arc but not search or arcs.

## 1.20.6 (es)

**Correcciones**
- KanzonasPDF ocupa mucho menos espacio: unos 120 MB menos una vez instalado en Windows (de unos 510 MB a unos 390 MB) y unos 70 MB menos en Linux y Mac, y las descargas también son más pequeñas. Los archivos que se quitaron venían con las bibliotecas con las que se construye la aplicación y nunca se usaban: modelos de IA de análisis de páginas, archivos para programadores, un complemento de vídeo y las traducciones de Qt a idiomas que la aplicación no ofrece.

**Novedades**
- En el cuadro de búsqueda del manual del usuario, las palabras escritas entre comillas se buscan solo como palabras completas: «arco» encuentra Arco pero no arcos ni marco.

## 1.20.6 (it)

**Correzioni**
- KanzonasPDF occupa molto meno spazio: circa 120 MB in meno una volta installato su Windows (da circa 510 MB a circa 390 MB) e circa 70 MB in meno su Linux e Mac, e anche i download sono più piccoli. I file tolti arrivavano con le librerie con cui è costruita l'app e non venivano mai usati: modelli di IA per l'analisi delle pagine, file per programmatori, un plugin video e le traduzioni di Qt in lingue che l'app non offre.

**Novità**
- Nella casella di ricerca del manuale utente, le parole scritte tra virgolette vengono cercate solo come parole intere: «arco» trova Arco ma non arcobaleno né marco.

## 1.20.6 (zh_CN)

**修复**
- KanzonasPDF 占用的空间小了很多：在 Windows 上安装后少了约 120 MB（从约 510 MB 降到约 390 MB），在 Linux 和 Mac 上少了约 70 MB，下载文件也更小了。删除的文件是随构建本应用所用的库一起附带的，从未被使用：用于页面版面分析的 AI 模型、供程序员使用的文件、一个视频插件，以及本应用未提供的语言的 Qt 翻译。

**新功能**
- 在用户手册的搜索框中，用引号括起来的单词只按完整单词查找："arc" 会找到 Arc，但不会找到 search 或 arcs。

## 1.20.5

**New**
- Presentation mode can zoom: Ctrl+mouse wheel zooms where the pointer is, Ctrl+Plus and Ctrl+Minus zoom in and out, and Ctrl+0 fits the page again. Zoomed in, drag to move around the page.

**Fixed**
- Links now work in presentation mode: clicking one follows it instead of turning the page. Alt+Left goes back to the page you came from, and Alt+Right forward again.
- Persian, Arabic and Hebrew now start on the right in the windows where you type sticky notes, text boxes, callouts and comments.
- When editing right-to-left text with Edit text, the box now grows to the left as you type, keeping the line's right end in place.

## 1.20.5 (es)

**Novedades**
- El modo presentación ahora tiene zoom: Ctrl+rueda del mouse acerca donde está el puntero, Ctrl+Plus y Ctrl+Minus acercan y alejan, y Ctrl+0 vuelve a ajustar la página. Con zoom, arrastre para moverse por la página.

**Correcciones**
- Los vínculos ahora funcionan en el modo presentación: al hacer clic en uno se sigue el vínculo en lugar de pasar de página. Alt+Izquierda vuelve a la página de la que vino y Alt+Derecha avanza otra vez.
- El persa, el árabe y el hebreo ahora empiezan a la derecha en las ventanas donde se escriben notas adhesivas, cuadros de texto, llamadas y comentarios.
- Al editar texto de derecha a izquierda con Editar texto, el cuadro ahora crece hacia la izquierda mientras escribe y mantiene en su lugar el extremo derecho de la línea.

## 1.20.5 (it)

**Novità**
- La modalità presentazione ora ha lo zoom: Ctrl+rotellina del mouse ingrandisce dove si trova il puntatore, Ctrl+Più e Ctrl+Meno ingrandiscono e riducono, e Ctrl+0 adatta di nuovo la pagina. Con lo zoom, trascina per spostarti sulla pagina.

**Correzioni**
- I collegamenti ora funzionano nella modalità presentazione: un clic su uno lo segue invece di girare pagina. Alt+Sinistra torna alla pagina da cui sei arrivato e Alt+Destra va di nuovo avanti.
- Persiano, arabo ed ebraico ora iniziano a destra nelle finestre in cui scrivi note adesive, caselle di testo, richiami e commenti.
- Quando modifichi testo da destra a sinistra con Modifica testo, il riquadro ora cresce verso sinistra mentre scrivi, tenendo ferma l'estremità destra della riga.

## 1.20.5 (zh_CN)

**新功能**
- 演示模式现在可以缩放：Ctrl+鼠标滚轮在指针所在处缩放，Ctrl+加号和 Ctrl+减号放大和缩小，Ctrl+0 重新使页面适合屏幕。放大后，拖动可在页面上移动。

**修复**
- 链接现在可以在演示模式中使用：单击链接会跟随链接，而不是翻页。Alt+左箭头返回到来源页面，Alt+右箭头再次前进。
- 在输入便签、文本框、引线标注和注释的窗口中，波斯语、阿拉伯语和希伯来语现在从右侧开始。
- 使用“编辑文本”编辑从右到左的文本时，输入时文本框现在向左扩展，行的右端保持不动。

## 1.20.4

**Fixed**
- Search & redact, and redacting selected text, could also remove letters from the lines just above and below the words when the lines are set close together. The marks now stop where the next lines' letters begin, so only the words are removed.

## 1.20.4 (es)

**Correcciones**
- Buscar y censurar, y censurar el texto seleccionado, podían quitar también letras de las líneas justo encima y debajo de las palabras cuando las líneas están muy juntas. Ahora las marcas terminan donde empiezan las letras de las líneas vecinas, de modo que solo se quitan las palabras.

## 1.20.4 (it)

**Correzioni**
- Cerca e oscura, e l'oscuramento del testo selezionato, potevano togliere anche lettere dalle righe subito sopra e sotto le parole quando le righe sono molto vicine. Ora i contrassegni si fermano dove iniziano le lettere delle righe vicine, così vengono tolte solo le parole.

## 1.20.4 (zh_CN)

**修复**
- 当行距很小时，“搜索并涂黑”以及涂黑所选文本可能会同时删除这些单词正上方和正下方行中的字母。现在标记会在相邻行的字母开始处停止，因此只会删除这些单词。

## 1.20.3

**Fixed**
- Find could highlight the wrong words on pages where a word is split by a hyphen at the end of a line: after that line, matches were shown on other words. Search & redact had the same problem and could mark other words than the ones found. Both now mark the words found, and a split word is still found as one match.

## 1.20.3 (es)

**Correcciones**
- Buscar podía resaltar palabras equivocadas en páginas donde una palabra está dividida por un guion al final de una línea: después de esa línea, las coincidencias se mostraban sobre otras palabras. Buscar y censurar tenía el mismo problema y podía marcar otras palabras que las encontradas. Ahora ambos marcan las palabras encontradas, y una palabra dividida se sigue encontrando como una sola coincidencia.

## 1.20.3 (it)

**Correzioni**
- Trova poteva evidenziare le parole sbagliate nelle pagine in cui una parola è divisa da un trattino alla fine di una riga: dopo quella riga, le corrispondenze apparivano su altre parole. Cerca e oscura aveva lo stesso problema e poteva contrassegnare parole diverse da quelle trovate. Ora entrambi contrassegnano le parole trovate, e una parola divisa viene ancora trovata come una sola corrispondenza.

## 1.20.3 (zh_CN)

**修复**
- 在某个单词于行尾被连字符断开的页面上，“查找”可能会高亮错误的单词：在该行之后，匹配项会显示在其他单词上。“搜索并涂黑”也有同样的问题，可能会标记与找到的单词不同的单词。现在两者都会标记找到的单词，被断开的单词仍作为一个匹配项找到。

## 1.20.2

**Fixed**
- Undo could leave a markup legend empty (showing only "KZLegend") after Apply redactions, Save and a later change to the legend, such as Replace pages on its sheet.

## 1.20.2 (es)

**Correcciones**
- Deshacer podía dejar vacía una leyenda de marcas (mostrando solo "KZLegend") después de Aplicar censuras, Guardar y un cambio posterior en la leyenda, como Reemplazar páginas en su hoja.

## 1.20.2 (it)

**Correzioni**
- Annulla poteva lasciare vuota una legenda dei markup (con solo "KZLegend") dopo Applica oscuramenti, Salva e una modifica successiva alla legenda, come Sostituisci pagine sul suo foglio.

## 1.20.2 (zh_CN)

**修复**
- 在“应用涂黑”、保存，然后对图例做了后续更改（例如在其所在图纸上“替换页面”）之后，撤销可能会使标记图例变为空白（只显示“KZLegend”）。

## 1.20.1

**New**
- Export to PowerPoint: each page's text is now in text boxes you can edit, one per line, in its font, size and color, over a picture of the rest of the page. Scanned pages with recognized text come out as text too. The text is still in the speaker notes.

## 1.20.1 (es)

**Novedades**
- Exportar a PowerPoint: el texto de cada página ahora está en cuadros de texto que puede editar, uno por línea, con su fuente, tamaño y color, sobre una imagen del resto de la página. Las páginas escaneadas con texto reconocido también salen como texto. El texto sigue estando en las notas del orador.

## 1.20.1 (it)

**Novità**
- Esporta in PowerPoint: il testo di ogni pagina ora è in caselle di testo che puoi modificare, una per riga, con il suo carattere, la sua dimensione e il suo colore, sopra un'immagine del resto della pagina. Anche le pagine scansionate con testo riconosciuto escono come testo. Il testo è ancora nelle note del relatore.

## 1.20.1 (zh_CN)

**新功能**
- 导出到 PowerPoint：每页的文字现在放在可编辑的文本框中，每行一个，保留其字体、字号和颜色，叠放在页面其余部分的图片上。已识别文字的扫描页也会以文字导出。文字仍保留在演讲者备注中。

## 1.20

**New**
- Export to Word of scanned pages holds up on real forms and letters: bold and italic words stay bold and italic, word by word, and underlined headings stay underlined. A form's lines to write on become underscores where they are (a signature's line over its label, a date's line with its slashes), and its check boxes become box characters, so you can fill in the form in Word.
- Checking for updates: KanzonasPDF now checks the first time you open it each day, and at 8 AM if it's open then, never at other times. When it can't reach GitHub, a notice at the bottom of the window says why, with Try again.

**Fixed**
- Export to Word: the lines of a signature row came out as pictures that pushed their labels out of sight, and a table's lines close to its text could be cut short.
- Export to Word: a round logo on a scanned page came out with white slits across it.
- Export to Word: bold headings a copier printed as outlines came out regular, and the lines in a box shaded with dots came out too large.

## 1.20 (es)

**Novedades**
- Exportar a Word de páginas escaneadas funciona bien con formularios y cartas reales: las palabras en negrita y en cursiva siguen en negrita y en cursiva, palabra por palabra, y los títulos subrayados siguen subrayados. Las líneas para escribir de un formulario pasan a ser guiones bajos donde están (la línea de una firma sobre su etiqueta, la línea de una fecha con sus barras), y sus casillas pasan a ser caracteres de casilla, para que pueda rellenar el formulario en Word.
- Buscar actualizaciones: KanzonasPDF ahora busca la primera vez que lo abre cada día, y a las 8 de la mañana si está abierto entonces, nunca en otros momentos. Cuando no puede comunicarse con GitHub, un aviso en la parte inferior de la ventana dice por qué, con Reintentar.

**Correcciones**
- Exportar a Word: las líneas de una fila de firmas salían como imágenes que ocultaban sus etiquetas, y las líneas de una tabla cercanas a su texto podían salir cortadas.
- Exportar a Word: un logotipo redondo de una página escaneada salía con rayas blancas que lo cruzaban.
- Exportar a Word: los títulos en negrita que una fotocopiadora imprimió como contornos salían sin negrita, y las líneas de un recuadro sombreado con puntos salían demasiado grandes.

## 1.20 (it)

**Novità**
- Esporta in Word delle pagine scansionate funziona bene con moduli e lettere reali: le parole in grassetto e in corsivo restano in grassetto e in corsivo, parola per parola, e i titoli sottolineati restano sottolineati. Le linee su cui scrivere di un modulo diventano trattini bassi dove si trovano (la linea di una firma sopra la sua etichetta, la linea di una data con le sue barre), e le sue caselle diventano caratteri di casella, così puoi compilare il modulo in Word.
- Verifica aggiornamenti: KanzonasPDF ora verifica la prima volta che lo apri ogni giorno, e alle 8 del mattino se è aperto in quel momento, mai in altri momenti. Quando non riesce a raggiungere GitHub, un avviso in fondo alla finestra dice perché, con Riprova.

**Correzioni**
- Esporta in Word: le linee di una riga di firme uscivano come immagini che nascondevano le loro etichette, e le linee di una tabella vicine al suo testo potevano uscire tagliate.
- Esporta in Word: un logo rotondo su una pagina scansionata usciva attraversato da strisce bianche.
- Esporta in Word: i titoli in grassetto che una fotocopiatrice ha stampato come contorni uscivano senza grassetto, e le righe di un riquadro ombreggiato a puntini uscivano troppo grandi.

## 1.20 (zh_CN)

**新功能**
- 扫描页“导出到 Word”现在能很好地处理真实的表单和信件：粗体和斜体逐词保留，带下划线的标题仍带下划线。表单上供填写的线会在原位置变成下划线（签名栏标签上方的线、带斜杠的日期栏），复选框变成方框字符，方便在 Word 中填写表单。
- 检查更新：KanzonasPDF 现在只在每天第一次打开时检查，以及在早上 8 点仍打开时检查，其他时间从不检查。无法连接 GitHub 时，窗口底部的通知会说明原因，并提供“重试”。

**修复**
- 导出到 Word：签名栏的线以前会变成图片，把下面的标签挤出视野；表格中靠近文字的线可能被截短。
- 导出到 Word：扫描页上的圆形标志以前会被白色细缝横穿。
- 导出到 Word：被复印机印成空心轮廓的粗体标题以前会变成常规字体；点状底纹框中的文字以前会变得过大。

## 1.19.10

**New**
- Export to Word keeps the text, tables and pictures of scanned pages with recognized text (OCR): each line comes out as text in the font and size matched to the scan, ruled tables as Word tables, and a logo or signature as a picture. Before, each scanned page was one picture. Check the text against the scan, since recognition can misread letters.

**Fixed**
- Recognize text (OCR) puts back the spaces between words the engine ran together ("GENERALNOTES"), so Find, copying and Export to Word see separate words.
- Export to Word: pages turned with Rotate pages lost all their text; they now come out as they're shown.
- Edit text on a scanned page: narrow letters, such as a date stamp's, are written as narrow, at their own height, instead of much larger and longer.
- Text drawn stretched or narrowed (such as CAD text with a width factor) keeps its width when you move, recolor or restyle it in Edit objects, or change it with Edit text.

## 1.19.10 (es)

**Novedades**
- Exportar a Word conserva el texto, las tablas y las imágenes de las páginas escaneadas con texto reconocido (OCR): cada línea sale como texto con la fuente y el tamaño que coinciden con el escaneo, las tablas con líneas como tablas de Word, y un logotipo o una firma como imagen. Antes, cada página escaneada era una sola imagen. Compare el texto con el escaneo, ya que el reconocimiento puede leer mal algunas letras.

**Correcciones**
- Reconocer texto (OCR) recupera los espacios entre las palabras que el motor juntaba ("GENERALNOTES"), de modo que Buscar, copiar y Exportar a Word ven palabras separadas.
- Exportar a Word: las páginas giradas con Girar páginas perdían todo su texto; ahora salen tal como se ven.
- Editar texto en una página escaneada: las letras estrechas, como las de un sello de fecha, se escriben igual de estrechas y a su propia altura, en lugar de mucho más grandes y largas.
- El texto dibujado estirado o estrechado (como el texto CAD con un factor de anchura) conserva su anchura al moverlo, cambiarle el color o el estilo en Editar objetos, o cambiarlo con Editar texto.

## 1.19.10 (it)

**Novità**
- Esporta in Word mantiene il testo, le tabelle e le immagini delle pagine scansionate con testo riconosciuto (OCR): ogni riga esce come testo nel font e nella dimensione che corrispondono alla scansione, le tabelle a linee come tabelle di Word, e un logo o una firma come immagine. Prima ogni pagina scansionata era un'unica immagine. Confronta il testo con la scansione, perché il riconoscimento può leggere male qualche lettera.

**Correzioni**
- Riconosci testo (OCR) rimette gli spazi tra le parole che il motore attaccava ("GENERALNOTES"), così Trova, la copia ed Esporta in Word vedono parole separate.
- Esporta in Word: le pagine girate con Ruota pagine perdevano tutto il testo; ora escono come le vedi.
- Modifica testo su una pagina scansionata: le lettere strette, come quelle di un timbro con la data, vengono scritte altrettanto strette e alla loro altezza, invece che molto più grandi e lunghe.
- Il testo disegnato allargato o ristretto (come il testo CAD con un fattore di larghezza) mantiene la sua larghezza quando lo sposti, ne cambi colore o stile in Modifica oggetti, o lo modifichi con Modifica testo.

## 1.19.10 (zh_CN)

**新功能**
- “导出到 Word”现在会保留带有识别文本（OCR）的扫描页上的文本、表格和图片：每一行都作为文本导出，使用与扫描件匹配的字体和字号；带线框的表格导出为 Word 表格；徽标或签名导出为图片。以前每个扫描页都只是一张图片。识别可能会读错字母，请对照扫描件检查文本。

**修复**
- “识别文本 (OCR)”会补回识别引擎连在一起的单词之间的空格（如“GENERALNOTES”），因此查找、复制和导出到 Word 都能看到分开的单词。
- 导出到 Word：用“旋转页面”转过的页面以前会丢失全部文本；现在会按显示的样子导出。
- 在扫描页上“编辑文本”：窄字母（如日期印章上的字母）现在按原来的宽窄和高度写入，而不是变得大得多、长得多。
- 拉宽或压窄绘制的文本（例如带宽度因子的 CAD 文本）在“编辑对象”中移动、改色或改样式，或用“编辑文本”修改时，会保持原有宽度。

## 1.19.9

**Fixed**
- Edit objects and CAD mode now find the words on scanned pages with recognized text (OCR): the pointer outlines them, and a click, box or lasso selects them. Moved or deleted, the words in the scan move or go too.
- Edit text on a scanned page: new text now comes out at the size of the scanned letters, also when the recognized text lost the spaces between words (all-capital headings came out about half as large again) and on grainy paper, where regular letters could be written bold.
- Edit text on a scanned page: a click on recognized words selects them, as on any page, instead of starting new text there.

## 1.19.9 (es)

**Correcciones**
- Editar objetos y el modo CAD ahora encuentran las palabras de las páginas escaneadas con texto reconocido (OCR): el puntero las contornea, y un clic, un recuadro o un lazo las selecciona. Al moverlas o eliminarlas, las palabras del escaneo también se mueven o desaparecen.
- Editar texto en una página escaneada: el texto nuevo sale ahora del tamaño de las letras escaneadas, también cuando el texto reconocido perdió los espacios entre palabras (los títulos en mayúsculas salían casi la mitad más grandes) y en papel con grano, donde las letras normales podían escribirse en negrita.
- Editar texto en una página escaneada: un clic en las palabras reconocidas las selecciona, como en cualquier página, en lugar de empezar un texto nuevo ahí.

## 1.19.9 (it)

**Correzioni**
- Modifica oggetti e la modalità CAD ora trovano le parole delle pagine scansionate con testo riconosciuto (OCR): il puntatore le contorna, e un clic, un riquadro o un lazo le seleziona. Spostate o eliminate, anche le parole nella scansione si spostano o spariscono.
- Modifica testo su una pagina scansionata: il nuovo testo ora esce della dimensione delle lettere scansionate, anche quando il testo riconosciuto ha perso gli spazi tra le parole (i titoli in maiuscolo uscivano quasi la metà più grandi) e su carta granulosa, dove le lettere normali potevano essere scritte in grassetto.
- Modifica testo su una pagina scansionata: un clic sulle parole riconosciute le seleziona, come su qualsiasi pagina, invece di iniziare lì un nuovo testo.

## 1.19.9 (zh_CN)

**修复**
- “编辑对象”和 CAD 模式现在可以找到带有识别文本（OCR）的扫描页上的文字：指针悬停时会勾勒出文字轮廓，单击、框选或套索即可选中。移动或删除这些文字时，扫描件中的文字也会随之移动或消失。
- 在扫描页上“编辑文本”：新文字现在与扫描字母的大小一致，即使识别出的文本丢失了单词之间的空格（全大写标题以前会大出约一半），在有颗粒的纸张上也是如此（以前常规字母可能被写成粗体）。
- 在扫描页上“编辑文本”：单击识别出的文字会将其选中（与其他页面相同），而不是在那里开始输入新文字。

## 1.19.8

**New**
- With the ribbon collapsed (Ctrl+F1), a click on a tab opens it for a moment: it closes again when you use a command, click elsewhere or press Escape. Double-click a tab to keep it open.

**Fixed**
- Double-clicking a ribbon tab now collapses the ribbon (it opened again at once).

## 1.19.8 (es)

**Novedades**
- Con la cinta contraída (Ctrl+F1), un clic en una pestaña la abre un momento: se cierra de nuevo al usar un comando, hacer clic en otro lugar o pulsar Escape. Haga doble clic en una pestaña para dejarla abierta.

**Correcciones**
- Hacer doble clic en una pestaña de la cinta ahora la contrae (antes se volvía a abrir enseguida).

## 1.19.8 (it)

**Novità**
- Con la barra multifunzione compressa (Ctrl+F1), un clic su una scheda la apre per un momento: si richiude quando usi un comando, fai clic altrove o premi Esc. Fai doppio clic su una scheda per lasciarla aperta.

**Correzioni**
- Il doppio clic su una scheda della barra multifunzione ora la comprime (prima si riapriva subito).

## 1.19.8 (zh_CN)

**新增**
- 功能区折叠时（Ctrl+F1），单击选项卡会临时展开它：使用命令、单击其他位置或按 Esc 后会再次收起。双击选项卡可保持展开。

**修复**
- 双击功能区选项卡现在可以折叠功能区（以前会立即重新展开）。

## 1.19.7

**Fixed**
- "e-mail" is now spelled "email" in the English program and help.

## 1.19.7 (es)

**Correcciones**
- En la versión en inglés del programa y de la ayuda, "e-mail" ahora se escribe "email". El español no cambia.

## 1.19.7 (it)

**Correzioni**
- Nella versione inglese del programma e della guida, "e-mail" ora si scrive "email". L'italiano non cambia.

## 1.19.7 (zh_CN)

**修复**
- 英文版程序和帮助中的 "e-mail" 现在写作 "email"。中文不变。

## 1.19.6

**New**
- The whole help is rewritten: every chapter shows each topic's shortcut and where to find it first, then the steps, with tips set apart, and many mistakes found on the way are corrected.

## 1.19.6 (es)

**Novedades**
- Toda la ayuda está reescrita: cada capítulo muestra primero el atajo de cada tema y dónde encontrarlo, luego los pasos, con los consejos aparte, y se corrigieron muchos errores encontrados por el camino.

## 1.19.6 (it)

**Novità**
- Tutta la guida è stata riscritta: ogni capitolo mostra prima la scorciatoia di ogni argomento e dove trovarlo, poi i passaggi, con i suggerimenti a parte, e sono stati corretti molti errori trovati strada facendo.

## 1.19.6 (zh_CN)

**新增**
- 整个帮助已重写：每一章先列出各主题的快捷键和所在位置，然后是步骤，提示单独列出；并改正了过程中发现的许多错误。

## 1.19.5

**New**
- The help's Getting started and Moving around chapters are rewritten: each topic shows its shortcut and where to find it first, then the steps, with tips set apart.

## 1.19.5 (es)

**Novedades**
- Los capítulos Primeros pasos y Desplazarse por el documento de la ayuda están reescritos: cada tema muestra primero su atajo y dónde encontrarlo, luego los pasos, con los consejos aparte.

## 1.19.5 (it)

**Novità**
- I capitoli Primi passi e Spostarsi nel documento della guida sono stati riscritti: ogni argomento mostra prima la scorciatoia e dove trovarlo, poi i passaggi, con i suggerimenti a parte.

## 1.19.5 (zh_CN)

**新增**
- 帮助中的“入门”和“在文档中移动”两章已重写：每个主题先列出快捷键和所在位置，然后是步骤，提示单独列出。

## 1.19.4

**Fixed**
- After an undo, Redo could stop working when a page with a form field was shown again.

## 1.19.4 (es)

**Correcciones**
- Después de deshacer, Rehacer podía dejar de funcionar al volver a mostrar una página con un campo de formulario.

## 1.19.4 (it)

**Correzioni**
- Dopo un annullamento, Ripeti poteva smettere di funzionare quando si mostrava di nuovo una pagina con un campo modulo.

## 1.19.4 (zh_CN)

**修复**
- 撤销之后，再次显示带有表单字段的页面时，重做可能失效。

## 1.19.3

**New**
- A new help window (Help > User manual, F1): one chapter at a time, with numbered topics, each topic's shortcut and where to find it, tips in a yellow box, and pictures of the ribbon and of sample pages. The contents are on the left.
- Search lists every place it finds; Enter goes to the next one and Shift+Enter to the one before. Back and Forward (Alt+Left, Alt+Right) go through the places you've opened, and the text size you pick is remembered.
- A new last chapter, All commands, lists every command in the menus and every CAD command, with its shortcut and what it does.
- The Text markup and comments chapter is rewritten with steps, tips and pictures; the other chapters follow in the next versions.

**Fixed**
- Enter in the manual's search box skipped every other match.

## 1.19.3 (es)

**Novedades**
- Una nueva ventana de ayuda (Ayuda > Manual del usuario, F1): un capítulo cada vez, con temas numerados, el método abreviado de cada tema y dónde encontrarlo, consejos en un recuadro amarillo e imágenes de la cinta y de páginas de ejemplo. El contenido está a la izquierda.
- La búsqueda muestra todos los lugares que encuentra; Enter va al siguiente y Shift+Enter al anterior. Atrás y Adelante (Alt+Izquierda, Alt+Derecha) recorren los lugares que ha abierto, y se recuerda el tamaño de texto que elija.
- Un nuevo último capítulo, Todos los comandos, muestra cada comando de los menús y cada comando CAD, con su método abreviado y lo que hace.
- El capítulo Marcas de texto y comentarios está reescrito con pasos, consejos e imágenes; los demás capítulos siguen en las próximas versiones.

**Correcciones**
- Enter en el cuadro de búsqueda del manual se saltaba una de cada dos coincidencias.

## 1.19.3 (it)

**Novità**
- Una nuova finestra della guida (Guida > Manuale utente, F1): un capitolo alla volta, con argomenti numerati, la scorciatoia di ogni argomento e dove trovarlo, suggerimenti in un riquadro giallo e immagini della barra multifunzione e di pagine di esempio. Il sommario è a sinistra.
- La ricerca elenca tutti i punti che trova; Invio va al successivo e Shift+Invio al precedente. Indietro e Avanti (Alt+Sinistra, Alt+Destra) ripercorrono i punti che hai aperto, e la dimensione del testo che scegli viene ricordata.
- Un nuovo ultimo capitolo, Tutti i comandi, elenca ogni comando dei menu e ogni comando CAD, con la sua scorciatoia e ciò che fa.
- Il capitolo Annotazioni di testo e commenti è riscritto con passaggi, suggerimenti e immagini; gli altri capitoli seguiranno nelle prossime versioni.

**Correzioni**
- Invio nella casella di ricerca del manuale saltava una corrispondenza su due.

## 1.19.3 (zh_CN)

**新功能**
- 全新的帮助窗口（帮助 > 用户手册，F1）：每次显示一章，主题带编号，列出每个主题的快捷键和所在位置，提示放在黄色框中，并配有功能区和示例页面的图片。目录在左侧。用户手册目前仍为英文。
- 搜索会列出找到的每一处；Enter 转到下一处，Shift+Enter 转到上一处。后退和前进（Alt+左、Alt+右）可在打开过的位置之间来回，所选的文字大小会被记住。
- 新增最后一章“所有命令”，列出菜单中的每个命令和每个 CAD 命令，以及它的快捷键和作用。
- Text markup and comments 一章已用步骤、提示和图片重写；其他章节将在后续版本中陆续更新。

**修复**
- 在手册的搜索框中按 Enter 会每隔一处跳过一个匹配项。

## 1.19.2

**New**
- CAD command line: from the second letter you type, a list shows the commands whose name (or a word in it) starts with what you typed, with their short names, menus and shortcuts. It gets shorter with each letter; pick one with the mouse, or with Up and Down and Enter.

**Fixed**
- The list showed commands whose letters only appeared scattered through their names ("rotat" listed Sanitize document), so it didn't get shorter as you typed.

## 1.19.2 (es)

**Novedades**
- Línea de comandos CAD: desde la segunda letra que escribe, una lista muestra los comandos cuyo nombre (o una de sus palabras) empieza por lo escrito, con sus nombres cortos, menús y atajos. Se acorta con cada letra; elija uno con el mouse, o con Arriba y Abajo y Enter.

**Correcciones**
- La lista mostraba comandos cuyas letras solo aparecían sueltas en el nombre ("girar" mostraba otros comandos), así que no se acortaba al escribir.

## 1.19.2 (it)

**Novità**
- Riga di comando CAD: dalla seconda lettera digitata, un elenco mostra i comandi il cui nome (o una delle sue parole) inizia con ciò che hai digitato, con i nomi brevi, i menu e le scorciatoie. Si accorcia a ogni lettera; scegline uno con il mouse, oppure con Freccia su e Freccia giù e Invio.

**Correzioni**
- L'elenco mostrava comandi le cui lettere comparivano solo sparse nel nome ("ruota" elencava altri comandi), quindi non si accorciava mentre digitavi.

## 1.19.2 (zh_CN)

**新功能**
- CAD 命令行：从输入第二个字母起，会显示一个列表，列出名称（或其中某个词）以所输入内容开头的命令，并附上简称、所在菜单和快捷键。每多输入一个字母，列表就会缩短；可以用鼠标，或用上下方向键和 Enter 选择。

**修复**
- 列表之前会显示字母只是零散出现在名称中的命令（输入“rotat”会列出“清理文档”），因此输入越多列表并不会变短。

## 1.19.1

**New**
- Area highlight (under Highlight's arrow on the Home and Markup tabs): drag a box to highlight everything in it, as with a marker. Black text in it stays black.

## 1.19.1 (es)

**Novedades**
- Resaltado de área (en la flecha de Resaltado, en las pestañas Inicio y Marcas): arrastre un recuadro para resaltar todo lo que contiene, como con un marcador. El texto negro que contiene sigue negro.

## 1.19.1 (it)

**Novità**
- Evidenzia area (nella freccia di Evidenzia, nelle schede Home e Annotazioni): trascina un riquadro per evidenziare tutto ciò che contiene, come con un evidenziatore. Il testo nero al suo interno resta nero.

## 1.19.1 (zh_CN)

**新功能**
- 区域高亮（“开始”和“标注”选项卡中“高亮”的箭头下）：拖出一个框，像用荧光笔一样高亮其中的所有内容。框内的黑色文字保持黑色。

## 1.19

**New**
- Arabic, Persian, Urdu and Hebrew in Edit text: edit, move and add text written right to left, with its letters joined and its words in order. It copies and is found by Find as typed.
- Each paragraph takes its direction from its own text, in Edit text and in text boxes and callouts: a Persian paragraph reads right to left and lines up on the right. To turn one the other way, right-click it while editing and choose Right to left.

**Fixed**
- A capture of Persian or Arabic text pasted into a page can be edited (Edit text refused it).

## 1.19 (es)

**Novedades**
- Árabe, persa, urdu y hebreo en Editar texto: edite, mueva y añada texto que se escribe de derecha a izquierda, con las letras unidas y las palabras en orden. Se copia y Buscar lo encuentra tal como se escribió.
- Cada párrafo toma su dirección de su propio texto, en Editar texto y en los cuadros de texto y llamadas: un párrafo en persa se lee de derecha a izquierda y se alinea a la derecha. Para cambiar la dirección de uno, haga clic derecho en él mientras edita y elija De derecha a izquierda.

**Correcciones**
- Una captura de texto en persa o árabe pegada en una página se puede editar (Editar texto la rechazaba).

## 1.19 (it)

**Novità**
- Arabo, persiano, urdu ed ebraico in Modifica testo: modifica, sposta e aggiungi testo scritto da destra a sinistra, con le lettere unite e le parole in ordine. Si copia e Trova lo trova come è stato scritto.
- Ogni paragrafo prende la direzione dal proprio testo, in Modifica testo e nelle caselle di testo e nei richiami: un paragrafo in persiano si legge da destra a sinistra ed è allineato a destra. Per girarne uno nell'altro verso, fai clic destro su di esso mentre lo modifichi e scegli Da destra a sinistra.

**Correzioni**
- Un'acquisizione di testo persiano o arabo incollata in una pagina si può modificare (Modifica testo la rifiutava).

## 1.19 (zh_CN)

**新功能**
- “编辑文本”支持阿拉伯语、波斯语、乌尔都语和希伯来语：可以编辑、移动和添加从右向左书写的文本，字母正确连写，词语顺序正确。复制和“查找”都与输入的内容一致。
- 在“编辑文本”以及文本框和引线标注中，每个段落按自身文字决定方向：波斯语段落从右向左阅读并右对齐。要改变某个段落的方向，在编辑时右键单击它并选择“从右到左”。

**修复**
- 粘贴到页面中的波斯语或阿拉伯语截取内容现在可以编辑（“编辑文本”之前会拒绝）。

## 1.18.5

**Fixed**
- Strikethrough and underline given to page text in Edit objects now show as on in Properties when the text lies partly under other text of another size (they read as off).

## 1.18.5 (es)

**Correcciones**
- El tachado y el subrayado aplicados al texto de la página en Editar objetos ahora aparecen como activados en Propiedades cuando el texto queda en parte debajo de otro texto de otro tamaño (aparecían desactivados).

## 1.18.5 (it)

**Correzioni**
- Barrato e sottolineato dati al testo della pagina in Modifica oggetti ora risultano attivi in Proprietà quando il testo sta in parte sotto altro testo di un'altra dimensione (risultavano disattivati).

## 1.18.5 (zh_CN)

**修复**
- 在“编辑对象”中给页面文字设置的删除线和下划线，当文字部分位于另一字号的文字下方时，现在在“属性”中显示为已开启（之前显示为关闭）。

## 1.18.4

**Fixed**
- Chinese in text boxes, callouts and signature placeholders shows every character (some, such as 签 and 页, were left out).
- Recognize text (OCR) makes Chinese scans searchable: the Chinese it reads used to go in as dots.
- Compare documents writes file names and its report in any language (other letters came out as question marks).
- Arabic and Persian headers, footers and watermarks, and text boxes once flattened or captured, copy and search as typed.

## 1.18.4 (es)

**Correcciones**
- El chino en cuadros de texto, llamadas y marcadores de firma muestra todos los caracteres (algunos, como 签 y 页, se omitían).
- Reconocer texto (OCR) hace que los escaneos en chino se puedan buscar: el chino que leía quedaba como puntos.
- Comparar documentos escribe los nombres de archivo y su informe en cualquier idioma (las demás letras salían como signos de interrogación).
- Los encabezados, pies de página y marcas de agua en árabe y persa, y los cuadros de texto acoplados o capturados, se copian y se buscan tal como se escribieron.

## 1.18.4 (it)

**Correzioni**
- Il cinese nelle caselle di testo, nei richiami e nei segnaposto per la firma mostra tutti i caratteri (alcuni, come 签 e 页, venivano omessi).
- Riconosci testo (OCR) rende ricercabili le scansioni in cinese: il cinese letto finiva come puntini.
- Confronta documenti scrive i nomi dei file e il suo riepilogo in qualsiasi lingua (le altre lettere uscivano come punti interrogativi).
- Intestazioni, piè di pagina e filigrane in arabo e persiano, e le caselle di testo appiattite o catturate, si copiano e si cercano così come sono stati scritti.

## 1.18.4 (zh_CN)

**修复**
- 文本框、标注框和签名占位符中的中文现在能显示所有字符（之前会漏掉一些字符，例如“签”和“页”）。
- “识别文本 (OCR)”现在可以让中文扫描件被搜索：之前识别出的中文会变成圆点。
- “比较文档”现在可以用任何语言写出文件名和比较报告（之前其他文字会显示为问号）。
- 阿拉伯文和波斯文的页眉、页脚、水印，以及拼合或捕获后的文本框，现在可以按原文复制和搜索。

## 1.18.3

**Fixed**
- A file open in a tab can no longer be written over. Save As, Compress, Extract pages, Combine files and the other commands that save a PDF now say the file is open and write nothing: close its tab first, or save under another name. Before, they replaced it without a word.

## 1.18.3 (es)

**Correcciones**
- Ya no se puede sobrescribir un archivo abierto en una pestaña. Guardar como, Comprimir, Extraer páginas, Combinar archivos y los demás comandos que guardan un PDF avisan de que el archivo está abierto y no escriben nada: cierre antes su pestaña o guarde con otro nombre. Antes lo reemplazaban sin avisar.

## 1.18.3 (it)

**Correzioni**
- Un file aperto in una scheda non può più essere sovrascritto. Salva con nome, Comprimi, Estrai pagine, Combina file e gli altri comandi che salvano un PDF ora avvisano che il file è aperto e non scrivono nulla: chiudi prima la sua scheda o salva con un altro nome. Prima lo sostituivano senza avvisare.

## 1.18.3 (zh_CN)

**修复**
- 已在标签页中打开的文件不会再被覆盖。“另存为”、“压缩”、“提取页面”、“合并文件”以及其他保存 PDF 的命令现在会提示该文件已打开，并且不写入任何内容：请先关闭它的标签页，或另存为其他名称。之前这些命令会直接替换它而不作任何提示。

## 1.18.2

**Fixed**
- The Pen always draws: a stroke started on an earlier one moved that one instead (thanks, MrWorldAr).
- Headers, footers and watermarks in any language: Arabic, Persian, Hebrew, Chinese, Greek, Russian... Before, letters outside Western European ones came out as dots.

## 1.18.2 (es)

**Correcciones**
- El Lápiz siempre dibuja: un trazo empezado sobre otro anterior movía ese en vez de dibujar (gracias, MrWorldAr).
- Encabezados, pies de página y marcas de agua en cualquier idioma: árabe, persa, hebreo, chino, griego, ruso... Antes, las letras que no eran de Europa occidental salían como puntos.

## 1.18.2 (it)

**Correzioni**
- La Penna disegna sempre: un tratto iniziato sopra uno precedente spostava quello invece di disegnare (grazie, MrWorldAr).
- Intestazioni, piè di pagina e filigrane in qualsiasi lingua: arabo, persiano, ebraico, cinese, greco, russo... Prima le lettere non dell'Europa occidentale uscivano come puntini.

## 1.18.2 (zh_CN)

**修复**
- “画笔”现在总是绘制：之前从已有笔画上开始的新笔画会移动那条旧笔画（感谢 MrWorldAr）。
- 页眉、页脚和水印支持任何语言：阿拉伯文、波斯文、希伯来文、中文、希腊文、俄文等。之前西欧字母以外的文字会显示为圆点。

## 1.18.1

**Fixed**
- The Pages menu opens with Alt+G: Protect and Pages both had Alt+P.
- Better Chinese for the Drawing tab, the Hand and the Note (thanks, Jlin-7).

## 1.18.1 (es)

**Correcciones**
- En inglés y en chino, Proteger y Páginas compartían Alt+P: Páginas ahora usa Alt+G, como ya hacía en español.
- Mejor chino para la pestaña Dibujo, la Mano y la Nota (gracias, Jlin-7).

## 1.18.1 (it)

**Correzioni**
- In inglese e in cinese Proteggi e Pagine avevano entrambi Alt+P: ora Pagine usa Alt+G (in italiano non cambia nulla).
- Cinese migliore per la scheda Disegno, la Mano e la Nota (grazie, Jlin-7).

## 1.18.1 (zh_CN)

**修复**
- “页面”菜单改用 Alt+G 打开：之前“保护”和“页面”都使用 Alt+P。
- 改进了“绘图”选项卡、“手型”工具和“便签”的中文名称（感谢 Jlin-7）。

## 1.18

**New**
- KanzonasPDF in Simplified Chinese (简体中文): menus, buttons and messages. Choose it in File > Preferences > General > Language; Automatic picks it on a Chinese system in simplified characters. This first version was translated with AI: if something reads wrong, tell us on GitHub (issue #175). The user manual stays in English for now.

## 1.18 (es)

**Novedades**
- KanzonasPDF en chino simplificado (简体中文): menús, botones y mensajes. Elíjalo en Archivo > Preferencias > General > Idioma; Automático lo elige en un sistema en chino con caracteres simplificados. Esta primera versión se tradujo con IA: si algo se lee mal, avísenos en GitHub (issue #175). El manual del usuario sigue en inglés por ahora.

## 1.18 (it)

**Novità**
- KanzonasPDF in cinese semplificato (简体中文): menu, pulsanti e messaggi. Sceglilo in File > Preferenze > Generale > Lingua; Automatica lo sceglie su un sistema in cinese con caratteri semplificati. Questa prima versione è stata tradotta con l'IA: se qualcosa suona male, segnalacelo su GitHub (issue #175). Il manuale utente per ora resta in inglese.

## 1.18 (zh_CN)

**新增**
- KanzonasPDF 现已支持简体中文：菜单、按钮和提示信息。可在“文件 > 首选项 > 常规 > 语言”中选择；选择“自动”时，简体中文系统会自动使用中文。这是首个版本，由 AI 翻译：如有不准确或不自然的地方，欢迎在 GitHub 上告诉我们（issue #175）。用户手册目前仍为英文。

## 1.17.33

**Fixed**
- Right-click menus on the pages follow the Light theme: they were dark gray whatever the theme.

## 1.17.33 (es)

**Correcciones**
- Los menús del clic derecho sobre las páginas siguen el tema Claro: eran gris oscuro con cualquier tema.

## 1.17.33 (it)

**Correzioni**
- I menu del clic destro sulle pagine seguono il tema Chiaro: erano grigio scuro con qualsiasi tema.

## 1.17.32

**New**
- Compress has a Same quality choice: pictures keep their full resolution, and the copy still gets smaller.
- After Compress, the message shows what the copy's size is spent on: pictures (the largest, with their size in pixels and resolution), fonts, page drawing and text, attachments, and offers to open the copy.

**Fixed**
- Compress cuts pictures that show only in part down to the part that shows, so files with captures pasted by earlier versions get much smaller and draw faster.

## 1.17.32 (es)

**Novedades**
- Comprimir tiene la opción Misma calidad: las imágenes conservan toda su resolución, y la copia igualmente queda más pequeña.
- Después de Comprimir, el mensaje muestra en qué se va el tamaño de la copia: imágenes (las más grandes, con su tamaño en píxeles y su resolución), fuentes, dibujo y texto de las páginas, adjuntos, y ofrece abrir la copia.

**Correcciones**
- Comprimir recorta las imágenes que se ven solo en parte a la parte que se ve, así que los archivos con capturas pegadas con versiones anteriores quedan mucho más pequeños y se dibujan más rápido.

## 1.17.32 (it)

**Novità**
- Comprimi ha la scelta Stessa qualità: le immagini mantengono tutta la loro risoluzione, e la copia diventa comunque più piccola.
- Dopo Comprimi, il messaggio mostra in cosa va la dimensione della copia: immagini (le più grandi, con la dimensione in pixel e la risoluzione), caratteri, disegno e testo delle pagine, allegati, e propone di aprire la copia.

**Correzioni**
- Comprimi ritaglia le immagini che si vedono solo in parte alla parte che si vede, così i file con catture incollate con versioni precedenti diventano molto più piccoli e si disegnano più in fretta.
## 1.17.31

**Fixed**
- The Close button of the Batch processing window closes it again (only the window's X did), and so does Escape.
- A numbered dot switched to show a text in Properties now asks for the text, as a new dot does (before, nothing showed until you double-clicked the dot).
- Capture area on a page holding captures pasted by older versions: pasting took up to a minute (1.17.30) and put a copy of the whole scanned sheet in each paste. Now it takes a fraction of a second and keeps only what shows in the box.
- An Area or Volume whose outline crosses itself (a corner dragged over another side) now measures everything it fills; with a cut-out it could come out as 0.

## 1.17.31 (es)

**Corregido**
- El botón Cerrar de la ventana Procesamiento por lotes vuelve a cerrarla (solo lo hacía la X de la ventana), y también Esc.
- Un punto numerado que pase a mostrar un texto en Propiedades ahora pide el texto, como un punto nuevo (antes no se veía nada hasta hacer doble clic en el punto).
- Capturar área en una página con capturas pegadas por versiones anteriores: pegar tardaba hasta un minuto (1.17.30) y ponía una copia de toda la hoja escaneada en cada pegado. Ahora tarda una fracción de segundo y guarda solo lo que se ve en el recuadro.
- Un Área o Volumen cuyo contorno se cruza a sí mismo (una esquina arrastrada sobre otro lado) ahora mide todo lo que rellena; con un recorte podía dar 0.

## 1.17.31 (it)

**Corretto**
- Il pulsante Chiudi della finestra Elaborazione batch la chiude di nuovo (lo faceva solo la X della finestra), e anche Esc.
- Un punto numerato che passa a mostrare un testo in Proprietà ora chiede il testo, come un punto nuovo (prima non si vedeva nulla finché non facevi doppio clic sul punto).
- Cattura area su una pagina con catture incollate da versioni precedenti: incollare richiedeva fino a un minuto (1.17.30) e metteva una copia dell'intero foglio scansionato in ogni incollatura. Ora richiede una frazione di secondo e mantiene solo ciò che si vede nel riquadro.
- Un'Area o un Volume il cui contorno si incrocia (un angolo trascinato sopra un altro lato) ora misura tutto ciò che riempie; con un ritaglio poteva risultare 0.
## 1.17.30

**Fixed**
- Capture area is now instant, even on a large scan: the picture is trimmed to the area in the background, ready by the time you paste.
- A capture pastes exactly what it took: lines stay lines, text stays text (including the searchable text of a scan), and pictures stay pictures.
- Capturing an area that holds earlier pasted captures no longer makes the file or the drawing grow with each round.

## 1.17.30 (es)

**Corregido**
- Capturar área ahora es instantáneo, incluso en un escaneo grande: la imagen se recorta a la zona en segundo plano y está lista cuando pega.
- Una captura pega exactamente lo que tomó: las líneas siguen siendo líneas, el texto sigue siendo texto (incluido el texto buscable de un escaneo) y las imágenes siguen siendo imágenes.
- Capturar una zona con capturas pegadas antes ya no hace crecer el archivo ni el dibujo en cada vuelta.

## 1.17.30 (it)

**Corretto**
- Cattura area ora è immediata, anche su una scansione grande: l'immagine viene ritagliata sull'area in background ed è pronta quando incolli.
- Una cattura incolla esattamente ciò che ha preso: le linee restano linee, il testo resta testo (incluso il testo ricercabile di una scansione) e le immagini restano immagini.
- Catturare un'area con catture incollate in precedenza non fa più crescere il file o il disegno a ogni giro.

## 1.17.29

**New**
- Ctrl+Shift+Z redoes too, as well as Ctrl+Y.

## 1.17.29 (es)

**Novedades**
- Ctrl+Shift+Z también rehace, además de Ctrl+Y.

## 1.17.29 (it)

**Novità**
- Anche Ctrl+Shift+Z ripete, oltre a Ctrl+Y.

## 1.17.28

**New**
- One tool for the page's text: with Edit text (Ctrl+E), click an empty spot to type new text there; click text to select it, double-click to edit it. Add text and its Shift+T are gone. With Edit text picked, Properties shows the font, size and color for new text.
- Text boxes and callouts: right-click > Fit text to box makes the text as large as fits in the box.

**Fixed**
- Fit box to text (right-click, before: Fit to text) now makes the box as narrow as its longest line, not only as tall as its text.
- With the Text box or Callout tool still picked, a click on a text box opens its text to edit; before, a double-click made a second box over it.
- A color picked in the color window's big field (not a swatch) now takes when the color was black; before, it stayed black.

## 1.17.28 (es)

**Novedades**
- Una sola herramienta para el texto de la página: con Editar texto (Ctrl+E), haga clic en un lugar vacío para escribir texto nuevo allí; clic en un texto para seleccionarlo, doble clic para editarlo. Agregar texto y su Shift+T ya no están. Con Editar texto elegida, Propiedades muestra la fuente, el tamaño y el color del texto nuevo.
- Cuadros de texto y llamadas: botón derecho > Ajustar texto al cuadro hace el texto tan grande como quepa en el cuadro.

**Correcciones**
- Ajustar cuadro al texto (botón derecho, antes: Ajustar al texto) ahora hace el cuadro tan angosto como su línea más larga, no solo tan alto como su texto.
- Con la herramienta Cuadro de texto o Llamada todavía elegida, un clic en un cuadro de texto abre su texto para editarlo; antes, un doble clic creaba un segundo cuadro encima.
- Un color elegido en el campo grande de la ventana de colores (no una muestra) ahora se aplica cuando el color era negro; antes seguía negro.

## 1.17.28 (it)

**Novità**
- Un solo strumento per il testo della pagina: con Modifica testo (Ctrl+E), fai clic in un punto vuoto per scrivere lì un testo nuovo; clic su un testo per selezionarlo, doppio clic per modificarlo. Aggiungi testo e il suo Shift+T non ci sono più. Con Modifica testo scelto, Proprietà mostra il carattere, la dimensione e il colore del testo nuovo.
- Caselle di testo e richiami: clic destro > Adatta testo al riquadro rende il testo grande quanto ci sta nel riquadro.

**Correzioni**
- Adatta riquadro al testo (clic destro, prima: Adatta al testo) ora rende il riquadro stretto quanto la sua riga più lunga, non solo alto quanto il testo.
- Con lo strumento Casella di testo o Richiamo ancora scelto, un clic su una casella di testo apre il suo testo per modificarlo; prima, un doppio clic creava una seconda casella sopra.
- Un colore scelto nel campo grande della finestra dei colori (non un campione) ora si applica quando il colore era nero; prima restava nero.

## 1.17.27

**Fixed**
- Capture area no longer slows down with each capture (found by Big Mike). On a scanned drawing, each capture copied the whole sheet and every capture pasted before it, so captures took longer and longer and scrolling lagged. A capture of a scan is now a picture of just that area at the scan's own resolution, as sharp as the scan.
- Pasted captures now go into the page itself instead of being markups: Edit objects moves, resizes or deletes them, and Erase content erases in them. Lines and text you capture paste as lines and text. A capture pasted into the gray beside a page is still a markup there.
- Markups grouped with Arrange > Group now show in captures.

## 1.17.27 (es)

**Correcciones**
- Capturar área ya no se vuelve más lenta con cada captura (lo encontró Big Mike). En un plano escaneado, cada captura copiaba la hoja entera y todas las capturas pegadas antes, así que tardaban cada vez más y el desplazamiento iba lento. Una captura de un escaneo es ahora una imagen solo de esa zona a la resolución del escaneo, tan nítida como el escaneo.
- Las capturas pegadas van ahora dentro de la página misma en lugar de ser marcas: Editar objetos las mueve, cambia de tamaño o elimina, y Borrar contenido borra en ellas. Las líneas y el texto capturados se pegan como líneas y texto. Una captura pegada en el gris junto a una página sigue siendo una marca allí.
- Las marcas agrupadas con Organizar > Agrupar ahora aparecen en las capturas.

## 1.17.27 (it)

**Correzioni**
- Cattura area non rallenta più a ogni cattura (trovato da Big Mike). Su un disegno scansionato, ogni cattura copiava l'intero foglio e tutte le catture incollate prima, quindi le catture richiedevano sempre più tempo e lo scorrimento era lento. Una cattura di una scansione è ora un'immagine solo di quell'area alla risoluzione della scansione, nitida quanto la scansione.
- Le catture incollate ora entrano nella pagina stessa invece di essere annotazioni: Modifica oggetti le sposta, le ridimensiona o le elimina, e Cancella contenuto cancella al loro interno. Linee e testo catturati si incollano come linee e testo. Una cattura incollata nel grigio accanto a una pagina resta lì un'annotazione.
- Le annotazioni raggruppate con Disponi > Raggruppa ora compaiono nelle catture.

## 1.17.26

**Fixed**
- Updated Qt, the library that draws KanzonasPDF's windows and reads pictures, to version 6.12.1, with its security fixes.

## 1.17.26 (es)

**Correcciones**
- Actualizada Qt, la biblioteca que dibuja las ventanas de KanzonasPDF y lee las imágenes, a la versión 6.12.1, con sus correcciones de seguridad.

## 1.17.26 (it)

**Correzioni**
- Aggiornata Qt, la libreria che disegna le finestre di KanzonasPDF e legge le immagini, alla versione 6.12.1, con le sue correzioni di sicurezza.

## 1.17.25

**Fixed**
- Flatten no longer fails with "Edit failed" on a page with grouped redaction marks (Arrange > Group); the marks stay in their group. A markup grouped with a redaction mark is now flattened into the page instead of being deleted.
- Apply selected redactions keeps the other marks in their groups.

## 1.17.25 (es)

**Correcciones**
- Acoplar ya no falla con "No se pudo editar" en una página con marcas de censura agrupadas (Organizar > Agrupar); las marcas siguen en su grupo. Una marca agrupada con una marca de censura ahora se acopla a la página en lugar de borrarse.
- Aplicar las censuras seleccionadas mantiene las demás marcas en sus grupos.

## 1.17.25 (it)

**Correzioni**
- Appiattisci non fallisce più con "Modifica non riuscita" su una pagina con segni di oscuramento raggruppati (Disponi > Raggruppa); i segni restano nel loro gruppo. Un'annotazione raggruppata con un segno di oscuramento ora viene appiattita nella pagina invece di essere cancellata.
- Applica gli oscuramenti selezionati mantiene gli altri segni nei loro gruppi.

## 1.17.24

**Fixed**
- Document properties (title, author, subject, keywords) read correctly after Undo and Redo. In a PDF that had none, a title set and then undone and redone read as empty.

## 1.17.24 (es)

**Correcciones**
- Las propiedades del documento (título, autor, asunto, palabras clave) se leen bien después de Deshacer y Rehacer. En un PDF que no tenía ninguna, un título puesto, deshecho y rehecho se leía vacío.

## 1.17.24 (it)

**Correzioni**
- Le proprietà del documento (titolo, autore, oggetto, parole chiave) si leggono bene dopo Annulla e Ripeti. In un PDF che non ne aveva, un titolo impostato, annullato e ripetuto si leggeva vuoto.

## 1.17.23

**Fixed**
- Numbered dots on pages copied with Duplicate pages, or Copy pages and Paste pages after selected, take the next dot numbers instead of repeating the numbers of the page they copy, as Count markers do since 1.17.22. Pages cut and pasted back keep their numbers.

## 1.17.23 (es)

**Correcciones**
- Los puntos numerados de las páginas copiadas con Duplicar páginas, o con Copiar páginas y Pegar páginas después de las seleccionadas, toman los siguientes números de punto en lugar de repetir los números de la página que copian, como los marcadores de Conteo desde la 1.17.22. Las páginas cortadas y pegadas de nuevo conservan sus números.

## 1.17.23 (it)

**Correzioni**
- I punti numerati delle pagine copiate con Duplica pagine, o con Copia pagine e Incolla pagine dopo quelle selezionate, prendono i numeri successivi dei punti invece di ripetere i numeri della pagina che copiano, come gli indicatori di Conteggio dalla 1.17.22. Le pagine tagliate e incollate di nuovo tengono i loro numeri.

## 1.17.22

**Fixed**
- Count markers on pages copied with Duplicate pages, or Copy pages and Paste pages after selected, take the next numbers of their group instead of repeating the numbers of the page they copy. Pages cut and pasted back keep their numbers.

## 1.17.22 (es)

**Correcciones**
- Los marcadores de Conteo de las páginas copiadas con Duplicar páginas, o con Copiar páginas y Pegar páginas después de las seleccionadas, toman los siguientes números de su grupo en lugar de repetir los números de la página que copian. Las páginas cortadas y pegadas de nuevo conservan sus números.

## 1.17.22 (it)

**Correzioni**
- Gli indicatori di Conteggio delle pagine copiate con Duplica pagine, o con Copia pagine e Incolla pagine dopo quelle selezionate, prendono i numeri successivi del loro gruppo invece di ripetere i numeri della pagina che copiano. Le pagine tagliate e incollate di nuovo tengono i loro numeri.

## 1.17.21

**New**
- Signing as: more than one person can keep a signature here. Each person has their own signature, initials and PIN. Protect > Signing as (also a button on the Protect tab showing who signs) picks the person signing, and Sign, Initials, signature fields, Multi-place and placeholders use theirs. Add a person... adds someone; File > Preferences > You adds, renames and removes people. The signature and initials you already saved stay yours.

## 1.17.21 (es)

**Novedades**
- Firmando como: más de una persona puede guardar su firma aquí. Cada persona tiene su propia firma, iniciales y PIN. Proteger > Firmando como (también un botón en la pestaña Proteger que muestra quién firma) elige a la persona que firma, y Firmar, Iniciales, los campos de firma, Firma o iniciales en varias páginas y los marcadores de posición usan los suyos. Agregar una persona... agrega a alguien; Archivo > Preferencias > Usted agrega, cambia el nombre y quita personas. La firma y las iniciales que ya guardó siguen siendo suyas.

## 1.17.21 (it)

**Novità**
- Firma come: più di una persona può tenere qui la sua firma. Ogni persona ha la sua firma, la sua sigla e il suo PIN. Proteggi > Firma come (anche un pulsante nella scheda Proteggi che mostra chi firma) sceglie la persona che firma, e Firma, Sigla, i campi firma, Firma o sigla in più punti e i segnaposto usano i suoi. Aggiungi una persona... aggiunge qualcuno; File > Preferenze > Utente aggiunge, rinomina e rimuove le persone. La firma e la sigla che hai già salvato restano tue.

## 1.17.20

**New**
- The Tools menu is shorter: Select, Hand, Edit text, Add text and Edit objects stay at the top, and the other tools are grouped in submenus: Markup, Shapes, Measure, Sign, Form fields, Page tools and Drawing. Every tool keeps its shortcut, and the ribbon is unchanged.

## 1.17.20 (es)

**Novedades**
- El menú Herramientas es más corto: Seleccionar, Mano, Editar texto, Agregar texto y Editar objetos siguen arriba, y las demás herramientas se agrupan en submenús: Marcas, Formas, Medir, Firmar, Campos de formulario, Herramientas de página y Dibujo. Cada herramienta mantiene su atajo, y la cinta no cambia.

## 1.17.20 (it)

**Novità**
- Il menu Strumenti è più corto: Seleziona, Mano, Modifica testo, Aggiungi testo e Modifica oggetti restano in alto, e gli altri strumenti sono raggruppati in sottomenu: Annotazioni, Forme, Misure, Firma, Campi modulo, Strumenti pagina e Disegno. Ogni strumento mantiene la sua scorciatoia, e la barra multifunzione non cambia.

## 1.17.19

**Fixed**
- A signature or initials field is signed once. Signing it again (a click with the Hand, a double-click with Select) asks whether to replace what's in it: Yes takes the old signature out and puts the new one in (one Undo brings the old one back), No leaves it as it is. Before, each click added another signature on top.

## 1.17.19 (es)

**Correcciones**
- Un campo de firma o de iniciales se firma una vez. Firmarlo de nuevo (un clic con la Mano, un doble clic con Seleccionar) pregunta si reemplazar lo que tiene: Sí quita la firma anterior y pone la nueva (un Deshacer devuelve la anterior), No lo deja como está. Antes, cada clic agregaba otra firma encima.

## 1.17.19 (it)

**Correzioni**
- Un campo firma o sigla si firma una volta. Firmarlo di nuovo (un clic con la Mano, un doppio clic con Seleziona) chiede se sostituire ciò che contiene: Sì toglie la firma vecchia e mette la nuova (un Annulla riporta quella vecchia), No lo lascia com'è. Prima, ogni clic aggiungeva un'altra firma sopra.

## 1.17.18

**Fixed**
- Selecting on several pages: with Edit objects, the Select tool or the CAD mouse mode, what you selected on one page stays selected when you Ctrl+click or Ctrl+drag a box on another page (in CAD mode, a click or a box). It's outlined in dashed blue there. Delete deletes all of it at once, and one Undo brings it all back; moving, the arrow keys, Copy and Properties work on what's selected on the page you're on. A plain click or Escape starts over.

## 1.17.18 (es)

**Correcciones**
- Seleccionar en varias páginas: con Editar objetos, la herramienta Seleccionar o el modo de mouse CAD, lo seleccionado en una página sigue seleccionado al hacer Ctrl+clic o arrastrar un cuadro con Ctrl en otra página (en el modo CAD, un clic o un cuadro). Allí se muestra con un contorno azul de trazos. Supr lo elimina todo a la vez, y un Deshacer lo devuelve todo; mover, las flechas, Copiar y Propiedades trabajan con lo seleccionado en la página en la que está. Un clic normal o Escape empieza de nuevo.

## 1.17.18 (it)

**Correzioni**
- Selezionare su più pagine: con Modifica oggetti, lo strumento Seleziona o la modalità mouse CAD, ciò che hai selezionato in una pagina resta selezionato quando fai Ctrl+clic o trascini un riquadro con Ctrl in un'altra pagina (in modalità CAD, un clic o un riquadro). Lì appare con un contorno blu tratteggiato. Canc elimina tutto in una volta, e un Annulla riporta tutto; spostare, i tasti freccia, Copia e Proprietà lavorano su ciò che è selezionato nella pagina in cui ti trovi. Un clic normale o Esc ricomincia da capo.

## 1.17.17

**New**
- Form fields fit what's printed: with a form tool, click a printed checkbox (Word's too) and the checkbox field takes its size; click a blank line, box or table cell and a text, dropdown, signature or initials field fills it. A green dashed box shows what a click will make. A drag still makes a field exactly the size you drag.
- The mouse wheel no longer changes dropdowns or number boxes when you scroll over them: it scrolls the window, panel or ribbon they're in. Click them, or use the arrow keys, to change them.

**Fixed**
- Detect form fields: Create fields stopped with "code=8: invalid key in dict" when a field's name had an unclosed bracket (a label like "All to an entity (like a").
- Detect form fields finds the checkboxes of forms made in Word, and the lines with no label of their own under a line it found (an address's second line, the lines of a description). It no longer puts fields over underlined headings, no longer takes "Initial" in "Name (Initial Sole)" as an initials field, gives a row of blanks one height, and names a field after the words on its own line.

## 1.17.17 (es)

**Novedades**
- Los campos de formulario se ajustan a lo impreso: con una herramienta de formulario, haga clic en una casilla impresa (también las de Word) y la casilla toma su tamaño; haga clic en una línea en blanco, un cuadro o una celda de tabla y un campo de texto, lista desplegable, firma o iniciales la llena. Un cuadro verde discontinuo muestra lo que creará el clic. Arrastrando se sigue creando un campo exactamente del tamaño arrastrado.
- La rueda del mouse ya no cambia las listas desplegables ni los cuadros numéricos al desplazarse sobre ellos: desplaza la ventana, el panel o la cinta que los contiene. Haga clic en ellos, o use las teclas de flecha, para cambiarlos.

**Correcciones**
- Detectar campos de formulario: Crear campos se detenía con "code=8: invalid key in dict" cuando el nombre de un campo tenía un paréntesis sin cerrar (una etiqueta como "All to an entity (like a").
- Detectar campos de formulario encuentra las casillas de los formularios hechos en Word, y las líneas sin etiqueta propia bajo una línea que encontró (la segunda línea de una dirección, las líneas de una descripción). Ya no pone campos sobre encabezados subrayados, ya no toma "Initial" de "Name (Initial Sole)" como un campo de iniciales, da a una fila de espacios en blanco una sola altura y nombra cada campo según las palabras de su propia línea.

## 1.17.17 (it)

**Novità**
- I campi modulo si adattano a ciò che è stampato: con uno strumento modulo, fai clic su una casella stampata (anche quelle di Word) e la casella di controllo ne prende la misura; fai clic su una riga vuota, un riquadro o una cella di tabella e un campo di testo, elenco a discesa, firma o sigla la riempie. Un riquadro verde tratteggiato mostra cosa creerà il clic. Trascinando si crea ancora un campo esattamente della misura trascinata.
- La rotellina del mouse non cambia più gli elenchi a discesa o le caselle numeriche quando scorri sopra di essi: scorre la finestra, il pannello o la barra multifunzione che li contiene. Fai clic su di essi, o usa i tasti freccia, per cambiarli.

**Correzioni**
- Rileva campi modulo: Crea campi si fermava con "code=8: invalid key in dict" quando il nome di un campo aveva una parentesi non chiusa (un'etichetta come "All to an entity (like a").
- Rileva campi modulo trova le caselle dei moduli fatti in Word, e le righe senza un'etichetta propria sotto una riga che ha trovato (la seconda riga di un indirizzo, le righe di una descrizione). Non mette più campi sui titoli sottolineati, non prende più "Initial" di "Name (Initial Sole)" per un campo sigla, dà a una fila di spazi vuoti una sola altezza e dà a ogni campo il nome delle parole sulla sua stessa riga.

## 1.17.16

**New**
- The Windows program, its Explorer add-on and the setup are code-signed: Windows shows Keith Lyding as the publisher. SmartScreen may still warn for a while, until Windows has seen enough people run it safely.

## 1.17.16 (es)

**Novedades**
- El programa para Windows, su complemento del Explorador y el instalador tienen firma de código: Windows muestra a Keith Lyding como editor. SmartScreen todavía puede advertir durante un tiempo, hasta que Windows haya visto que suficientes personas lo ejecutan sin problemas.

## 1.17.16 (it)

**Novità**
- Il programma per Windows, la sua estensione di Esplora file e il programma di installazione hanno la firma del codice: Windows mostra Keith Lyding come editore. SmartScreen può ancora avvisare per un po', finché Windows non avrà visto abbastanza persone eseguirlo senza problemi.

## 1.17.15

**New**
- Form fields: Ctrl+click selects more than one, and Align and Distribute line them up.
- Copy and Paste work on form fields: Paste makes new fields of the same kind and settings where the mouse is (before, Copy took the page's content under the field instead). Cut removes them.
- Scan: each printer is listed once, with a dropdown of the ways to reach it (AirScan, Windows' WSD, the Windows driver) and "(recommended)" on the best. The way your last scan worked is recommended next time.
- Scan: a page that takes a while shows how long it has been going.
- Save is grayed out while there's nothing to save.

**Fixed**
- Tab goes through a form's fields with the Hand or Select even after a click on a toolbar or ribbon button, and Space ticks the checkbox it reaches.
- With Edit objects or the CAD mouse mode, a click on a form field lying on the page's text selects the field, not the text under it.

## 1.17.15 (es)

**Novedades**
- Campos de formulario: Ctrl+clic selecciona más de uno, y Alinear y Distribuir los alinean.
- Copiar y Pegar funcionan con los campos de formulario: Pegar crea campos nuevos del mismo tipo y con los mismos ajustes donde está el puntero (antes, Copiar tomaba el contenido de la página bajo el campo). Cortar los quita.
- Escanear: cada impresora aparece una sola vez, con una lista desplegable de las formas de llegar a ella (AirScan, WSD de Windows, el controlador de Windows) y "(recomendado)" en la mejor. La forma con la que funcionó su último escaneo se recomienda la próxima vez.
- Escanear: una página que tarda muestra cuánto tiempo lleva.
- Guardar aparece atenuado mientras no hay nada que guardar.

**Correcciones**
- Tab recorre los campos de un formulario con la Mano o Seleccionar aun después de un clic en un botón de la barra de herramientas o de la cinta, y Espacio marca la casilla a la que llega.
- Con Editar objetos o el modo de mouse CAD, un clic en un campo de formulario que está sobre el texto de la página selecciona el campo, no el texto de debajo.

## 1.17.15 (it)

**Novità**
- Campi modulo: Ctrl+clic ne seleziona più di uno, e Allinea e Distribuisci li allineano.
- Copia e Incolla funzionano sui campi modulo: Incolla crea campi nuovi dello stesso tipo e con le stesse impostazioni dove si trova il puntatore (prima Copia prendeva il contenuto della pagina sotto il campo). Taglia li toglie.
- Scansione: ogni stampante compare una sola volta, con un elenco a discesa dei modi per raggiungerla (AirScan, WSD di Windows, il driver di Windows) e "(consigliato)" sul migliore. Il modo con cui ha funzionato l'ultima scansione viene consigliato la volta successiva.
- Scansione: una pagina che richiede tempo mostra da quanto tempo dura.
- Salva è in grigio quando non c'è niente da salvare.

**Correzioni**
- Tab scorre i campi di un modulo con la Mano o Seleziona anche dopo un clic su un pulsante della barra degli strumenti o della barra multifunzione, e Spazio spunta la casella raggiunta.
- Con Modifica oggetti o la modalità mouse CAD, un clic su un campo modulo che sta sul testo della pagina seleziona il campo, non il testo sotto.

## 1.17.14

**Fixed**
- On a form made in Word, moving or editing text on a line with checkboxes could turn the boxes into the letter "q" and shift them over. The boxes stay boxes now.

## 1.17.14 (es)

**Correcciones**
- En un formulario hecho en Word, mover o editar texto en una línea con casillas podía convertir las casillas en la letra "q" y desplazarlas. Ahora las casillas siguen siendo casillas.

## 1.17.14 (it)

**Correzioni**
- In un modulo creato in Word, spostare o modificare il testo su una riga con caselle di controllo poteva trasformare le caselle nella lettera "q" e spostarle. Ora le caselle restano caselle.

## 1.17.13

**New**
- An arrow at the right end of the document tabs lists every open document: pick one to show it, however many are open (thanks @cloydcc-dev).

**Fixed**
- The ribbon's Find box: its up and down arrows could be cut off after the window was maximized, until it was resized again.

## 1.17.13 (es)

**Novedades**
- Una flecha en el extremo derecho de las pestañas de documentos muestra la lista de todos los documentos abiertos: elija uno para verlo, por muchos que haya (gracias, @cloydcc-dev).

**Correcciones**
- El cuadro Buscar de la cinta: sus flechas de subir y bajar podían quedar cortadas después de maximizar la ventana, hasta volver a cambiar su tamaño.

## 1.17.13 (it)

**Novità**
- Una freccia all'estremità destra delle schede dei documenti elenca tutti i documenti aperti: scegline uno per mostrarlo, per quanti ce ne siano (grazie, @cloydcc-dev).

**Correzioni**
- La casella Trova della barra multifunzione: le sue frecce su e giù potevano restare tagliate dopo aver ingrandito la finestra, fino al ridimensionamento successivo.

## 1.17.12

**Fixed**
- In the CAD mouse mode, form fields (a signature field too) light up as a box or lasso is drawn, as the rest it takes does: a green crossing one lights a field it touches, a blue window one a field wholly inside it.

## 1.17.12 (es)

**Correcciones**
- En el modo de mouse CAD, los campos de formulario (también un campo de firma) se resaltan mientras se dibuja un recuadro o lazo, como lo demás que toma: uno verde de captura resalta un campo que toca, uno azul de ventana un campo que queda entero dentro.

## 1.17.12 (it)

**Correzioni**
- Nella modalità mouse CAD, i campi modulo (anche un campo firma) si evidenziano mentre disegni un riquadro o un lazo, come il resto che prende: uno verde interseca evidenzia un campo che tocca, uno blu finestra un campo interamente al suo interno.

## 1.17.11

**Fixed**
- A selection box now takes the form fields in it, a signature field too, and Delete takes them away with the rest: with Select, with Edit objects, and in the CAD mouse mode (window or crossing box, or lasso).

## 1.17.11 (es)

**Correcciones**
- Un recuadro de selección ahora toma los campos de formulario que abarca, también un campo de firma, y Supr los quita junto con lo demás: con Seleccionar, con Editar objetos y en el modo de mouse CAD (recuadro de ventana o de captura, o lazo).

## 1.17.11 (it)

**Correzioni**
- Un riquadro di selezione ora prende i campi modulo che contiene, anche un campo firma, e Canc li toglie insieme al resto: con Seleziona, con Modifica oggetti e nella modalità mouse CAD (riquadro finestra o interseca, o lazo).

## 1.17.10

**Fixed**
- A form field just placed, a signature field too, is selected, so the Delete key takes it away again; and any field can be deleted with any tool: right-click it > Delete field. With the Select tool, a click selects a signature or initials field (Delete takes it away) and a double-click signs it. Edit objects and the CAD mouse mode select a field with a click too. Before, none of them selected it, so it couldn't be deleted.

## 1.17.10 (es)

**Correcciones**
- Un campo de formulario recién colocado, también un campo de firma, queda seleccionado, así que la tecla Supr lo vuelve a quitar; y cualquier campo se puede eliminar con cualquier herramienta: clic derecho en él > Eliminar campo. Con la herramienta Seleccionar, un clic selecciona un campo de firma o de iniciales (Supr lo quita) y un doble clic lo firma. Editar objetos y el modo de mouse CAD también seleccionan un campo con un clic. Antes, ninguno lo seleccionaba, así que no se podía eliminar.

## 1.17.10 (it)

**Correzioni**
- Un campo modulo appena inserito, anche un campo firma, resta selezionato, quindi il tasto Canc lo toglie di nuovo; e qualsiasi campo si può eliminare con qualsiasi strumento: clic con il tasto destro > Elimina campo. Con lo strumento Seleziona, un clic seleziona un campo firma o iniziali (Canc lo toglie) e un doppio clic lo firma. Anche Modifica oggetti e la modalità mouse CAD selezionano un campo con un clic. Prima nessuno lo selezionava, quindi non si poteva eliminare.

## 1.17.9

**New**
- The page thumbnails in the Pages panel now grow when you make the panel wider (up to 600 pixels wide, drawn sharp at their new size) and shrink when you make it narrower. Before, they stopped growing at a small size.

## 1.17.9 (es)

**Novedades**
- Las miniaturas del panel Páginas ahora crecen al ensanchar el panel (hasta 600 píxeles de ancho, dibujadas nítidas en su nuevo tamaño) y se reducen al estrecharlo. Antes dejaban de crecer en un tamaño pequeño.

## 1.17.9 (it)

**Novità**
- Le miniature del pannello Pagine ora crescono quando allarghi il pannello (fino a 600 pixel di larghezza, disegnate nitide nella nuova dimensione) e si riducono quando lo restringi. Prima smettevano di crescere a una dimensione piccola.

## 1.17.8

**New**
- Edit text now works like text boxes in PowerPoint: a click selects the text as one piece, pressing and dragging moves it, and Copy, Cut, Paste, Duplicate and Delete work on it (also from the right-click menu). Double-click the text to type in it (Alt+double-click edits one line).

## 1.17.8 (es)

**Novedades**
- Editar texto ahora funciona como los cuadros de texto de PowerPoint: un clic selecciona el texto como una sola pieza, presionar y arrastrar lo mueve, y Copiar, Cortar, Pegar, Duplicar y Eliminar funcionan con él (también desde el menú contextual). Haga doble clic en el texto para escribir en él (Alt+doble clic edita una línea).

## 1.17.8 (it)

**Novità**
- Modifica testo ora funziona come le caselle di testo di PowerPoint: un clic seleziona il testo come un unico pezzo, premere e trascinare lo sposta, e Copia, Taglia, Incolla, Duplica ed Elimina funzionano su di esso (anche dal menu del pulsante destro). Fai doppio clic sul testo per scriverci (Alt+doppio clic modifica una riga).

## 1.17.7

**Fixed**
- Add text: a font picked in Properties while you type now changes the words in the box (the selected ones, or all of them), and the text is written in it. Before, the text kept the font the box opened with.
- Text moved with Edit objects now moves as itself while you drag it, and its old spot is empty. Before, an empty outline moved and the text stayed behind until you let go, so it looked copied.

**New**
- The Add text and Edit text boxes are see-through: the page's lines and text under them show while you type, so you can line the words up. Edit text hides the words being changed under its box.

## 1.17.7 (es)

**Correcciones**
- Agregar texto: una fuente elegida en Propiedades mientras escribe ahora cambia las palabras del cuadro (las seleccionadas, o todas) y el texto se escribe con ella. Antes, el texto conservaba la fuente con la que se abrió el cuadro.
- El texto movido con Editar objetos ahora se mueve tal cual mientras lo arrastra, y su lugar anterior queda vacío. Antes se movía un contorno vacío y el texto se quedaba atrás hasta soltarlo, como si se hubiera copiado.

**Novedades**
- Los cuadros de Agregar texto y Editar texto son transparentes: las líneas y el texto de la página debajo se ven mientras escribe, para alinear las palabras. Editar texto oculta bajo su cuadro las palabras que se están cambiando.

## 1.17.7 (it)

**Correzioni**
- Aggiungi testo: un carattere scelto in Proprietà mentre si scrive ora cambia le parole nel riquadro (quelle selezionate, o tutte) e il testo viene scritto con quel carattere. Prima il testo manteneva il carattere con cui si era aperto il riquadro.
- Il testo spostato con Modifica oggetti ora si sposta così com'è mentre lo si trascina, e il suo punto di partenza resta vuoto. Prima si spostava un contorno vuoto e il testo restava indietro finché non lo si rilasciava, come se fosse copiato.

**Novità**
- I riquadri di Aggiungi testo e Modifica testo sono trasparenti: le linee e il testo della pagina sotto si vedono mentre si scrive, per allineare le parole. Modifica testo nasconde sotto il riquadro le parole che si stanno cambiando.

## 1.17.6

**Fixed**
- Taking Bold (or Italic) off the page's own text in Properties now works when the text is written in a bold (italic) font that has no regular version on the computer. Before, the text stayed bold.

## 1.17.6 (es)

**Correcciones**
- Quitar la negrita (o la cursiva) del texto propio de la página en Propiedades ahora funciona cuando el texto está escrito en una fuente negrita (cursiva) que no tiene versión normal en el equipo. Antes, el texto seguía en negrita.

## 1.17.6 (it)

**Correzioni**
- Togliere il grassetto (o il corsivo) dal testo della pagina in Proprietà ora funziona quando il testo è scritto in un font grassetto (corsivo) che non ha una versione normale sul computer. Prima, il testo restava in grassetto.

## 1.17.5

**Fixed**
- Updated PyMuPDF, the library that reads and writes PDFs, to version 2.2, with its fixes for damaged and unusual files.

## 1.17.5 (es)

**Correcciones**
- Actualizada PyMuPDF, la biblioteca que lee y escribe los PDF, a la versión 2.2, con sus correcciones para archivos dañados o poco comunes.

## 1.17.5 (it)

**Correzioni**
- Aggiornata PyMuPDF, la libreria che legge e scrive i PDF, alla versione 2.2, con le sue correzioni per file danneggiati o insoliti.

## 1.17.4

**Fixed**
- Underline, strikethrough and the other text styles given in Properties to the page's own text read back right where the same words lie on top of themselves in a smaller size, such as two rows of leader dots in a table of contents. Before, the restyled text could show as not underlined and stay selected as the other row.

## 1.17.4 (es)

**Correcciones**
- El subrayado, el tachado y los demás estilos dados en Propiedades al texto propio de la página se leen bien donde las mismas palabras están encima de sí mismas en un tamaño menor, como dos filas de puntos guía en un índice. Antes, el texto cambiado podía aparecer sin subrayar y quedar seleccionada la otra fila.

## 1.17.4 (it)

**Correzioni**
- Sottolineato, barrato e gli altri stili dati in Proprietà al testo della pagina si rileggono bene dove le stesse parole stanno sopra sé stesse in una dimensione minore, come due file di puntini guida in un indice. Prima, il testo modificato poteva risultare non sottolineato e restare selezionata l'altra fila.

## 1.17.3

**Fixed**
- A page given a see-through blend, such as a highlight made part of the page, is exported to images, shown in Presentation and searched by Find similar and OCR exactly as it looks once saved and opened again. Before it was saved, its colors could come out a shade off.

## 1.17.3 (es)

**Correcciones**
- Una página con una mezcla transparente, como un resaltado convertido en parte de la página, se exporta a imágenes, se muestra en la Presentación y la recorren Buscar similares y el OCR exactamente como se ve una vez guardada y abierta de nuevo. Antes de guardarla, sus colores podían salir con un tono de diferencia.

## 1.17.3 (it)

**Correzioni**
- Una pagina con una fusione trasparente, come un'evidenziazione resa parte della pagina, viene esportata in immagini, mostrata nella Presentazione e letta da Trova simili e dall'OCR esattamente come appare una volta salvata e riaperta. Prima di salvarla, i suoi colori potevano uscire di una sfumatura diversi.

## 1.17.2

**Fixed**
- Changing the style of the page's text (Properties with text selected in Edit objects) no longer takes away other text lying past the page's edge within the changed lines.
- Properties shows Underline and Strikethrough for page text whose line runs into other text on the same line, such as a legend's line made bigger. It showed them off.
- Text restyled where a copy of it lies (two legends placed on top of each other) stays selected afterwards, and Properties shows its new style. The copy's lines were selected in its place.

## 1.17.2 (es)

**Correcciones**
- Cambiar el estilo del texto de la página (Propiedades con texto seleccionado en Editar objetos) ya no quita otro texto situado más allá del borde de la página dentro de las líneas cambiadas.
- Propiedades muestra Subrayado y Tachado del texto de la página cuya línea llega hasta otro texto en la misma línea, como una línea de una leyenda agrandada. Los mostraba desactivados.
- El texto cuyo estilo se cambia donde hay una copia suya (dos leyendas colocadas una sobre otra) sigue seleccionado después, y Propiedades muestra su nuevo estilo. Se seleccionaban en su lugar las líneas de la copia.

## 1.17.2 (it)

**Correzioni**
- Cambiare lo stile del testo della pagina (Proprietà con testo selezionato in Modifica oggetti) non toglie più altro testo che si trova oltre il bordo della pagina all'interno delle righe cambiate.
- Proprietà mostra Sottolinea e Barrato del testo della pagina la cui riga arriva fino ad altro testo sulla stessa riga, come una riga di una legenda ingrandita. Li mostrava disattivati.
- Il testo a cui si cambia lo stile dove c'è una sua copia (due legende messe una sopra l'altra) resta selezionato dopo, e Proprietà mostra il suo nuovo stile. Al suo posto venivano selezionate le righe della copia.

## 1.17.1

**Fixed**
- Moving the page's text with the arrow keys is one Undo step for the whole series, even when each press takes a while (a big page or a slow computer). It could become two.
- Text lying on other text, both struck through, shows Strikethrough in Properties. The text underneath took the strikethrough line on top of it as its own, and the text on top read back as not struck through.

## 1.17.1 (es)

**Correcciones**
- Mover el texto de la página con las flechas es un solo paso de Deshacer para toda la serie, aunque cada pulsación tarde un poco (una página grande o un equipo lento). Podía convertirse en dos.
- El texto que está sobre otro texto, ambos tachados, muestra Tachado en Propiedades. El texto de debajo tomaba como propia la línea de tachado del de encima, y el de encima se leía como no tachado.

## 1.17.1 (it)

**Correzioni**
- Spostare il testo della pagina con i tasti freccia è un solo passaggio di Annulla per tutta la serie, anche quando ogni pressione richiede un po' di tempo (una pagina grande o un computer lento). Poteva diventarne due.
- Il testo che sta sopra altro testo, entrambi barrati, mostra Barrato in Proprietà. Il testo sotto prendeva come propria la linea di barratura di quello sopra, e quello sopra risultava non barrato.

## 1.17

**New**
- Find similar (Measure tab, More group): drag a box around one symbol, such as a light fixture or an outlet, and KanzonasPDF finds its matches on the page or on every page and places a Count marker on each, as one step you can check and undo.
- The Drawing tab: lines, arrows, polylines, polygons, rectangles, ellipses, circles, arcs, clouds and pen strokes drawn into the page itself, on their own layer (KanzonasPDF drawing), instead of as markups. Edit objects changes them afterwards, and Convert to drawing turns shape and line markups into drawing.
- Side panels: Pages, Bookmarks, Layers, Objects, Sets, Properties, the Tool chest and the Markups list can be open at once, stacked on the left or the right, with handles to resize them. Drag a panel by its title to the other side.
- CAD mode works by clicks: click what's selected to pick it up and click again to put it down; click a grip, move, and click again; the Pen and the highlight tools go from one click to the next. Nothing needs the button held. Preferences > Mouse > Click, move, click off gives the drags back.
- Callouts can have more than one leader: right-click a selected callout > Add leader. Each one has the first one's arrowhead, and its end has a grip. Remove leader takes one off.
- Arrowhead size for the drawing's own lines (Edit objects) and for the Drawing tab's lines, as markups have.

**Fixed**
- A callout's fill opacity makes its box see-through. With a closed arrowhead, it made the arrowhead see-through instead.
- A line of the drawing given arrowheads in Properties keeps them, and Properties shows them, after To back, To front, Forward or Backward.
- In CAD mode, a big sheet's snap points and outlines are made ready again after the mouse button was let go outside the window. They could wait for good.

## 1.17 (es)

**Novedades**
- Buscar similares (pestaña Medir, grupo Más): arrastre un cuadro alrededor de un símbolo, como una luminaria o un enchufe, y KanzonasPDF encuentra sus coincidencias en la página o en todas las páginas y coloca un marcador de Conteo en cada una, en un solo paso que puede revisar y deshacer.
- La pestaña Dibujo: líneas, flechas, polilíneas, polígonos, rectángulos, elipses, círculos, arcos, nubes y trazos de pluma dibujados en la propia página, en su propia capa (KanzonasPDF drawing), en lugar de como marcas. Editar objetos los cambia después, y Convertir en dibujo convierte las marcas de formas y líneas en dibujo.
- Paneles laterales: Páginas, Marcadores, Capas, Objetos, Conjuntos, Propiedades, la Caja de herramientas y la Lista de marcas pueden estar abiertos a la vez, apilados a la izquierda o a la derecha, con tiradores para cambiar su tamaño. Arrastre un panel por su título al otro lado.
- El modo CAD funciona con clics: haga clic en lo seleccionado para tomarlo y haga clic de nuevo para soltarlo; haga clic en un pinzamiento, mueva y haga clic otra vez; el Lápiz y las herramientas de resaltado van de un clic al siguiente. Nada necesita mantener el botón presionado. Desactivar Preferencias > Mouse > Clic, mover, clic devuelve los arrastres.
- Las llamadas pueden tener más de una línea guía: clic derecho en una llamada seleccionada > Agregar línea guía. Cada una lleva la punta de flecha de la primera, y su extremo tiene un pinzamiento. Quitar línea guía quita una.
- Tamaño de punta de flecha para las líneas del propio dibujo (Editar objetos) y para las líneas de la pestaña Dibujo, como ya tienen las marcas.

**Correcciones**
- La opacidad del relleno de una llamada hace transparente su cuadro. Con una punta de flecha cerrada, hacía transparente la punta en su lugar.
- Una línea del dibujo con puntas de flecha puestas en Propiedades las conserva, y Propiedades las muestra, después de Al fondo, Al frente, Adelante o Atrás.
- En el modo CAD, los puntos de referencia y los contornos de un plano grande vuelven a prepararse después de soltar el botón del mouse fuera de la ventana. Podían quedarse esperando para siempre.

## 1.17 (it)

**Novità**
- Trova simili (scheda Misure, gruppo Altro): trascina un riquadro attorno a un simbolo, come un apparecchio di illuminazione o una presa, e KanzonasPDF trova le sue corrispondenze nella pagina o in tutte le pagine e mette un marcatore di Conteggio su ciascuna, in un solo passaggio che puoi controllare e annullare.
- La scheda Disegno: linee, frecce, polilinee, poligoni, rettangoli, ellissi, cerchi, archi, nuvole e tratti di penna disegnati nella pagina stessa, su un livello proprio (KanzonasPDF drawing), invece che come annotazioni. Modifica oggetti li cambia dopo, e Converti in disegno trasforma le annotazioni di forme e linee in disegno.
- Pannelli laterali: Pagine, Segnalibri, Livelli, Oggetti, Raccolte, Proprietà, la Cassetta degli attrezzi e l'Elenco annotazioni possono essere aperti insieme, impilati a sinistra o a destra, con maniglie per ridimensionarli. Trascina un pannello per il titolo sull'altro lato.
- La modalità CAD funziona con i clic: fai clic su ciò che è selezionato per prenderlo e fai clic di nuovo per posarlo; fai clic su un grip, sposta e fai clic ancora; la Penna e gli strumenti di evidenziazione vanno da un clic al successivo. Niente richiede di tenere premuto il pulsante. Disattivare Preferenze > Mouse > Clic, sposta, clic riporta i trascinamenti.
- I richiami possono avere più di una linea guida: clic destro su un richiamo selezionato > Aggiungi linea guida. Ognuna ha la punta di freccia della prima, e la sua estremità ha un grip. Rimuovi linea guida ne toglie una.
- Dimensione punta di freccia per le linee del disegno stesso (Modifica oggetti) e per le linee della scheda Disegno, come già hanno le annotazioni.

**Correzioni**
- L'opacità del riempimento di un richiamo rende trasparente il suo riquadro. Con una punta di freccia chiusa, rendeva trasparente la punta invece.
- Una linea del disegno a cui sono state date punte di freccia in Proprietà le mantiene, e Proprietà le mostra, dopo In fondo, In cima, Avanti o Indietro.
- In modalità CAD, i punti di aggancio e i contorni di una tavola grande vengono di nuovo preparati dopo aver rilasciato il pulsante del mouse fuori dalla finestra. Potevano restare in attesa per sempre.

## 1.16.4

**New**
- Fill opacity: text boxes, callouts, rectangles, ellipses, polygons, clouds and Area, Perimeter and Volume measurements have a Fill opacity in Properties. The fill can be see-through while the outline and the text stay solid, and other PDF viewers show it too.
- Arrowhead size: lines, arrows, polylines, arcs, curves, callouts and dimensions have an Arrowhead size in Properties, from 25% to 500%, so a thin line can have big arrowheads.
- Colors: the color window shows your recent colors and the colors already used in the open document. One click picks one.
- Grouping the drawing's own objects on big CAD sheets (Edit objects > Group): objects on different layers can be one group, each keeping its layer (turning a layer off still hides just its own objects); a selected group shows as one box, and Properties says Group (n objects). It's much faster: a fork truck of 216 shapes on a 174,000-object sheet groups in under half a second (it took 4.6 s), and dragging a group no longer stutters.

**Fixed**
- The page's text moved with the arrow keys to just after other text in the same style stays selected (it was unselected after the first press).
- A tab moved to a window of its own (View > Move tab to new window) leaves nothing behind when that window is closed in the classic layout.

## 1.16.4 (es)

**Novedades**
- Opacidad del relleno: los cuadros de texto, llamadas, rectángulos, elipses, polígonos, nubes y las mediciones de Área, Perímetro y Volumen tienen una Opacidad del relleno en Propiedades. El relleno puede ser transparente mientras el contorno y el texto siguen sólidos, y otros visores de PDF también lo muestran.
- Tamaño de punta de flecha: las líneas, flechas, polilíneas, arcos, curvas, llamadas y cotas tienen un Tamaño de punta de flecha en Propiedades, del 25% al 500%, para que una línea fina pueda tener puntas de flecha grandes.
- Colores: la ventana de color muestra sus colores recientes y los colores que ya usa el documento abierto. Un clic elige uno.
- Agrupar los objetos del propio dibujo en planos CAD grandes (Editar objetos > Agrupar): objetos de capas distintas pueden ser un grupo, cada uno con su capa (al ocultar una capa se ocultan solo sus objetos); un grupo seleccionado se muestra como un solo cuadro, y Propiedades indica Grupo (n objetos). Es mucho más rápido: una carretilla elevadora de 216 formas en un plano de 174.000 objetos se agrupa en menos de medio segundo (tardaba 4,6 s), y arrastrar un grupo ya no va a saltos.

**Correcciones**
- El texto de la página movido con las flechas justo detrás de otro texto del mismo estilo sigue seleccionado (se deseleccionaba tras la primera pulsación).
- Una pestaña pasada a una ventana propia (Ver > Mover pestaña a una nueva ventana) no deja nada atrás al cerrar esa ventana con la disposición clásica.

## 1.16.4 (it)

**Novità**
- Opacità del riempimento: caselle di testo, richiami, rettangoli, ellissi, poligoni, nuvole e le misure di Area, Perimetro e Volume hanno un'Opacità del riempimento in Proprietà. Il riempimento può essere trasparente mentre il contorno e il testo restano pieni, e anche gli altri visualizzatori PDF lo mostrano.
- Dimensione punta di freccia: linee, frecce, polilinee, archi, curve, richiami e quote hanno una Dimensione punta di freccia in Proprietà, dal 25% al 500%, così una linea sottile può avere punte di freccia grandi.
- Colori: la finestra dei colori mostra i colori recenti e quelli già usati nel documento aperto. Un clic ne sceglie uno.
- Raggruppare gli oggetti del disegno stesso su tavole CAD grandi (Modifica oggetti > Raggruppa): oggetti su livelli diversi possono essere un gruppo, ciascuno con il proprio livello (spegnendo un livello si nascondono solo i suoi oggetti); un gruppo selezionato si mostra come un solo riquadro, e Proprietà indica Gruppo (n oggetti). È molto più veloce: un carrello elevatore di 216 forme su una tavola di 174.000 oggetti si raggruppa in meno di mezzo secondo (ci voleva 4,6 s), e trascinare un gruppo non va più a scatti.

**Correzioni**
- Il testo della pagina spostato con i tasti freccia subito dopo altro testo dello stesso stile resta selezionato (veniva deselezionato dopo la prima pressione).
- Una scheda spostata in una finestra propria (Visualizza > Sposta scheda in una nuova finestra) non lascia nulla quando quella finestra viene chiusa con il layout classico.

## 1.16.3

**New**
- Wall area from a length: give a Length or Polylength measurement a Height in Properties, and it shows the wall area too (length × height), for drywall, paint, insulation or masonry. The Measurement summary and the Excel takeoff list it as a Wall area.
- Crop pages: the box snaps to the page's corners and edges with Snap to page on (and to the grid and objects, as shapes do).
- Print: the paper size is on the Print window (the printer's own sizes; Page setup is for the margins), and each document remembers what it was last printed with: printer, paper, copies, pages and the other settings.
- Drops and rises on runs: right-click near a point of a Polylength measurement > Add drop or rise..., for conduit, wire and pipe runs. Its total includes the vertical runs the plan doesn't show; each drop is named at its point, and the Measurement summary, the Excel takeoff and legends count the total.
- A quantity per count, and waste: for a Count group, Properties > Quantities and waste... sets what each counted item stands for (each fixture = 2 boxes + 1 whip, with their units) and a waste percent; lengths, areas and volumes have their own Waste / extra. The Measurement summary and the Excel takeoff show the counts, the resulting quantities and the quantities with waste.
- Slope for roof areas: type a pitch (6:12, or 30°) in an Area measurement's Slope in Properties, and it shows, sums and exports the sloped area, for roofing and framing.

**Fixed**
- Callouts made in another program (Bluebeam, Acrobat): changing their text size or resizing their box sent their arrow to the corner of the page; they're now read as callouts and their arrows stay where they point.
- The page's text moved together with a markup by the arrow keys stays selected when it reaches other text (it was unselected after the first press).
- Properties for the page's own text show its strikethrough and underline also when other, smaller text crosses the same line (they read as missing).
- Mac: when GitHub has no Mac free to build a version, it goes out without the Mac download; KanzonasPDF on a Mac tells you only about versions that have one.

## 1.16.3 (es)

**Novedades**
- Área de muro desde una longitud: dé a una medición de Longitud o Longitud de polilínea una Altura en Propiedades, y muestra también el área del muro (longitud × altura), para paneles de yeso, pintura, aislamiento o mampostería. El Resumen de mediciones y la medición en Excel la muestran como Área de muro.
- Recortar páginas: el cuadro se ajusta a las esquinas y bordes de la página con Ajustar a la página activado (y a la cuadrícula y los objetos, como las formas).
- Imprimir: el tamaño del papel está en la ventana Imprimir (los tamaños de la impresora; Configurar página es para los márgenes), y cada documento recuerda con qué se imprimió la última vez: impresora, papel, copias, páginas y los demás ajustes.
- Bajadas y subidas en recorridos: clic derecho cerca de un punto de una medición de Longitud de polilínea > Agregar bajada o subida..., para recorridos de tubo, cable y tubería. Su total incluye los tramos verticales que el plano no muestra; cada bajada se nombra en su punto, y el Resumen de mediciones, la medición en Excel y las leyendas cuentan el total.
- Una cantidad por conteo, y desperdicio: para un grupo de Conteo, Propiedades > Cantidades y desperdicio... define lo que representa cada elemento contado (cada aparato = 2 cajas + 1 latiguillo, con sus unidades) y un porcentaje de desperdicio; las longitudes, áreas y volúmenes tienen su propio Desperdicio / extra. El Resumen de mediciones y la medición en Excel muestran los conteos, las cantidades resultantes y las cantidades con desperdicio.
- Pendiente para áreas de cubierta: escriba una pendiente (6:12, o 30°) en la Pendiente de una medición de Área en Propiedades, y muestra, suma y exporta el área inclinada, para cubiertas y estructura.

**Correcciones**
- Llamadas hechas en otro programa (Bluebeam, Acrobat): cambiar el tamaño del texto o del cuadro mandaba su flecha a la esquina de la página; ahora se leen como llamadas y sus flechas se quedan donde apuntan.
- El texto de la página movido junto con una marca con las flechas sigue seleccionado al llegar a otro texto (se deseleccionaba tras la primera pulsación).
- Las Propiedades del texto de la página muestran el tachado y el subrayado también cuando otro texto, más pequeño, cruza la misma línea (antes aparecían como ausentes).
- Mac: cuando GitHub no tiene un Mac libre para crear una versión, esta sale sin la descarga para Mac; KanzonasPDF en un Mac solo avisa de las versiones que la tienen.

## 1.16.3 (it)

**Novità**
- Area della parete da una lunghezza: dai a una misura di Lunghezza o Lunghezza polilinea un'Altezza in Proprietà, e mostra anche l'area della parete (lunghezza × altezza), per cartongesso, pittura, isolamento o muratura. Il Riepilogo misure e il computo in Excel la elencano come Area parete.
- Ritaglia pagine: il riquadro si aggancia agli angoli e ai bordi della pagina con Aggancia alla pagina attivo (e alla griglia e agli oggetti, come le forme).
- Stampa: il formato della carta è nella finestra Stampa (i formati della stampante; Imposta pagina è per i margini), e ogni documento ricorda con cosa è stato stampato l'ultima volta: stampante, carta, copie, pagine e le altre impostazioni.
- Discese e risalite sui percorsi: clic destro vicino a un punto di una misura di Lunghezza polilinea > Aggiungi discesa o risalita..., per percorsi di tubi, cavi e tubazioni. Il totale comprende i tratti verticali che la pianta non mostra; ogni discesa è indicata al suo punto, e il Riepilogo misure, il computo in Excel e le legende contano il totale.
- Una quantità per conteggio, e sfrido: per un gruppo di Conteggio, Proprietà > Quantità e sfrido... imposta cosa rappresenta ogni elemento contato (ogni apparecchio = 2 scatole + 1 cavo, con le loro unità) e una percentuale di sfrido; lunghezze, aree e volumi hanno il proprio Sfrido / extra. Il Riepilogo misure e il computo in Excel mostrano i conteggi, le quantità risultanti e le quantità con lo sfrido.
- Pendenza per le aree di copertura: digita una pendenza (6:12, o 30°) nella Pendenza di una misura di Area in Proprietà, e mostra, somma ed esporta l'area inclinata, per coperture e carpenteria.

**Correzioni**
- Richiami fatti in un altro programma (Bluebeam, Acrobat): cambiare la dimensione del testo o del riquadro mandava la freccia nell'angolo della pagina; ora sono letti come richiami e le frecce restano dove puntano.
- Il testo della pagina spostato insieme a un'annotazione con i tasti freccia resta selezionato quando arriva su altro testo (veniva deselezionato dopo la prima pressione).
- Le Proprietà del testo della pagina mostrano barrato e sottolineato anche quando altro testo, più piccolo, attraversa la stessa riga (prima risultavano assenti).
- Mac: quando GitHub non ha un Mac libero per creare una versione, questa esce senza il download per Mac; KanzonasPDF su un Mac avvisa solo delle versioni che lo hanno.

## 1.16.2

**New**
- Measurement summary > Export Excel...: the whole takeoff as an Excel workbook, grouped by sheet, by space and by kind or Count group, with quantities, units and subtotals, and every measurement on its own row (the start of a bill of quantities). Export CSV... stays.

**Fixed**
- With hundreds of markups selected, the page draws their outlines four times faster.

## 1.16.2 (es)

**Novedades**
- Resumen de mediciones > Exportar Excel...: toda la medición como un libro de Excel, agrupada por plano, por espacio y por tipo o grupo de Recuento, con cantidades, unidades y subtotales, y cada medición en su propia fila (el comienzo de un presupuesto de cantidades). Exportar CSV... se mantiene.

**Correcciones**
- Con cientos de marcas seleccionadas, la página dibuja sus contornos cuatro veces más rápido.

## 1.16.2 (it)

**Novità**
- Riepilogo misure > Esporta Excel...: tutto il computo come cartella di lavoro Excel, raggruppato per tavola, per spazio e per tipo o gruppo di Conteggio, con quantità, unità e subtotali, e ogni misura su una riga (l'inizio di un computo metrico). Esporta CSV... resta.

**Correzioni**
- Con centinaia di annotazioni selezionate, la pagina disegna i loro contorni quattro volte più in fretta.

## 1.16.1

**New**
- Cut-outs: take openings out of an Area or Volume measurement (a stair shaft from a floor, windows and doors from a wall, a column from a slab) with Measure > Cut-out. The measurement shows its net area or volume, and the Measurement summary and legends total the net values.

**Fixed**
- Text running past the edge of a page (a label on a page cropped close) kept the letters beyond the edge when edited or restyled; they were deleted.
- Underline and strikethrough on text starting with a space (a contents row's dot leader) now show as on in Properties.

## 1.16.1 (es)

**Novedades**
- Recortes: quite aberturas de una medición de Área o Volumen (el hueco de una escalera de un piso, ventanas y puertas de un muro, una columna de una losa) con Medir > Recorte. La medición muestra su área o volumen neto, y el Resumen de mediciones y las leyendas suman los valores netos.

**Correcciones**
- El texto que pasa del borde de una página (una etiqueta en una página recortada muy justa) conserva las letras de más allá del borde al editarlo o cambiar su estilo; se borraban.
- El subrayado y el tachado en texto que empieza con un espacio (la línea de puntos de un índice) ahora aparecen activados en Propiedades.

## 1.16.1 (it)

**Novità**
- Ritagli: togli aperture da una misura di Area o Volume (il vano di una scala da un solaio, finestre e porte da una parete, un pilastro da una soletta) con Misure > Ritaglio. La misura mostra l'area o il volume netto, e il Riepilogo misure e le legende sommano i valori netti.

**Correzioni**
- Il testo che va oltre il bordo di una pagina (un'etichetta su una pagina ritagliata stretta) mantiene le lettere oltre il bordo quando lo modifichi o ne cambi lo stile; venivano cancellate.
- Sottolineatura e barrato su testo che inizia con uno spazio (i puntini di un indice) ora risultano attivi in Proprietà.

## 1.16

**New**
- Markup or page content: Properties shows which one you're changing or about to add, a markup on top of the page or the page's own content, and every tool's tooltip says it too.
- The page's own text in Properties: select it with Edit objects and change its font, size, bold, italic, underline, strikethrough, color and background there. While editing text, Properties has all of them too.
- Text background: highlight words in the page itself, as a highlighter pen on paper, as against the Highlight markup on top. It moves and rewraps with its words.

**Fixed**
- Text moved or recolored with Edit objects kept its underline and strikethrough (they were lost, and their lines stayed where the text had been).
- An underline on diagonal text (a watermark) was drawn as a large square over the word; diagonal text now gets no underline.
- Text stamped twice in the same place (a watermark): moving or recoloring one copy no longer takes the other away.

## 1.16 (es)

**Novedades**
- Marca o contenido de la página: Propiedades muestra cuál está cambiando o va a agregar, una marca encima de la página o el contenido propio de la página, y la descripción de cada herramienta también lo dice.
- El texto propio de la página en Propiedades: selecciónelo con Editar objetos y cambie allí su fuente, tamaño, negrita, cursiva, subrayado, tachado, color y fondo. Al editar texto, Propiedades también los tiene todos.
- Fondo del texto: resalte palabras en la propia página, como un marcador sobre papel, a diferencia de la marca de Resaltar que queda encima. Se mueve y se reajusta con sus palabras.

**Correcciones**
- El texto movido o con otro color en Editar objetos conserva su subrayado y su tachado (se perdían, y sus líneas quedaban donde había estado el texto).
- Un subrayado en texto en diagonal (una marca de agua) se dibujaba como un cuadrado grande sobre la palabra; el texto en diagonal ya no lleva subrayado.
- Texto estampado dos veces en el mismo lugar (una marca de agua): mover o cambiar el color de una copia ya no quita la otra.

## 1.16 (it)

**Novità**
- Annotazione o contenuto della pagina: Proprietà mostra quale stai cambiando o stai per aggiungere, un'annotazione sopra la pagina o il contenuto della pagina stessa, e lo dice anche la descrizione di ogni strumento.
- Il testo della pagina in Proprietà: selezionalo con Modifica oggetti e cambia lì il font, la dimensione, il grassetto, il corsivo, la sottolineatura, il barrato, il colore e lo sfondo. Mentre modifichi il testo, Proprietà li ha tutti.
- Sfondo del testo: evidenzia parole nella pagina stessa, come un evidenziatore sulla carta, a differenza dell'annotazione Evidenzia che sta sopra. Si sposta e va a capo con le sue parole.

**Correzioni**
- Il testo spostato o ricolorato con Modifica oggetti mantiene sottolineatura e barrato (si perdevano, e le loro linee restavano dov'era il testo).
- Una sottolineatura su testo in diagonale (una filigrana) veniva disegnata come un grande quadrato sulla parola; il testo in diagonale ora non ha sottolineatura.
- Testo timbrato due volte nello stesso punto (una filigrana): spostare o ricolorare una copia non toglie più l'altra.

## 1.15.21

**New**
- Lines you draw (Line, Arrow, Polyline, Arc, Curve): in Properties, an arrowhead at the start and at the end, each of its own kind, so a line can point both ways; a middle arrow; and a line style: solid, dashed, dotted or dash-dot.
- The drawing's own lines (Edit objects, CAD mode): Line color, Fill color, Line style and arrowheads at the start, end and middle, in Properties next to Line width. The arrowheads become part of the line and move with it.

**Fixed**
- Line width for the drawing's own lines: the arrows and a typed number now change it (it went back to the old width).
- Rotate by: the number now shows how far the selection has turned, so the arrows step it 5° at a time, instead of going back to 0 after each turn.

## 1.15.21 (es)

**Novedades**
- Las líneas que dibuja (Línea, Flecha, Polilínea, Arco, Curva): en Propiedades, una punta de flecha al inicio y otra al final, cada una de su propio tipo, para que una línea pueda apuntar en ambos sentidos; una flecha central; y un estilo de línea: continua, discontinua, punteada o raya y punto.
- Las líneas propias del dibujo (Editar objetos, modo CAD): Color de línea, Color de relleno, Estilo de línea y puntas de flecha al inicio, al final y en el centro, en Propiedades junto a Grosor de línea. Las puntas de flecha pasan a formar parte de la línea y se mueven con ella.

**Correcciones**
- Grosor de línea en las líneas propias del dibujo: las flechas y un número escrito ahora lo cambian (volvía al grosor anterior).
- Girar: el número ahora muestra cuánto ha girado la selección, así que las flechas lo cambian de 5° en 5°, en vez de volver a 0 tras cada giro.

## 1.15.21 (it)

**Novità**
- Le linee che disegni (Linea, Freccia, Polilinea, Arco, Curva): nelle Proprietà, una punta di freccia all'inizio e una alla fine, ciascuna del proprio tipo, così una linea può puntare in entrambi i sensi; una freccia centrale; e uno stile linea: continua, tratteggiata, punteggiata o tratto-punto.
- Le linee del disegno stesso (Modifica oggetti, modalità CAD): Colore linea, Colore riempimento, Stile linea e punte di freccia all'inizio, alla fine e al centro, nelle Proprietà accanto a Spessore linea. Le punte di freccia diventano parte della linea e si spostano con essa.

**Correzioni**
- Spessore linea per le linee del disegno stesso: le frecce e un numero digitato ora lo cambiano (tornava allo spessore precedente).
- Ruota di: il numero ora mostra di quanto è ruotata la selezione, così le frecce lo cambiano di 5° alla volta, invece di tornare a 0 dopo ogni rotazione.

## 1.15.20

**Fixed**
- Text added and saved, then another line in the same font added later: recoloring, moving or editing that line could make it disappear. It now keeps its letters.

## 1.15.20 (es)

**Correcciones**
- Texto añadido y guardado, y luego otra línea en la misma fuente añadida más tarde: cambiar el color, mover o editar esa línea podía hacerla desaparecer. Ahora conserva sus letras.

## 1.15.20 (it)

**Correzioni**
- Testo aggiunto e salvato, poi un'altra riga nello stesso carattere aggiunta in seguito: cambiare il colore, spostare o modificare quella riga poteva farla sparire. Ora mantiene le sue lettere.
## 1.15.19

**New**
- View > Show line weights: turn it off to draw every line thin on screen, as CAD programs do with line weights hidden. Printing, export and the file keep the real line widths. Also in Preferences and under the arrow of the View tab's Display group. Thanks to @cloydcc-dev for the suggestion.
- Properties > Line width for the drawing's own lines (Edit objects, CAD mode): see the width of the selected lines and type a new one.

## 1.15.19 (es)

**Novedades**
- Ver > Mostrar grosores de línea: desactívelo para dibujar cada línea fina en pantalla, como hacen los programas de CAD con los grosores de línea ocultos. La impresión, la exportación y el archivo conservan los anchos de línea reales. También en Preferencias y en la flecha del grupo Visualización de la pestaña Ver. Gracias a @cloydcc-dev por la sugerencia.
- Propiedades > Grosor de línea para las líneas propias del dibujo (Editar objetos, modo CAD): vea el grosor de las líneas seleccionadas y escriba uno nuevo.

## 1.15.19 (it)

**Novità**
- Visualizza > Mostra spessori di linea: disattivalo per disegnare ogni linea sottile sullo schermo, come fanno i programmi CAD con gli spessori di linea nascosti. Stampa, esportazione e file mantengono le larghezze reali delle linee. Anche nelle Preferenze e nella freccia del gruppo Visualizzazione della scheda Visualizza. Grazie a @cloydcc-dev per il suggerimento.
- Proprietà > Spessore linea per le linee del disegno stesso (Modifica oggetti, modalità CAD): vedi lo spessore delle linee selezionate e digitane uno nuovo.

## 1.15.18

**Fixed**
- The page list keeps the thumbnails of your open documents when you switch tabs: only documents open in a tab count toward its limit.

## 1.15.18 (es)

**Correcciones**
- La lista de páginas conserva las miniaturas de sus documentos abiertos al cambiar de pestaña: solo cuentan para su límite los documentos abiertos en una pestaña.

## 1.15.18 (it)

**Correzioni**
- L'elenco delle pagine conserva le miniature dei documenti aperti quando cambi scheda: solo i documenti aperti in una scheda contano per il suo limite.

## 1.15.17

**Fixed**
- A crash that could happen while a background task was running (scanning, finding scanners, recognizing text, exporting, comparing documents) after you had closed a window or dialog.

## 1.15.17 (es)

**Correcciones**
- Un cierre inesperado que podía ocurrir mientras una tarea en segundo plano estaba en curso (escanear, buscar escáneres, reconocer texto, exportar, comparar documentos) después de cerrar una ventana o un cuadro de diálogo.

## 1.15.17 (it)

**Correzioni**
- Un arresto anomalo che poteva verificarsi mentre un'attività in background era in corso (scansione, ricerca degli scanner, riconoscimento del testo, esportazione, confronto di documenti) dopo aver chiuso una finestra o una finestra di dialogo.

## 1.15.16

**Changed**
- Undo now keeps your last 100 steps (it kept 30).

## 1.15.16 (es)

**Cambios**
- Deshacer ahora conserva sus últimos 100 pasos (conservaba 30).

## 1.15.16 (it)

**Modifiche**
- Annulla ora conserva gli ultimi 100 passaggi (ne conservava 30).

## 1.15.15

**Fixed**
- Numbered dots: a setting changed in Properties while you place dots (such as Number inside the dot) now goes to the next dots. Before, it changed only the dot just placed, and the next one went back to the old setting.
- The number inside a filled dot is drawn in the text color you choose. Ticking Number inside the dot on a filled dot makes black text white, and you can pick any color.

**Changed**
- The Dot tool is now called Numbered dot, and its tooltip says each click places the next number. To count items by group with totals, use Count.

## 1.15.15 (es)

**Correcciones**
- Puntos numerados: un ajuste cambiado en Propiedades mientras coloca puntos (como Número dentro del punto) ahora se aplica a los puntos siguientes. Antes solo cambiaba el punto recién colocado, y el siguiente volvía al ajuste anterior.
- El número dentro de un punto relleno se dibuja en el color de texto que elija. Al marcar Número dentro del punto en un punto relleno, el texto negro pasa a blanco, y puede elegir cualquier color.

**Cambios**
- La herramienta Punto ahora se llama Punto numerado, y su descripción dice que cada clic coloca el número siguiente. Para contar elementos por grupo con totales, use Conteo.

## 1.15.15 (it)

**Correzioni**
- Punti numerati: un'impostazione cambiata in Proprietà mentre metti i punti (come Numero dentro il punto) ora vale per i punti successivi. Prima cambiava solo il punto appena messo, e il successivo tornava all'impostazione precedente.
- Il numero dentro un punto pieno è disegnato nel colore del testo che scegli. Spuntando Numero dentro il punto su un punto pieno, il testo nero diventa bianco, e puoi scegliere qualsiasi colore.

**Modifiche**
- Lo strumento Punto ora si chiama Punto numerato, e la sua descrizione dice che ogni clic mette il numero successivo. Per contare elementi per gruppo con i totali, usa Conteggio.

## 1.15.14

**Fixed**
- A rare crash when the Scan window was closed while it was still looking for scanners or talking to one.

## 1.15.14 (es)

**Correcciones**
- Un cierre inesperado poco frecuente al cerrar la ventana Escanear mientras aún buscaba escáneres o se comunicaba con uno.

## 1.15.14 (it)

**Correzioni**
- Una chiusura improvvisa rara chiudendo la finestra Scansiona mentre stava ancora cercando gli scanner o comunicando con uno.

## 1.15.13

**Fixed**
- A selected Count marker now shows a dashed box around it and its number: before, nothing showed it was selected. A selection's outline is drawn blue over white, so it shows on blue markups too. Thanks to @cloydcc-dev for reporting it.

## 1.15.13 (es)

**Correcciones**
- Un marcador de Conteo seleccionado ahora muestra un recuadro discontinuo alrededor de él y de su número: antes, nada indicaba que estaba seleccionado. El contorno de una selección se dibuja en azul sobre blanco, para que se vea también sobre marcas azules. Gracias a @cloydcc-dev por informarlo.

## 1.15.13 (it)

**Correzioni**
- Un indicatore di Conteggio selezionato ora mostra un riquadro tratteggiato attorno a sé e al suo numero: prima, nulla indicava che era selezionato. Il contorno di una selezione è disegnato in blu su bianco, così si vede anche sulle annotazioni blu. Grazie a @cloydcc-dev per la segnalazione.

## 1.15.12

**Fixed**
- Zooming in the middle of drawing a polygon (or a polyline or a measurement) moved what was drawn so far: it now stays where you clicked.
- Holding Shift while dragging a corner of a polygon now keeps both of its sides straight: near a square corner it lands there, and elsewhere it slides along a straight side, making it longer or shorter. Before, only one side was kept straight.

## 1.15.12 (es)

**Correcciones**
- Hacer zoom mientras dibujaba un polígono (o una polilínea o una medición) movía lo ya dibujado: ahora se queda donde hizo clic.
- Mantener Shift al arrastrar un vértice de un polígono ahora mantiene rectos sus dos lados: cerca de una esquina en ángulo recto se coloca allí, y en otro lugar se desliza sobre un lado recto, alargándolo o acortándolo. Antes solo un lado quedaba recto.

## 1.15.12 (it)

**Correzioni**
- Lo zoom mentre si disegnava un poligono (o una polilinea o una misura) spostava quanto già disegnato: ora resta dove hai fatto clic.
- Tenere premuto Shift mentre trascini un vertice di un poligono ora mantiene dritti entrambi i lati: vicino a un angolo retto si posiziona lì, altrove scorre lungo un lato dritto, allungandolo o accorciandolo. Prima solo un lato restava dritto.

## 1.15.11

**New**
- Ctrl+W closes the tab (Ctrl+F4 still does too). If the document has unsaved changes, KanzonasPDF asks first.

## 1.15.11 (es)

**Novedades**
- Ctrl+W cierra la pestaña (Ctrl+F4 también sigue haciéndolo). Si el documento tiene cambios sin guardar, KanzonasPDF pregunta antes.

## 1.15.11 (it)

**Novità**
- Ctrl+W chiude la scheda (anche Ctrl+F4 continua a farlo). Se il documento ha modifiche non salvate, KanzonasPDF chiede prima.

## 1.15.10

**New**
- Back and Forward: the arrows beside Undo and Redo, Alt+Left / Alt+Right, View > Go to, or right-click the page. They take you back to where you were before a link, a bookmark, Go to page or a search, also in another document (opened again if you closed it).
- Ctrl+middle-click a link to open its place in a new tab (view only) or in the split view, without leaving where you are. KanzonasPDF asks which the first time; Preferences > Mouse changes it.
- The Hand only views now: it's always a hand, moves the page, follows links and fills in forms, and never selects or changes anything. Use Select (V) to select text and markups.
- Hold Space and drag to move the page with any tool.

**Fixed**
- A link to a page sometimes showed the bottom of that page and mostly the next one: links through named destinations, and links to sheets turned a quarter, now land where they say.
- A rare crash when changing the theme (View > Theme) soon after closing a dialog.

## 1.15.10 (es)

**Novedades**
- Atrás y Adelante: las flechas junto a Deshacer y Rehacer, Alt+Left / Alt+Right, Ver > Ir a, o clic derecho en la página. Lo llevan de vuelta a donde estaba antes de un vínculo, un marcador, Ir a la página o una búsqueda, también en otro documento (que se abre de nuevo si lo cerró).
- Ctrl+clic central en un vínculo abre su lugar en una pestaña nueva (de solo lectura) o en la vista dividida, sin dejar donde está. KanzonasPDF pregunta cuál la primera vez; Preferencias > Mouse lo cambia.
- La Mano ahora solo sirve para ver: siempre es una mano, mueve la página, sigue vínculos y rellena formularios, y nunca selecciona ni cambia nada. Use Seleccionar (V) para seleccionar texto y marcas.
- Mantenga presionada la barra espaciadora y arrastre para mover la página con cualquier herramienta.

**Correcciones**
- Un vínculo a una página a veces mostraba el final de esa página y casi toda la siguiente: los vínculos a destinos con nombre y a hojas giradas un cuarto de vuelta ahora llevan a donde indican.
- Un cierre inesperado poco frecuente al cambiar el tema (Ver > Tema) poco después de cerrar un cuadro de diálogo.

## 1.15.10 (it)

**Novità**
- Indietro e Avanti: le frecce accanto ad Annulla e Ripeti, Alt+Left / Alt+Right, Visualizza > Vai a, o clic destro sulla pagina. Ti riportano dov'eri prima di un collegamento, un segnalibro, Vai a pagina o una ricerca, anche in un altro documento (riaperto se l'avevi chiuso).
- Ctrl+clic centrale su un collegamento ne apre il punto in una nuova scheda (di sola lettura) o nella vista divisa, senza lasciare il punto in cui sei. KanzonasPDF chiede quale la prima volta; Preferenze > Mouse lo cambia.
- La Mano ora serve solo a guardare: è sempre una mano, sposta la pagina, segue i collegamenti e compila i moduli, e non seleziona né cambia mai nulla. Usa Seleziona (V) per selezionare testo e annotazioni.
- Tieni premuta la barra spaziatrice e trascina per spostare la pagina con qualsiasi strumento.

**Correzioni**
- Un collegamento a una pagina a volte mostrava il fondo di quella pagina e quasi tutta la successiva: i collegamenti a destinazioni con nome e ai fogli ruotati di un quarto di giro ora portano dove indicano.
- Una chiusura improvvisa rara cambiando il tema (Visualizza > Tema) poco dopo aver chiuso una finestra di dialogo.

## 1.15.9

**New**
- Count: set it up in Properties before you click. Pick or type a Group (Smoke detectors, Speakers...), start a New count (Count 2, Count 3... beginning at 1, each in a color of its own), and choose the Layer its markers go on. Going back to a group gives the next markers its color, size and layer. Properties shows the next marker's number while you click.
- Count: Keep the numbers in order (on unless you switch it off): deleting a marker numbers the rest of its group 1, 2, 3... again, so there are no gaps. Select a marker to change its group or number; right-click > Renumber group closes old gaps.
- Count: Properties says when a group's numbers have gaps or repeats (for example after a marker was deleted in another PDF viewer), with a Renumber button beside it.

**Fixed**
- The Count tool's group couldn't be changed: every marker went into "Count 1".

**Thanks** to @cloydcc-dev for asking for all of this (#107).

## 1.15.9 (es)

**Novedades**
- Conteo: prepárelo en Propiedades antes de hacer clic. Elija o escriba un Grupo (Detectores de humo, Altavoces...), empiece un Nuevo conteo (Conteo 2, Conteo 3... desde el 1, cada uno con su propio color) y elija la Capa en la que van sus marcadores. Al volver a un grupo, los siguientes marcadores toman su color, tamaño y capa. Propiedades muestra el número del siguiente marcador mientras hace clic.
- Conteo: Mantener los números en orden (activado salvo que lo desactive): al eliminar un marcador, los demás de su grupo se numeran de nuevo 1, 2, 3..., sin huecos. Seleccione un marcador para cambiar su grupo o su número; clic derecho > Renumerar el grupo cierra los huecos que ya había.
- Conteo: Propiedades avisa cuando los números de un grupo tienen huecos o repetidos (por ejemplo, después de eliminar un marcador en otro visor de PDF), con un botón Renumerar al lado.

**Correcciones**
- No se podía cambiar el grupo de la herramienta Conteo: todos los marcadores iban a "Count 1".

**Gracias** a @cloydcc-dev por pedir todo esto (#107).

## 1.15.9 (it)

**Novità**
- Conteggio: preparalo in Proprietà prima di fare clic. Scegli o scrivi un Gruppo (Rilevatori di fumo, Altoparlanti...), inizia un Nuovo conteggio (Conteggio 2, Conteggio 3... a partire da 1, ognuno con un colore suo) e scegli il Livello su cui vanno i suoi indicatori. Tornando a un gruppo, i prossimi indicatori prendono il suo colore, la sua dimensione e il suo livello. Proprietà mostra il numero del prossimo indicatore mentre fai clic.
- Conteggio: Mantieni i numeri in ordine (attivo a meno che non lo disattivi): eliminando un indicatore, gli altri del suo gruppo vengono numerati di nuovo 1, 2, 3..., senza buchi. Seleziona un indicatore per cambiarne il gruppo o il numero; clic destro > Rinumera il gruppo chiude i buchi già presenti.
- Conteggio: Proprietà avvisa quando i numeri di un gruppo hanno buchi o ripetizioni (per esempio dopo aver eliminato un indicatore in un altro visualizzatore PDF), con un pulsante Rinumera accanto.

**Correzioni**
- Il gruppo dello strumento Conteggio non si poteva cambiare: tutti gli indicatori andavano in "Count 1".

**Grazie** a @cloydcc-dev per aver chiesto tutto questo (#107).

## 1.15.8

**Fixed**
- Selecting text shows the text cursor (not in the CAD mouse mode). The Hand tool's pointer is now the arrow until it's over text, where it becomes the text cursor: drag from text to select it, as in Adobe Acrobat; drag anywhere else to move the page. To have the Hand only move the page, switch off "Dragging from text with the Hand selects the text" in Preferences > Mouse.
- In the Standard (Select) mouse mode nothing drags the page any more: picking the Hand there gives Select. Hold the mouse wheel down to move the page, or switch to the Hand mouse mode.

## 1.15.8 (es)

**Correcciones**
- Al seleccionar texto se ve el cursor de texto (no en el modo del mouse CAD). El puntero de la herramienta Mano ahora es la flecha hasta que pasa sobre el texto, donde se convierte en el cursor de texto: arrastre desde el texto para seleccionarlo, como en Adobe Acrobat; arrastre en cualquier otro lugar para mover la página. Para que la Mano solo mueva la página, desactive "Arrastrar desde el texto con la Mano selecciona el texto" en Preferencias > Mouse.
- En el modo del mouse Estándar (Seleccionar) ya nada arrastra la página: elegir la Mano allí da Seleccionar. Mantenga presionada la rueda del mouse para mover la página, o cambie al modo del mouse Mano.

## 1.15.8 (it)

**Correzioni**
- Quando selezioni il testo compare il cursore di testo (non nella modalità del mouse CAD). Il puntatore dello strumento Mano ora è la freccia finché non passa sopra il testo, dove diventa il cursore di testo: trascina dal testo per selezionarlo, come in Adobe Acrobat; trascina in qualsiasi altro punto per spostare la pagina. Perché la Mano sposti soltanto la pagina, disattiva "Trascinare dal testo con la Mano seleziona il testo" in Preferenze > Mouse.
- Nella modalità del mouse Standard (Seleziona) niente trascina più la pagina: scegliere la Mano lì dà Seleziona. Tieni premuta la rotellina del mouse per spostare la pagina, oppure passa alla modalità del mouse Mano.

## 1.15.7

**Fixed**
- Outlook shows PDF attachments in its preview again. KanzonasPDF no longer puts in a PDF previewer of its own, which Outlook couldn't use; previews come from Windows' own PDF previewer, as before 1.14.1. File Explorer still shows KanzonasPDF's page thumbnails.

## 1.15.7 (es)

**Correcciones**
- Outlook vuelve a mostrar los PDF adjuntos en su vista previa. KanzonasPDF ya no añade un visor de PDF propio, que Outlook no podía usar; las vistas previas las da el visor de PDF de Windows, como antes de la 1.14.1. El Explorador de archivos sigue mostrando las miniaturas de página de KanzonasPDF.

## 1.15.7 (it)

**Correzioni**
- Outlook mostra di nuovo i PDF allegati nella sua anteprima. KanzonasPDF non aggiunge più un visualizzatore PDF suo, che Outlook non poteva usare; le anteprime vengono dal visualizzatore PDF di Windows, come prima della 1.14.1. Esplora file mostra ancora le miniature delle pagine di KanzonasPDF.

## 1.15.6

**New**
- Properties shows the rotation of the page's own pictures and groups: type an angle to turn one to it. For lines and shapes, Rotate by turns them by the degrees typed.

**Fixed**
- Snapping now finds a picture's corners, edge middles and center, so a CAD command's base point can be a picture's corner.

## 1.15.6 (es)

**Novedades**
- Propiedades muestra la rotación de las imágenes y los grupos propios de la página: escriba un ángulo para girar uno hasta él. Para líneas y formas, Girar las gira los grados escritos.

**Correcciones**
- El ajuste ahora encuentra las esquinas, los puntos medios de los bordes y el centro de una imagen, así que el punto base de un comando CAD puede ser la esquina de una imagen.

## 1.15.6 (it)

**Novità**
- Proprietà mostra la rotazione delle immagini e dei gruppi della pagina: digita un angolo per ruotarne uno fino a quello. Per linee e forme, Ruota di le ruota dei gradi digitati.

**Correzioni**
- L'aggancio ora trova gli angoli, i punti medi dei lati e il centro di un'immagine, così il punto base di un comando CAD può essere l'angolo di un'immagine.

## 1.15.5

**Fixed**
- Windows: Update now could quit without updating once File Explorer had shown a PDF thumbnail (Windows kept a file in use in its "COM Surrogate"). The setup now closes it, and if an update ever doesn't finish, KanzonasPDF tells you the next time it starts.

## 1.15.5 (es)

**Correcciones**
- Windows: Actualizar ahora podía cerrarse sin actualizar después de que el Explorador mostrara la miniatura de un PDF (Windows mantenía un archivo en uso en su "COM Surrogate"). Ahora el instalador lo cierra, y si alguna vez una actualización no termina, KanzonasPDF se lo dice la próxima vez que se inicia.

## 1.15.5 (it)

**Correzioni**
- Windows: Aggiorna ora poteva chiudersi senza aggiornare dopo che Esplora file aveva mostrato la miniatura di un PDF (Windows teneva un file in uso nel suo "COM Surrogate"). Ora il programma di installazione lo chiude, e se un aggiornamento non si completa, KanzonasPDF te lo dice al successivo avvio.

## 1.15.4

**New**
- Edit objects (and CAD mode): turn the page's own pictures, shapes and groups by dragging the round handle above them (Shift for 15° steps), or right-click > Rotate by an angle... and type the degrees.

## 1.15.4 (es)

**Novedades**
- Editar objetos (y el modo CAD): gire las imágenes, formas y grupos propios de la página arrastrando el controlador redondo que tienen encima (Shift para pasos de 15°), o haga clic con el botón derecho > Girar un ángulo... y escriba los grados.

## 1.15.4 (it)

**Novità**
- Modifica oggetti (e la modalità CAD): ruota le immagini, le forme e i gruppi della pagina trascinando la maniglia rotonda sopra di essi (Shift per passi di 15°), o fai clic con il tasto destro > Ruota di un angolo... e digita i gradi.

## 1.15.3

**New**
- The Image tool takes SVG drawings. They go into the page as real lines and shapes, so they stay sharp at any zoom, and Edit objects moves, resizes or ungroups them.
- CAD mode: hold Shift or Ctrl while clicking a command's point to keep it straight across or straight up and down from the point before, for example a level or upright mirror line.

**Fixed**
- CAD mode: Mirror's "delete the originals?" (and Align's "scale it?") now takes a typed Yes or No, or just Y or N. Enter alone still means No.

## 1.15.3 (es)

**Novedades**
- La herramienta Imagen acepta dibujos SVG. Entran en la página como líneas y formas reales, así que se ven nítidos con cualquier zoom, y Editar objetos los mueve, cambia de tamaño o desagrupa.
- Modo CAD: mantenga presionada Mayús o Ctrl al hacer clic en el punto de un comando para que quede justo en horizontal o en vertical respecto al punto anterior, por ejemplo un eje de simetría horizontal o vertical.

**Correcciones**
- Modo CAD: «¿eliminar los originales?» de Simetría (y «¿escalarlo?» de Alinear) ahora acepta Sí o No escritos, o solo S o N. Enter solo sigue siendo No.

## 1.15.3 (it)

**Novità**
- Lo strumento Immagine accetta disegni SVG. Entrano nella pagina come linee e forme vere, quindi restano nitidi a qualsiasi zoom, e Modifica oggetti li sposta, ridimensiona o separa.
- Modalità CAD: tieni premuto Maiusc o Ctrl mentre fai clic sul punto di un comando per tenerlo esattamente in orizzontale o in verticale rispetto al punto precedente, per esempio una linea di specchiatura orizzontale o verticale.

**Correzioni**
- Modalità CAD: «eliminare gli originali?» di Specchia (e «scalarlo?» di Allinea) ora accetta Sì o No digitati, o solo S o N. Invio da solo significa ancora No.

## 1.15.2

**Fixed**
- Inserting, deleting and moving pages no longer pauses to tidy up memory when it doesn't need to. With a large drawing open or after a long session, that pause could take a second or more.

## 1.15.2 (es)

**Correcciones**
- Insertar, eliminar y mover páginas ya no se detiene a ordenar la memoria cuando no hace falta. Con un dibujo grande abierto o después de una sesión larga, esa pausa podía durar un segundo o más.

## 1.15.2 (it)

**Correzioni**
- Inserire, eliminare e spostare pagine non si ferma più a riordinare la memoria quando non serve. Con un disegno grande aperto o dopo una sessione lunga, quella pausa poteva durare un secondo o più.

## 1.15.1

**Fixed**
- CAD mode: Escape now always unselects everything, also right after you type a letter for the command line or click empty space to start a selection box.
- Align to first selected (and to last selected) now goes by the order you selected things in. Before, it used the order they were drawn in the file, and markups always counted before the page's own objects.

## 1.15.1 (es)

**Correcciones**
- Modo CAD: Escape ahora siempre quita toda la selección, también justo después de escribir una letra para la línea de comandos o de hacer clic en un espacio vacío para empezar un cuadro de selección.
- Alinear con la primera seleccionada (y con la última) ahora sigue el orden en que seleccionó los elementos. Antes usaba el orden en que estaban dibujados en el archivo, y las marcas siempre contaban antes que los objetos propios de la página.

## 1.15.1 (it)

**Correzioni**
- Modalità CAD: Esc ora annulla sempre tutta la selezione, anche subito dopo aver scritto una lettera per la riga di comando o aver fatto clic su uno spazio vuoto per iniziare un riquadro di selezione.
- Allinea alla prima selezionata (e all'ultima) ora segue l'ordine in cui hai selezionato gli elementi. Prima usava l'ordine in cui erano disegnati nel file, e le annotazioni contavano sempre prima degli oggetti della pagina.

## 1.15

**New**
- Change the colors of the page's own drawing and text: with Edit objects (or in CAD mode), select shapes or text, right-click and choose Line color, Fill color or Text color. Each word keeps its font and style, and Ctrl+Z undoes it in one step.
- A version that was never released on its own now has its notes included in the next one, so the update box shows everything that changed.

## 1.15 (es)

**Novedades**
- Cambie los colores del dibujo y el texto propios de la página: con Editar objetos (o en el modo CAD), seleccione formas o texto, haga clic con el botón derecho y elija Color de línea, Color de relleno o Color del texto. Cada palabra conserva su fuente y su estilo, y Ctrl+Z lo deshace en un solo paso.
- Una versión que nunca se publicó por separado ahora incluye sus notas en la siguiente, para que el cuadro de actualización muestre todo lo que cambió.

## 1.15 (it)

**Novità**
- Cambia i colori del disegno e del testo propri della pagina: con Modifica oggetti (o in modalità CAD), seleziona forme o testo, fai clic con il tasto destro e scegli Colore linea, Colore riempimento o Colore testo. Ogni parola mantiene il suo carattere e il suo stile, e Ctrl+Z lo annulla in un solo passo.
- Una versione che non è mai stata pubblicata da sola ora ha le sue note incluse nella successiva, così la finestra degli aggiornamenti mostra tutto ciò che è cambiato.

## 1.14.2

**Fixed**
- The Pages panel's lock button shows a lock icon that follows the light or dark theme, instead of an emoji.
- Behind the scenes: a cleanup of the program's code, found by the new check for leftovers and sloppy code (nothing else changes in how it works).

## 1.14.2 (es)

**Correcciones**
- El botón de bloqueo del panel Páginas muestra un icono de candado que sigue el tema claro u oscuro, en lugar de un emoji.
- Internamente: una limpieza del código del programa, encontrada por la nueva comprobación de restos y código descuidado (nada más cambia en su funcionamiento).

## 1.14.2 (it)

**Correzioni**
- Il pulsante di blocco del pannello Pagine mostra un'icona a lucchetto che segue il tema chiaro o scuro, al posto di un'emoji.
- Dietro le quinte: una pulizia del codice del programma, trovata dal nuovo controllo di residui e codice trascurato (nient'altro cambia nel suo funzionamento).

## 1.14.1

**New**
- Windows File Explorer shows a PDF's first page as its thumbnail, instead of the KanzonasPDF icon, and its pages in the Preview pane (Alt+P), once KanzonasPDF is your default PDF app. A PDF with a password keeps the icon. Folders you've already opened may show icons until Windows redraws them (or clear "Thumbnails" in Disk Cleanup).

## 1.14.1 (es)

**Novedades**
- El Explorador de archivos de Windows muestra la primera página de un PDF como su miniatura, en lugar del icono de KanzonasPDF, y sus páginas en el panel de vista previa (Alt+P), cuando KanzonasPDF es su aplicación predeterminada para PDF. Un PDF con contraseña conserva el icono. Las carpetas que ya abrió pueden mostrar iconos hasta que Windows las vuelva a dibujar (o limpie "Miniaturas" en el Liberador de espacio en disco).

## 1.14.1 (it)

**Novità**
- Esplora file di Windows mostra la prima pagina di un PDF come miniatura, al posto dell'icona di KanzonasPDF, e le sue pagine nel riquadro di anteprima (Alt+P), quando KanzonasPDF è la tua app predefinita per i PDF. Un PDF con password mantiene l'icona. Le cartelle che hai già aperto possono mostrare le icone finché Windows non le ridisegna (oppure elimina le "Anteprime" con Pulizia disco).

## 1.14

**New**
- Dot (Markup tab, shortcut B): one click places a numbered dot, filled or outline only, as for the elevation points on a floor plan. Show its number, a text or both beside it (right, below, left or above), or the number inside the dot; new dots and copies take the next number.

**Thanks** to @fexxdev, who made the Dot tool.

## 1.14 (es)

**Novedades**
- Punto (pestaña Marcas, atajo B): un clic coloca un punto numerado, relleno o solo con contorno, como las cotas de un plano. Muestre su número, un texto o ambos junto a él (a la derecha, debajo, a la izquierda o encima), o el número dentro del punto; los puntos nuevos y las copias toman el número siguiente.

**Gracias** a @fexxdev, que hizo la herramienta Punto.

## 1.14 (it)

**Novità**
- Punto (scheda Annotazioni, scorciatoia B): un clic mette un punto numerato, pieno o solo bordo, come le quote su una pianta. Mostra il numero, un testo o entrambi accanto (a destra, sotto, a sinistra o sopra), oppure il numero dentro il punto; i nuovi punti e le copie prendono il numero successivo.

**Grazie** a @fexxdev, che ha creato lo strumento Punto.

## 1.13.2

**Fixed**
- Edit text and Edit objects see all of the page's text on a turned page: a line of text written right to left could lose its first letter, or vanish from them altogether after a drawing elsewhere on the page was deleted (the text itself was never lost).

## 1.13.2 (es)

**Correcciones**
- Editar texto y Editar objetos ven todo el texto de la página en una página girada: una línea de texto escrita de derecha a izquierda podía perder su primera letra, o desaparecer por completo para ellos después de eliminar un dibujo en otra parte de la página (el texto en sí nunca se perdía).

## 1.13.2 (it)

**Correzioni**
- Modifica testo e Modifica oggetti vedono tutto il testo della pagina su una pagina ruotata: una riga di testo scritta da destra a sinistra poteva perdere la prima lettera, o sparire del tutto per loro dopo l'eliminazione di un disegno altrove nella pagina (il testo in sé non andava mai perso).

## 1.13.1

**New**
- Arrange > Group (Ctrl+Shift+G) now groups the page's own lines, shapes, pictures and text too (Edit objects or CAD mode): a click on any of it selects the whole group, and it moves, copies and deletes as one object. Ungroup takes it apart again. Markups and the page's own objects can't be one group: with both selected, Group is grayed out and its tooltip says why.
- Text boxes and callouts fit their text: the box keeps its width and grows or shrinks to its text when it's made, when the text or font size changes, and when you drag its side. Right-click > Fit to text fits an existing one; "Fit the box to its text" in Properties turns it on or off and is part of the tool's style. Dragging its top or bottom sets a height of your own. (Issue #90)

**Fixed**
- Undo and Redo no longer unselect what you had selected.

**Thanks** to @fexxdev for the Italian translation in 1.13 and the fixes in 1.12.2, and to @hellensvard for suggesting callouts that fit their text (#90).

## 1.13.1 (es)

**Novedades**
- Organizar > Agrupar (Ctrl+Shift+G) ahora también agrupa las líneas, formas, imágenes y texto propios de la página (Editar objetos o modo CAD): un clic en cualquier parte selecciona el grupo entero, y se mueve, se copia y se elimina como un solo objeto. Desagrupar lo vuelve a separar. Las marcas y los objetos propios de la página no pueden ser un mismo grupo: con ambos seleccionados, Agrupar queda en gris y su información sobre herramientas dice por qué.
- Los cuadros de texto y las llamadas se ajustan a su texto: el cuadro mantiene su ancho y crece o se encoge con su texto al crearlo, al cambiar el texto o el tamaño de fuente y al arrastrar su lado. Botón derecho > Ajustar al texto ajusta uno existente; "Ajustar el cuadro a su texto" en Propiedades lo activa o desactiva y forma parte del estilo de la herramienta. Arrastrar su borde superior o inferior le da una altura propia. (Incidencia #90)

**Correcciones**
- Deshacer y Rehacer ya no quitan la selección.

**Gracias** a @fexxdev por la traducción al italiano de 1.13 y las correcciones de 1.12.2, y a @hellensvard por sugerir llamadas que se ajustan a su texto (#90).

## 1.13.1 (it)

**Novità**
- Disponi > Raggruppa (Ctrl+Shift+G) ora raggruppa anche le linee, le forme, le immagini e il testo propri della pagina (Modifica oggetti o modalità CAD): un clic su un punto qualsiasi seleziona l'intero gruppo, che si sposta, si copia e si elimina come un unico oggetto. Separa lo divide di nuovo. Le annotazioni e gli oggetti propri della pagina non possono formare un unico gruppo: se li selezioni insieme, Raggruppa è disattivato e il suo suggerimento spiega perché.
- Le caselle di testo e i richiami si adattano al testo: il riquadro mantiene la larghezza e si allarga o si riduce con il testo quando lo crei, quando cambi il testo o la dimensione del carattere e quando trascini un lato. Clic destro > Adatta al testo adatta un riquadro esistente; "Adatta il riquadro al testo" in Proprietà lo attiva o disattiva e fa parte dello stile dello strumento. Trascinando il bordo superiore o inferiore gli dai un'altezza tua. (Segnalazione #90)

**Correzioni**
- Annulla e Ripeti non deselezionano più ciò che avevi selezionato.

**Grazie** a @fexxdev per la traduzione italiana della 1.13 e le correzioni della 1.12.2, e a @hellensvard per aver suggerito i richiami che si adattano al testo (#90).

## 1.13

**New**
- KanzonasPDF in Italian: menus, ribbon, messages and the user manual. Pick Italiano in File > Preferences > General > Language, or leave Automatic and an Italian Windows shows it in Italian; the change shows the next time KanzonasPDF starts.

## 1.13 (es)

**Novedades**
- KanzonasPDF en italiano: menús, cinta, mensajes y el manual del usuario. Elija Italiano en Archivo > Preferencias > General > Idioma, o deje Automático y un Windows en italiano lo muestra en italiano; el cambio se ve la próxima vez que se inicia KanzonasPDF.

## 1.13 (it)

**Novità**
- KanzonasPDF in italiano: menu, barra multifunzione, messaggi e manuale utente. Scegli Italiano in File > Preferenze > Generale > Lingua, oppure lascia Automatica e con Windows in italiano lo vedi in italiano; la modifica vale dal prossimo avvio di KanzonasPDF.

## 1.12.2

**Fixed**
- Recognizing text (OCR) uses less memory again with RapidOCR 1.3 and later.
- PDF/A: an attached file gets the same file type on every computer (a .csv was sometimes marked as an Excel file).
- Closing a text box being edited with spell checking on no longer can crash KanzonasPDF.
- Undo after Save gives back exactly what was there, also after Edit objects or Edit text.
- A file that got shorter since you last had it open opens at its last page instead of failing.
- Accessibility: duplicating a page with a hidden markup no longer leaves two markups sharing one tag.

## 1.12.2 (es)

**Correcciones**
- Reconocer texto (OCR) vuelve a usar menos memoria con RapidOCR 1.3 y posteriores.
- PDF/A: un archivo adjunto recibe el mismo tipo de archivo en todos los equipos (un .csv a veces se marcaba como archivo de Excel).
- Cerrar un cuadro de texto en edición con la revisión ortográfica activada ya no puede cerrar KanzonasPDF.
- Deshacer después de Guardar devuelve exactamente lo que había, también después de Editar objetos o Editar texto.
- Un archivo que se acortó desde la última vez que lo abrió se abre en su última página en lugar de fallar.
- Accesibilidad: duplicar una página con una marca oculta ya no deja dos marcas compartiendo una misma etiqueta.

## 1.12.1

**New**
- CAD mode: drag what's selected to move it (markups and the page's own lines, text and pictures together, one undo step). The pointer shows the four-way arrow over the selection; a drag anywhere else still draws a selection box or lasso.
- Pages > Insert pages from file can make pictures searchable: tick "Make the pictures searchable (recognize text, OCR)" and the pages made from pictures have their text recognized. The choice is remembered, shared with Combine files and Create PDF from images.

**Fixed**
- Layers panel: Show all no longer hides the layers that were already shown.

**Changed**
- The Select tool's pointer is the arrow, not the text cursor. The text cursor shows only with the tools that work on text (Edit text, Add text, Highlight and the other text markups, Redact) and where you type. Dragging over text with Select still selects it.

## 1.12.1 (es)

**Novedades**
- Modo CAD: arrastre lo seleccionado para moverlo (las marcas y las líneas, el texto y las imágenes propios de la página a la vez, en un solo paso de deshacer). El puntero muestra la flecha de cuatro puntas sobre la selección; un arrastre en cualquier otro lugar sigue dibujando un cuadro de selección o un lazo.
- Páginas > Insertar páginas desde archivo puede hacer buscables las imágenes: marque "Hacer las imágenes buscables (reconocer texto, OCR)" y se reconoce el texto de las páginas hechas a partir de imágenes. La elección se recuerda, compartida con Combinar archivos y Crear PDF desde imágenes.

**Correcciones**
- Panel Capas: Mostrar todo ya no oculta las capas que ya se mostraban.

**Cambios**
- El puntero de la herramienta Seleccionar es la flecha, no el cursor de texto. El cursor de texto solo aparece con las herramientas que trabajan con texto (Editar texto, Agregar texto, Resaltar y las demás marcas de texto, Redactar) y donde escribe. Arrastrar sobre el texto con Seleccionar sigue seleccionándolo.

## 1.12

**New** (features from Bluebeam Revu)
- Rulers: View > Rulers (Ctrl+R) along the top and left of the page, in inches, millimeters or points (right-click a ruler). The status bar shows the page size and where the pointer is on the page.
- Reuse switch on the status bar: on, the tool you drew with stays picked; off, it goes back to Select (or Hand) after each markup.
- Split view side by side or top and bottom, showing any open document, with Sync to pan and zoom both together, by page number or by the pages in view: compare a plan with a detail, or two revisions.
- Arrange > Group and Ungroup (Ctrl+Shift+G / Ctrl+Alt+G): grouped markups are selected, moved, restyled, copied and deleted together. They're a standard PDF group, so Acrobat sees it too. Flip horizontally and Flip vertically mirror a markup or a group.
- Markups on layers: make a layer in the Layers panel, choose the layer new markups go on, and right-click markups > Layer to move them. Hiding a layer hides its markups, in other PDF programs too. The Markups list shows and filters by layer.
- Spaces: the Space tool (Measure tab) draws a named area, such as Room 101. The Markups list shows which space each markup is in and filters by space, for punch lists and counts room by room.
- Sets: browse several PDFs (one per sheet, say) as one document without combining them. File > New set... lists them in the Sets panel by sheet number and title, Next and Previous sheet go across the files, and Combine to one PDF makes a single file of them.

**Fixed**
- Moving the page's own text with the arrow keys (or by dragging) onto another line of text no longer deletes that line's letters, and a paragraph moved over other text no longer picks it up and carries it along. The selection stays on the text you selected, and Ctrl+Z undoes a whole series of arrow-key moves at once.
- Moving text that sits at an angle (a diagonal watermark, a tilted label) keeps its angle and its see-through look, and leaves no letters behind. A move that can't be made (redaction marks waiting on the page) no longer unselects the text. The page's own text now stops at the edge of the page (letters moved past it were lost on the next move), and its pictures and shapes can't be moved off the page altogether.
- Markups being placed or moved in the gray around a page now show while you place them: a stamp following the pointer, a box dragged off the page, a markup moved beside it, a polygon's next side.
- Snap to objects works when moving the page's own pictures, shapes and text with Edit objects: they snap to the drawing's line ends and corners too.
- With the Hand tool, dragging a markup moves it (it was only selected).
- Align and Distribute move a group as one item.
- Documents tagged for screen readers: duplicating a page with nothing tagged on it no longer leaves the copy sharing the original's tag entry, and a reply moved to another page with its markup keeps its tag.

## 1.12 (es)

**Novedades** (funciones de Bluebeam Revu)
- Reglas: Ver > Reglas (Ctrl+R) a lo largo de la parte de arriba y de la izquierda de la página, en pulgadas, milímetros o puntos (clic derecho en una regla). La barra de estado muestra el tamaño de la página y dónde está el puntero en ella.
- Interruptor Reutilizar en la barra de estado: activado, la herramienta con la que dibujó sigue elegida; desactivado, vuelve a Seleccionar (o Mano) después de cada marca.
- Vista dividida lado a lado o arriba y abajo, con cualquier documento abierto, y Sincronizar para desplazar y hacer zoom en las dos a la vez, por número de página o por las páginas a la vista: compare un plano con un detalle, o dos revisiones.
- Organizar > Agrupar y Desagrupar (Ctrl+Mayús+G / Ctrl+Alt+G): las marcas agrupadas se seleccionan, mueven, cambian de estilo, copian y eliminan juntas. Son un grupo PDF estándar, así que Acrobat también lo ve. Voltear horizontalmente y Voltear verticalmente reflejan una marca o un grupo.
- Marcas en capas: cree una capa en el panel Capas, elija la capa en la que van las marcas nuevas y haga clic derecho en marcas > Capa para moverlas. Ocultar una capa oculta sus marcas, también en otros programas de PDF. La lista de marcas muestra y filtra por capa.
- Espacios: la herramienta Espacio (pestaña Medir) dibuja un área con nombre, como Habitación 101. La lista de marcas muestra en qué espacio está cada marca y filtra por espacio, para listas de pendientes y conteos habitación por habitación.
- Conjuntos: recorra varios PDF (uno por plano, por ejemplo) como un solo documento sin combinarlos. Archivo > Nuevo conjunto... los muestra en el panel Conjuntos por número y título de plano, Plano siguiente y Plano anterior avanzan a través de los archivos, y Combinar en un PDF hace un solo archivo con ellos.

**Correcciones**
- Mover el texto propio de la página con las flechas del teclado (o arrastrándolo) sobre otra línea de texto ya no borra las letras de esa línea, y un párrafo movido sobre otro texto ya no lo recoge y se lo lleva. La selección se queda en el texto que seleccionó, y Ctrl+Z deshace de una vez toda una serie de movimientos con las flechas.
- Mover texto en ángulo (una marca de agua en diagonal, una etiqueta inclinada) conserva su ángulo y su transparencia, y no deja letras atrás. Un movimiento que no se puede hacer (marcas de redacción pendientes en la página) ya no deja el texto sin seleccionar. El texto propio de la página ahora se detiene en el borde de la página (las letras que pasaban de él se perdían en el siguiente movimiento), y sus imágenes y formas no se pueden sacar del todo de la página.
- Las marcas que se colocan o se mueven en el gris alrededor de una página ahora se ven mientras las coloca: un sello que sigue al puntero, un cuadro arrastrado fuera de la página, una marca movida a su lado, el lado siguiente de un polígono.
- Ajustar a objetos funciona al mover las imágenes, formas y texto propios de la página con Editar objetos: también se ajustan a los extremos de línea y las esquinas del dibujo.
- Con la herramienta Mano, arrastrar una marca la mueve (solo se seleccionaba).
- Alinear y Distribuir mueven un grupo como un solo elemento.
- Documentos etiquetados para lectores de pantalla: duplicar una página sin nada etiquetado ya no deja la copia compartiendo la entrada de etiquetas del original, y una respuesta movida a otra página con su marca conserva su etiqueta.

## 1.11.1

**New**
- Create PDF from images and Combine files can make pictures of text searchable: tick "Make the pictures searchable (recognize text, OCR)" and the text on the pages made from pictures is recognized, so you can find and select its words. The PDF is saved with it, and the choice is remembered.

**Fixed**
- Pages panel: dragging a page now scrolls the list when you hold it near the top or bottom, or just above or below the list, so a page can go anywhere in a long document.

## 1.11.1 (es)

**Novedades**
- Crear PDF desde imágenes y Combinar archivos pueden hacer buscables las imágenes de texto: marque "Hacer las imágenes buscables (reconocer texto, OCR)" y se reconoce el texto de las páginas hechas a partir de imágenes, así que puede buscar y seleccionar sus palabras. El PDF se guarda con él, y la elección se recuerda.

**Correcciones**
- Panel Páginas: al arrastrar una página, la lista ahora se desplaza si la mantiene cerca de la parte de arriba o de abajo, o justo por encima o por debajo de la lista, así que una página puede ir a cualquier lugar de un documento largo.

## 1.11

**New**
- Markups anywhere in the gray around a page: put comments, pictures or other sheets beside a drawing (to put a plan spread over several sheets back together). The page makes room for them, nothing gets covered, and Fit page and markups shows it all. They're saved but don't print unless you choose (on the same sheet, or on an extra sheet so the drawing stays at scale), and other PDF programs don't show them. Review > Show markups on the page and Show markups outside pages hide one or the other; Sanitize document and Remove hidden information take them out.
- Pages > Add space around page: make a page bigger on the sides you choose, with the drawing and everything on it staying where it is. The new space is real page: it prints and shows everywhere, so it's room for comments or for pasting in other sheets to make one combined plan.
- What you just drew stays selected, so Properties changes it right away; right-click a markup > Set as Default to use its style for the next ones. The Properties title shows plainly whether you're changing a markup or a tool's style.
- The first time something you draw, paste or move goes outside a page, KanzonasPDF asks how markups outside pages should print (Don't ask again stops the question).
- The document tab in front is easier to spot: a blue line along its top, the other tabs' names a little dimmer.

**Fixed**
- Opacity now works on pictures and on Capture area's pasted captures (they stayed solid).
- The opacity slider applies when you click its track or use the arrow keys, not only when you drag it.
- After Crop pages, a box or callout no longer jumps when you edit it.
- Security: PDF reading updated (PyMuPDF 2.1, with MuPDF 1.28.6).

## 1.11 (es)

**Novedades**
- Marcas en cualquier lugar del gris alrededor de una página: ponga comentarios, imágenes u otros planos junto a un dibujo (para volver a juntar un plano repartido en varias hojas). La página deja espacio para ellos, nada queda tapado y Ajustar página y marcas lo muestra todo. Se guardan pero no se imprimen salvo que lo elija (en la misma hoja, o en una hoja extra para que el plano conserve su escala), y otros programas de PDF no los muestran. Revisar > Mostrar marcas en la página y Mostrar marcas fuera de las páginas ocultan unas u otras; Sanear documento y Quitar la información oculta las quitan.
- Páginas > Agregar espacio alrededor de la página: agrande una página por los lados que elija, con el dibujo y todo lo que tiene quedándose donde está. El espacio nuevo es página real: se imprime y se ve en todas partes, así que sirve para comentarios o para pegar otros planos y formar un solo plano combinado.
- Lo que acaba de dibujar queda seleccionado, así que Propiedades lo cambia enseguida; clic con el botón derecho en una marca > Establecer como predeterminado para usar su estilo en las siguientes. El título de Propiedades muestra claramente si cambia una marca o el estilo de una herramienta.
- La primera vez que algo que dibuja, pega o mueve sale de una página, KanzonasPDF pregunta cómo deben imprimirse las marcas fuera de las páginas (No volver a preguntar hace que no pregunte más).
- La pestaña del documento de delante se distingue mejor: una línea azul arriba y los nombres de las demás pestañas un poco más tenues.

**Correcciones**
- La opacidad ya funciona en las imágenes y en las capturas pegadas de Capturar área (se quedaban sólidas).
- El control de opacidad se aplica al hacer clic en su guía o al usar las flechas del teclado, no solo al arrastrarlo.
- Después de Recortar páginas, un cuadro o una llamada ya no salta al editarlo.
- Seguridad: lectura de PDF actualizada (PyMuPDF 2.1, con MuPDF 1.28.6).

## 1.10.1

**Fixed**
- Links to other files, as in a drawing index: when the linked file isn't where the link says (the index was made on another person's computer, or the folders were moved or synced somewhere else), KanzonasPDF looks for it from the folder of the document you're reading and opens it; the status bar says which file it opened. If it can't find it, the message says so and, on Windows, when the link points into another person's user folder.
- A link that ends with a hidden character, or that names a drive the way some PDF programs write it (/C/Users/...), opens its file; a link to a named spot in another PDF opens that PDF at that spot.

## 1.10.1 (es)

**Correcciones**
- Vínculos a otros archivos, como en un índice de planos: cuando el archivo vinculado no está donde dice el vínculo (el índice se creó en el equipo de otra persona, o las carpetas se movieron o se sincronizan en otro lugar), KanzonasPDF lo busca desde la carpeta del documento que está leyendo y lo abre; la barra de estado indica qué archivo abrió. Si no lo encuentra, el mensaje lo dice y, en Windows, indica cuándo el vínculo apunta a la carpeta de usuario de otra persona.
- Un vínculo que termina con un carácter oculto, o que nombra una unidad como la escriben algunos programas de PDF (/C/Users/...), abre su archivo; un vínculo a un lugar con nombre de otro PDF abre ese PDF en ese lugar.

## 1.10

**New**
- Smart forms: fields can add up, multiply, average or follow a formula (like Price * Qty + Shipping) and work themselves out as you fill in the form, saved the way Acrobat saves them (KanzonasPDF never runs scripts from the file). Fields can show money, percents, dates, ZIP codes and phone numbers and refuse values that don't fit; in a percent field, 25 means 25%. Forms > Detect form fields makes fields on a flat or scanned form, and Field properties, Set tab order and Check required fields are on the ribbon's Forms tab.
- Comments review: reply to comments and to replies, set a review status (Accepted, Rejected, Cancelled, Completed), export and import comments as XFDF or FDF files (Acrobat's comment files import with their text and formatting), and Summarize comments into a PDF.
- Accessibility (Document > Accessibility): check a PDF against PDF/UA, the standard for screen readers, and fix what it finds. Auto-tag gives an untagged document its tags; describe pictures, set the reading order, the title and language, and more. Editing a tagged document keeps its tags right.
- Batch processing (Tools > Batch processing...): the same steps on many PDFs at once (OCR, PDF/A, Bates numbers, watermarks, flattening, redaction, smaller files), into a Processed folder; your originals stay as they were. Search & redact in a batch says, for each file, what was removed and where.
- Bookmarks made automatically from a document's headings, a tagged PDF's headings or a drawing set's sheet numbers and titles; Insert table of contents (each line a link, updated in place); a Bookmarks panel that sorts, styles, expands and collapses, and Ctrl+B to bookmark what you're looking at.
- Reading comfort, on a new Reading tab: Full screen, Presentation (F5), two pages side by side, Reading view, Read aloud with your computer's own voices, and Auto scroll.

**Fixed**
- Redaction: a mark covering only part of a tagged piece of text left a hidden copy of those words in the file; redacting a tagged document also removes the descriptions of what you redacted; a form field removed by redaction leaves nothing of itself, and totals that used it are worked out again without it.
- Deleting a form field or its page leaves nothing of the field in the file.
- Combine files keeps where each bookmark goes and its style; after Replace pages a bookmark still goes to its spot on the new drawing.
- The downloads are smaller: the video libraries Read aloud doesn't need are left out.
- Security: a PDF or an imported comment file can no longer make an image stamp bring a picture from elsewhere on your computer or network into the document; image stamps come only from your stamp library.
- Redaction: text tagged inside a drawing of its own, an export made before Search & redact in a batch, and a Presentation still showing the old page could all keep redacted words; they no longer do.
- Batch processing never writes outside the chosen output folder, even through a link placed there, and never changes your originals; a skipped or failed file is left out of the combined PDF, so Bates numbers are never used twice.
- Files with damaged tags, bookmarks nested very deep, impossible comment positions, huge stamps or formulas, or lists that loop no longer hang or stop with an error. Importing thousands of comments is fast, and so is editing a large tagged document.
- Cutting a comment and pasting it elsewhere keeps its replies and statuses; a sticky note added to an accessible document keeps it accessible; a table of contents inserted in a tagged PDF is tagged as one.

## 1.10 (es)

**Novedades**
- Formularios inteligentes: los campos pueden sumar, multiplicar, promediar o seguir una fórmula (como Precio * Cant + Envío) y se calculan solos mientras rellena el formulario, guardados como los guarda Acrobat (KanzonasPDF nunca ejecuta scripts del archivo). Los campos pueden mostrar dinero, porcentajes, fechas, códigos postales y teléfonos y rechazan valores que no encajan; en un campo de porcentaje, 25 significa 25%. Formularios > Detectar campos de formulario crea campos en un formulario plano o escaneado, y Propiedades del campo, Establecer el orden de tabulación y Comprobar campos obligatorios están en la pestaña Formularios de la cinta.
- Revisión de comentarios: responda a comentarios y a respuestas, establezca un estado de revisión (Aceptado, Rechazado, Cancelado, Completado), exporte e importe comentarios como archivos XFDF o FDF (los archivos de comentarios de Acrobat se importan con su texto y su formato) y resuma los comentarios en un PDF.
- Accesibilidad (Documento > Accesibilidad): compruebe un PDF según PDF/UA, el estándar para lectores de pantalla, y corrija lo que encuentre. Etiquetar automáticamente da etiquetas a un documento sin ellas; describa las imágenes, fije el orden de lectura, el título y el idioma, y más. Editar un documento etiquetado mantiene bien sus etiquetas.
- Procesamiento por lotes (Herramientas > Procesamiento por lotes...): los mismos pasos en muchos PDF a la vez (OCR, PDF/A, números Bates, marcas de agua, acoplar, censurar, archivos más pequeños), en una carpeta Procesados; sus originales quedan como estaban. Buscar y censurar en un lote dice, de cada archivo, qué se quitó y de dónde.
- Marcadores creados automáticamente a partir de los títulos de un documento, de los títulos de un PDF etiquetado o de los números y títulos de los planos de un juego; Insertar tabla de contenido (cada línea un vínculo, actualizada en su lugar); un panel Marcadores que ordena, da estilo, expande y contrae, y Ctrl+B para marcar lo que está viendo.
- Comodidad de lectura, en una nueva pestaña Lectura: Pantalla completa, Presentación (F5), dos páginas lado a lado, Vista de lectura, Leer en voz alta con las voces de su computadora y Desplazamiento automático.

**Correcciones**
- Censura: una marca que cubría solo parte de un texto etiquetado dejaba en el archivo una copia oculta de esas palabras; al censurar un documento etiquetado también se quitan las descripciones de lo censurado; un campo de formulario quitado al censurar no deja nada de sí, y los totales que lo usaban se calculan de nuevo sin él.
- Eliminar un campo de formulario o su página no deja nada del campo en el archivo.
- Combinar archivos conserva a qué lugar lleva cada marcador y su estilo; después de Reemplazar páginas, un marcador sigue llevando a su lugar en el dibujo nuevo.
- Las descargas son más pequeñas: se dejan fuera las bibliotecas de video que Leer en voz alta no necesita.
- Seguridad: un PDF o un archivo de comentarios importado ya no puede hacer que un sello de imagen traiga al documento una imagen de otro lugar de su computadora o de la red; los sellos de imagen salen solo de su biblioteca de sellos.
- Censura: el texto etiquetado dentro de un dibujo propio, una exportación hecha antes de Buscar y censurar en un lote y una Presentación que seguía mostrando la página anterior podían conservar palabras censuradas; ya no.
- El procesamiento por lotes nunca escribe fuera de la carpeta de salida elegida, ni siquiera a través de un vínculo puesto allí, y nunca cambia sus originales; un archivo omitido o con error queda fuera del PDF combinado, así que los números Bates nunca se repiten.
- Los archivos con etiquetas dañadas, marcadores anidados a mucha profundidad, posiciones imposibles en comentarios, sellos o fórmulas enormes, o listas que se repiten ya no se bloquean ni se detienen con un error. Importar miles de comentarios es rápido, y también editar un documento etiquetado grande.
- Cortar un comentario y pegarlo en otro lugar conserva sus respuestas y estados; una nota adhesiva agregada a un documento accesible lo mantiene accesible; una tabla de contenido insertada en un PDF etiquetado se etiqueta como tal.

## 1.9.1

**New**
- Text you add is remembered as one piece. Click any line of it with Edit text and the whole text opens, with its line breaks and each word's style, and goes back exactly where it was.
- With Edit objects, copy, cut, paste and duplicate the page's own text (Ctrl+C, Ctrl+X, Ctrl+V, Ctrl+D), keeping its fonts and styles, on any page or into another document. Duplicate copies pictures and shapes too, and CAD Copy now copies text.
- With Edit objects, copy or cut the page's own pictures and shapes (with any text) and paste them on another page or into another document. They look exactly the same and can still be edited there.
- In CAD mode, Move and Copy work across pages: click the base point, then where it goes on any page. You can also drag a selection onto another page.

**Fixed**
- While you edit text, Bold, Italic and Font size in Properties change the words you selected, and they stay selected (before, clicking Bold there lost the selection and did nothing). With nothing selected, they change all the text in the box, and Properties shows the style of the selected words.
- The small style bar above the text being edited is easy to read, and shows which styles the selected words have.
- The box you type in is no bigger than the text: Add text's box is as wide as what you type, and text too small to read at your zoom (a drawing zoomed out) is typed enlarged just below its spot, with a true-size preview showing exactly where it goes.
- Printed lines are no longer faint: thin lines in drawings print solid and at least 0.15 pt wide (Dark thin lines in the Print window, on unless you turn it off).

## 1.9.1 (es)

**Novedades**
- El texto que agrega se recuerda como una sola pieza. Haga clic en cualquiera de sus líneas con Editar texto y se abre entero, con sus saltos de línea y el estilo de cada palabra, y vuelve exactamente a su lugar.
- Con Editar objetos, copie, corte, pegue y duplique el texto propio de la página (Ctrl+C, Ctrl+X, Ctrl+V, Ctrl+D) con sus fuentes y estilos, en cualquier página o en otro documento. Duplicar también copia imágenes y formas, y Copiar de CAD ahora copia el texto.
- Con Editar objetos, copie o corte las imágenes y formas propias de la página (con el texto que haya) y péguelas en otra página o en otro documento. Se ven exactamente igual y se siguen pudiendo editar allí.
- En el modo CAD, Mover y Copiar funcionan entre páginas: haga clic en el punto base y luego donde va, en cualquier página. También puede arrastrar una selección a otra página.

**Correcciones**
- Mientras edita texto, la Negrita, la Cursiva y el Tamaño de fuente de Propiedades cambian las palabras que seleccionó, y siguen seleccionadas (antes, hacer clic allí en Negrita perdía la selección y no hacía nada). Sin nada seleccionado, cambian todo el texto del cuadro, y Propiedades muestra el estilo de las palabras seleccionadas.
- La pequeña barra de estilos sobre el texto que se edita se lee con facilidad y muestra qué estilos tienen las palabras seleccionadas.
- El cuadro donde escribe no es más grande que el texto: el cuadro de Agregar texto es tan ancho como lo que escribe, y el texto demasiado pequeño para leerse con su zoom (un plano visto entero) se escribe ampliado justo debajo de su lugar, con una vista previa a tamaño real que muestra exactamente dónde va.
- Las líneas impresas ya no salen tenues: las líneas finas de los planos se imprimen sólidas y con al menos 0,15 pt de grosor (Líneas finas oscuras en la ventana Imprimir, activado salvo que lo desactive).

## 1.9

**New**
- **Scan** (File > Scan...): scan straight into a PDF from a scanner, or a printer that scans, without installing its driver: most network printers (eSCL/AirScan and WSD), the scanners Windows knows, and SANE on Linux. Pages started on the printer's own panel can come in too, and a folder can be watched for scans.
- **Edit text keeps each word's style**, and you can make words **Bold**, *Italic*, Underline or Strikethrough, or change their color and size, in the line's own font. Add text does the same.
- **Dimension** markups: a measured line with extension lines and arrows.
- **Legend** markups: a list of the page's or document's markups (kind, color, count, totals) that keeps itself up to date as you add, change or delete markups.
- **Replace pages** (Pages tab): put in a new revision of a page or drawing and keep its markups, links and bookmarks; pages are matched by number or by sheet number.
- **Save as PDF/A...** and **Check PDF/A...** (File menu): an archival copy (PDF/A-2b), and a list of what keeps a file from being one.
- The page's scale shown large on the Measure tab and in the status bar (red when it isn't set), a notice the first time you measure an unscaled page, and an on-screen **Scale bar**.
- **KanzonasPDF for Mac** with Apple silicon (M1 or newer), macOS 14.4 or newer.

**Fixed**
- Redaction leaves nothing behind: Search & redact also finds the text in hidden layers, in parts of a page that were cropped away, and in other places in the file (layer names, web addresses, form data), and offers to remove it there. Applying redactions no longer leaves copies in a note's formatted text, hidden form fields, XFA form data, page thumbnails, the hidden text that describes the redacted words, review threads, or the private data some programs (like Illustrator) keep. Legends are redrawn without the redacted words, and a signed copy made after redacting no longer contains what was removed.
- Edit text: words a page hides (a scan's recognized text) stay hidden when you edit, move or replace text near them; words made larger no longer overlap the line above; editing a paragraph no longer moves words to the next line. Hebrew and Arabic are left as they are, with a message, instead of being written backwards.
- A picture dropped near the middle of the page snaps to the center even with Snap to objects on.
- Replace pages keeps markups the right way up on a turned sheet, and text sizes, line widths and measurements follow a sheet of another size.
- Markups keep their subject (their name in legends) when restyled, copied or measured again; Set scale no longer deletes replies to measurements; colors from other programs (gray, CMYK) read correctly.
- Scanning: a page cut short by a dropped connection is reported instead of kept as half a page, Cancel stops a page that is still arriving, files in a watched folder are taken only once they're complete, and a scanned PDF brings only its pages (no links, fields or comments).
- Save as PDF/A also fixes pictures stored inside the page content; Check PDF/A reports a few more things PDF/A doesn't allow. Saves that tidy the file (Compress, Save as PDF/A, Combine files) can no longer lose a page's drawing.
- Pages look exactly like the file opened afresh after adding or undoing a highlight, or moving a picture stamp partly off the page.
- Edit objects: deleting or moving shapes and text together on a page with redaction marks not applied yet no longer makes Redo unavailable.
- Scanning on a Mac no longer waits about half a minute before looking for scanners, and the Mac asks once to let KanzonasPDF find devices on your network. On Windows, Cancel stops a page that is still arriving.
- Find no longer counts a word twice when part of it is in another size, and its count goes when the last document closes. The ribbon fits a 1366-pixel screen in Spanish too, and recognizing text (OCR) uses less memory.

## 1.9 (es)

**Novedades**
- **Escanear** (Archivo > Escanear...): escanee directamente a un PDF desde un escáner, o una impresora que escanea, sin instalar su controlador: la mayoría de las impresoras de red (eSCL/AirScan y WSD), los escáneres que Windows conoce y SANE en Linux. También pueden llegar las páginas iniciadas en el panel de la impresora, y se puede vigilar una carpeta de escaneos.
- **Editar texto conserva el estilo de cada palabra**, y puede poner palabras en **Negrita**, *Cursiva*, Subrayado o Tachado, o cambiar su color y tamaño, con la fuente de la propia línea. Agregar texto hace lo mismo.
- Marcas de **Cota**: una línea medida con líneas de extensión y flechas.
- Marcas de **Leyenda**: una lista de las marcas de la página o del documento (tipo, color, cantidad, totales) que se mantiene al día al agregar, cambiar o eliminar marcas.
- **Reemplazar páginas** (pestaña Páginas): ponga una nueva revisión de una página o un plano y conserve sus marcas, vínculos y marcadores; las páginas se emparejan por número o por número de hoja.
- **Guardar como PDF/A...** y **Revisar PDF/A...** (menú Archivo): una copia de archivo (PDF/A-2b), y una lista de lo que impide que un archivo lo sea.
- La escala de la página se muestra en grande en la pestaña Medir y en la barra de estado (en rojo cuando no está establecida), un aviso la primera vez que mide en una página sin escala, y una **Barra de escala** en pantalla.
- **KanzonasPDF para Mac** con Apple silicon (M1 o posterior), macOS 14.4 o posterior.

**Correcciones**
- La censura no deja nada atrás: Buscar y censurar también encuentra el texto en capas ocultas, en las partes recortadas de una página y en otros lugares del archivo (nombres de capas, direcciones web, datos de formularios), y ofrece quitarlo de allí. Aplicar censuras ya no deja copias en el texto con formato de una nota, campos de formulario ocultos, datos de formularios XFA, miniaturas de página, el texto oculto que describe las palabras censuradas, hilos de revisión ni los datos privados que algunos programas (como Illustrator) guardan. Las leyendas se vuelven a dibujar sin las palabras censuradas, y una copia firmada hecha después de censurar ya no contiene lo que se quitó.
- Editar texto: las palabras que la página oculta (el texto reconocido de un escaneo) siguen ocultas al editar, mover o reemplazar el texto de su alrededor; las palabras agrandadas ya no se montan sobre la línea de arriba; editar un párrafo ya no pasa palabras a la línea siguiente. El hebreo y el árabe se dejan como están, con un mensaje, en lugar de escribirse al revés.
- Una imagen soltada cerca del centro de la página se ajusta al centro aunque Ajustar a objetos esté activado.
- Reemplazar páginas deja las marcas derechas en una hoja girada, y los tamaños de texto, los grosores de línea y las mediciones siguen a una hoja de otro tamaño.
- Las marcas conservan su asunto (su nombre en las leyendas) al cambiarles el estilo, copiarlas o volver a medirlas; Establecer escala ya no borra las respuestas a las mediciones; los colores de otros programas (gris, CMYK) se leen bien.
- Escanear: una página cortada por una conexión caída se avisa en lugar de guardarse a medias, Cancelar detiene una página que todavía está llegando, los archivos de una carpeta vigilada se toman solo cuando están completos, y un PDF escaneado trae solo sus páginas (sin vínculos, campos ni comentarios).
- Guardar como PDF/A también corrige las imágenes guardadas dentro del contenido de la página; Revisar PDF/A indica algunas cosas más que PDF/A no permite. Los guardados que ordenan el archivo (Comprimir, Guardar como PDF/A, Combinar archivos) ya no pueden perder el dibujo de una página.
- Las páginas se ven exactamente como el archivo abierto de nuevo después de agregar o deshacer un resaltado, o de mover un sello con imagen en parte fuera de la página.
- Editar objetos: eliminar o mover formas y texto a la vez en una página con marcas de censura sin aplicar ya no deja Rehacer sin efecto.
- Escanear en un Mac ya no espera cerca de medio minuto antes de buscar escáneres, y el Mac pide una vez permitir que KanzonasPDF encuentre dispositivos en su red. En Windows, Cancelar detiene una página que todavía está llegando.
- Buscar ya no cuenta dos veces una palabra que tiene una parte en otro tamaño, y su recuento desaparece al cerrar el último documento. La cinta de opciones cabe en una pantalla de 1366 píxeles también en español, y el reconocimiento de texto (OCR) usa menos memoria.

## 1.8.3

**Fixed**
- Redo is available right after an Undo. Undoing some changes (inserting a page, for example) left Redo grayed out, and Ctrl+Y did nothing, until something else happened in the window.
- An edited markup stays in its place in the stack: after you changed a markup's text, color or size, it was drawn on top of the markups above it until the file was saved.
- Duplicating, copying or extracting pages (and Capture area) no longer changes the document you copy from. Sticky notes on those pages lost the link to their pop-up, and the next Undo didn't bring the document back exactly as it was.
- A page duplicated twice no longer shares its markups with its copy after Apply redactions or Copy pages: moving or deleting a markup on one page moved or deleted it on the other too.
- Behind the scenes: a new test drives thousands of random edits, undos, redos and saves through the app and checks the document after every step, to catch bugs like these before a release.

## 1.8.3 (es)

**Correcciones**
- Rehacer está disponible justo después de Deshacer. Al deshacer algunos cambios (insertar una página, por ejemplo), Rehacer quedaba atenuado y Ctrl+Y no hacía nada hasta que ocurría otra cosa en la ventana.
- Una marca editada se queda en su lugar en la pila: después de cambiar el texto, el color o el tamaño de una marca, se dibujaba encima de las marcas que estaban sobre ella hasta guardar el archivo.
- Duplicar, copiar o extraer páginas (y Capturar área) ya no cambia el documento del que se copia. Las notas adhesivas de esas páginas perdían el vínculo con su ventana emergente, y el siguiente Deshacer no devolvía el documento exactamente como estaba.
- Una página duplicada dos veces ya no comparte sus marcas con su copia después de Aplicar censuras o Copiar páginas: mover o eliminar una marca en una página la movía o eliminaba también en la otra.
- Internamente: una nueva prueba realiza miles de ediciones, deshacer, rehacer y guardados al azar en la aplicación y revisa el documento después de cada paso, para detectar errores como estos antes de publicar una versión.

## 1.8.2

**New**
- A refreshed logo (Help > About): "Kanzonas" and "PDF" set in clean, matching letters, with "PDF" in red. It matches KanzonasCAD's logo letter for letter.
- The "PDF" on the icon shades from red to a deeper red, as in the logo.

## 1.8.2 (es)

**Novedades**
- Un logotipo renovado (Ayuda > Acerca de): "Kanzonas" y "PDF" con letras limpias y a juego, con "PDF" en rojo. Coincide letra por letra con el logotipo de KanzonasCAD.
- El "PDF" del icono pasa del rojo a un rojo más oscuro, como en el logotipo.

## 1.8.1

**Fixed**
- Moving a picture strip no longer makes part of the page disappear. Files made by printing a protected PDF to PDF are often built from strips of pictures, each shown through its own window; moving one used to leave the window behind, so the picture vanished. Now the window moves with it.
- Snap to page now works when you drag a picture: its edges and its center line up with the page's edges and center, with a green guide line, so a picture dropped near the middle settles exactly in the middle. Dragged markups snap the same way (before, only their top-left corner snapped).

**New**
- Every button's tool tip shows its keyboard shortcut, including keys you changed in Keyboard shortcuts. On the CAD tab the tip says what to type on the command line (Move: type M and press Enter).

## 1.8.1 (es)

**Correcciones**
- Mover una franja de imagen ya no hace desaparecer parte de la página. Los archivos creados al imprimir a PDF un PDF protegido suelen estar hechos de franjas de imagen, cada una mostrada a través de su propia ventana; al mover una, la ventana se quedaba atrás y la imagen desaparecía. Ahora la ventana se mueve con ella.
- Ajustar a la página ahora funciona al arrastrar una imagen: sus bordes y su centro se alinean con los bordes y el centro de la página, con una línea guía verde, así que una imagen soltada cerca del centro queda exactamente en el centro. Las marcas arrastradas se ajustan de la misma forma (antes solo se ajustaba su esquina superior izquierda).

**Novedades**
- La información sobre herramientas de cada botón muestra su método abreviado de teclado, incluidas las teclas que haya cambiado en Métodos abreviados de teclado. En la pestaña CAD indica qué escribir en la línea de comandos (Mover: escriba M y presione Enter).

## 1.8

**New**
- A new Print tab with print production tools for plotters and print shops:
  - Set page boxes: the trim box (finished size), bleed box and art box of your pages. Show page boxes outlines them on screen.
  - Fix hairlines: lines too thin to print well (including width 0) are drawn at a width you choose.
  - Check for printing: a quick report of common printing problems (fonts not embedded, low-resolution or RGB pictures, mixed sheet sizes, no trim or bleed, hairlines), with a click to go to each page.
  - Crop marks in the Print window, at the trim box, on the paper only.
- A new icon: "PDF" on a tag across the bottom, to match KanzonasCAD.

## 1.8 (es)

**Novedades**
- Una nueva pestaña Imprimir con herramientas de producción de impresión para trazadores e imprentas:
  - Establecer cuadros de página: el cuadro de recorte final (tamaño terminado), el de sangrado y el de arte de sus páginas. Mostrar cuadros de página los delinea en pantalla.
  - Corregir líneas finas: las líneas demasiado finas para imprimirse bien (incluido el grosor 0) se dibujan con el grosor que elija.
  - Revisar para imprimir: un informe rápido de problemas de impresión comunes (fuentes no incrustadas, imágenes de baja resolución o RGB, tamaños de hoja mezclados, sin recorte final ni sangrado, líneas finas), con un clic para ir a cada página.
  - Marcas de corte en la ventana Imprimir, en el cuadro de recorte final, solo en el papel.
- Un nuevo icono: «PDF» en una etiqueta en la parte inferior, a juego con KanzonasCAD.

## 1.7.3

**Fixed**
- Links can be opened again in every mouse mode: hold Ctrl and click a link, whatever tool you're using (Select, Edit objects in CAD mode, the drawing and measuring tools...). Holding Ctrl over a link shows a hand and where it goes. With the Hand tool a plain click still opens it.

## 1.7.3 (es)

**Correcciones**
- Los vínculos se pueden abrir de nuevo en todos los modos del mouse: mantenga presionada Ctrl y haga clic en un vínculo, sea cual sea la herramienta que use (Seleccionar, Editar objetos en el modo CAD, las herramientas de dibujo y medición...). Al mantener Ctrl sobre un vínculo se ve una mano y adónde lleva. Con la herramienta Mano, un clic normal lo sigue abriendo.

## 1.7.2

**New**
- In CAD mode, double-click on text to edit it: the page's own text opens in Edit text, and a markup's text (a text box, a note) opens in its editor.
- In CAD mode, selected items can be resized: one markup by its own handles, and several items (markups together with lines and shapes of the drawing) by one box with handles around them all.

**Fixed**
- Switching the mouse (for example from Select to Hand) no longer moves the page to the far left when you're zoomed out.
- A PDF protected against changes no longer shows a message every time it opens. The message now appears when you try to change it, and Edit text says so before you start typing.

## 1.7.2 (es)

**Novedades**
- En el modo CAD, haga doble clic en un texto para editarlo: el texto propio de la página se abre en Editar texto, y el texto de una marca (un cuadro de texto, una nota) en su editor.
- En el modo CAD se puede cambiar el tamaño de lo seleccionado: una marca con sus propios controladores, y varios elementos (marcas junto con líneas y formas del dibujo) con un solo recuadro con controladores alrededor de todos.

**Correcciones**
- Cambiar el mouse (por ejemplo de Seleccionar a Mano) ya no lleva la página al extremo izquierdo cuando la vista está alejada.
- Un PDF protegido contra cambios ya no muestra un mensaje cada vez que se abre. El mensaje aparece ahora al intentar cambiarlo, y Editar texto lo indica antes de empezar a escribir.

## 1.7.1

**New**
- Trim works on arcs, curves, arrows, circles and ellipses. What's left of an arc or a curve is still an arc or a curve, an arrow keeps its head on the part with the tip, and a circle cut in two places leaves an arc. Curves that are part of the drawing stay smooth, and lines some CAD programs draw as thin filled bars are trimmed too.
- In CAD mode, the pointer shows what a click will take: the cross gets a small pick box and the item turns lighter while the pointer is over it.
- In CAD mode a selection box can start in the gray area around the page, and a sheet covered by a background or a scan no longer gets in the way of starting one.
- The CAD tab has Edit text (with Add text under its arrow) in its Edit group (formerly Clean up).

**Fixed**
- Align and Distribute work on a mix of items: markups together with lines, shapes, pictures and text of the page itself. Before, the buttons stayed grayed out.
- The app now includes one copy of the OpenCV picture library (used by OCR and by export to Word) instead of two copies that could conflict.

## 1.7.1 (es)

**Novedades**
- Recortar funciona en arcos, curvas, flechas, círculos y elipses. Lo que queda de un arco o una curva sigue siendo un arco o una curva, una flecha conserva la punta en la parte de su extremo, y un círculo cortado en dos lugares deja un arco. Las curvas propias del dibujo siguen siendo suaves, y también se recortan las líneas que algunos programas CAD dibujan como barras finas rellenas.
- En el modo CAD, el puntero muestra lo que tomará un clic: la cruz muestra un pequeño cuadro de selección y el elemento se ve más claro mientras el puntero está encima.
- En el modo CAD un recuadro de selección puede empezar en el área gris alrededor de la página, y una hoja cubierta por un fondo o un escaneo ya no impide empezarlo.
- La pestaña CAD tiene Editar texto (con Agregar texto bajo su flecha) en su grupo Editar (antes Limpiar).

**Correcciones**
- Alinear y Distribuir funcionan con una mezcla de elementos: marcas junto con líneas, formas, imágenes y texto de la propia página. Antes, los botones se quedaban desactivados.
- La aplicación ahora incluye una sola copia de la biblioteca de imágenes OpenCV (que usan el OCR y la exportación a Word) en lugar de dos copias que podían entrar en conflicto.

## 1.7

**New**
- KanzonasPDF for Linux: download KanzonasPDF-x86_64.AppImage from the release page, make it executable and run it (see the README or Help > User manual > KanzonasPDF on Linux). It runs on Ubuntu 22.04, Debian 12, Fedora 36 and later.
- On Linux, Preferences can add KanzonasPDF to the applications menu and make it the app that opens PDFs, and Update now replaces the AppImage with the new version.

**Fixed**
- The ribbon no longer shifts slightly when you change the theme (Linux).

## 1.7 (es)

**Novedades**
- KanzonasPDF para Linux: descargue KanzonasPDF-x86_64.AppImage de la página de la versión, hágalo ejecutable y ábralo (vea el README o Ayuda > Manual del usuario > KanzonasPDF en Linux). Funciona en Ubuntu 22.04, Debian 12, Fedora 36 y posteriores.
- En Linux, Preferencias puede agregar KanzonasPDF al menú de aplicaciones y hacer que abra los PDF, y Actualizar ahora reemplaza la AppImage por la nueva versión.

**Correcciones**
- La cinta ya no se desplaza un poco al cambiar el tema (Linux).

## 1.6.3

**New**
- In CAD mode, shapes are drawn like in AutoCAD: click where it starts, move, and click where it ends (no need to hold the button). Dragging still works.
- New tools: Circle (click the center, then the edge, or type the radius), Arc (three points), Curve, and Mask (a white box that hides what's under it on screen and in print; use Redact to really remove content).
- Bend a line or arrow: select it and drag the diamond in its middle to make it a smooth curve.
- Trim now works on rectangles, polygons and clouds: click a side to take it away, corner to corner. A trimmed cloud stays a cloud.
- The CAD tab groups similar tools under one button with a down arrow (Rectangle, Cloud, Polygon, Mask; Circle and Arc; Line, Polyline, Curve and Pen; all measurements; arrange and align), and switching to CAD mode brings the CAD tab to the front.

**Fixed**
- In CAD mode, selected items are easy to see: they're drawn dashed with small grips on their ends and corners, even when the item itself is blue.
- The click, move, click selection box starts reliably: a click with the mouse moving slightly no longer turns into a lasso, and clicking the first corner again keeps the box. The first corner shows at once.
- In CAD mode a drawing tool always draws, even when you start on a markup (it snaps to its end), as in AutoCAD.
- Sanitize and Apply redactions now also remove scripts hidden in multimedia actions, javascript: links and XFA forms; Search & redact also replaces the text in tagged-PDF alternate text, link notes and page labels.
- Compress keeps the document's password protection; Compare asks for a protected file's password; Security properties asks before removing protection.
- Fixes and speed-ups from testing: drawing a box with level corners, a typed radius with a decimal comma, the Mask's outline after restyling, a keyboard shortcut you had set no longer taken by the new Circle key, and big selections, curves and long clouds stay quick.

## 1.6.3 (es)

**Novedades**
- En el modo CAD, las formas se dibujan como en AutoCAD: haga clic donde empieza, mueva el mouse y haga clic donde termina (sin mantener presionado el botón). Arrastrar sigue funcionando.
- Herramientas nuevas: Círculo (clic en el centro y luego en el borde, o escriba el radio), Arco (tres puntos), Curva y Máscara (un cuadro blanco que oculta lo que hay debajo en pantalla y al imprimir; use Censurar para eliminar contenido de verdad).
- Curvar una línea o flecha: selecciónela y arrastre el rombo de su centro para convertirla en una curva suave.
- Recortar ahora funciona en rectángulos, polígonos y nubes: haga clic en un lado para quitarlo, de esquina a esquina. Una nube recortada sigue siendo una nube.
- La pestaña CAD agrupa las herramientas parecidas en un botón con una flecha (Rectángulo, Nube, Polígono, Máscara; Círculo y Arco; Línea, Polilínea, Curva y Lápiz; todas las medidas; organizar y alinear), y al pasar al modo CAD la pestaña CAD pasa al frente.

**Correcciones**
- En el modo CAD lo seleccionado se ve claramente: se dibuja con línea discontinua y pequeños pinzamientos en sus extremos y esquinas, aunque el elemento mismo sea azul.
- El recuadro de selección de clic, mover, clic empieza sin fallar: un clic con el mouse moviéndose un poco ya no se convierte en lazo, y volver a hacer clic en la primera esquina conserva el recuadro. La primera esquina se muestra de inmediato.
- En el modo CAD una herramienta de dibujo siempre dibuja, aunque empiece sobre una marca (se ajusta a su extremo), como en AutoCAD.
- Sanear y Aplicar censuras ahora también quitan los scripts ocultos en acciones multimedia, vínculos javascript: y formularios XFA; Buscar y censurar también reemplaza el texto en el texto alternativo de los PDF etiquetados, las notas de vínculos y las etiquetas de página.
- Comprimir conserva la protección con contraseña del documento; Comparar pide la contraseña de un archivo protegido; Propiedades de seguridad pregunta antes de quitar la protección.
- Correcciones y mejoras de velocidad de las pruebas: dibujar un cuadro con esquinas al mismo nivel, un radio escrito con coma decimal, el contorno de la Máscara después de cambiar su estilo, un atajo de teclado que usted había asignado ya no se lo quita la nueva tecla de Círculo, y las selecciones grandes, las curvas y las nubes largas siguen siendo rápidas.

## 1.6.2

**Fixed**
- Undo and redo are much quicker on big files, and use far less memory: each step keeps only what the edit changed instead of a copy of the whole document. On an 80 MB drawing set an edit takes about a tenth of the time, and all 30 undo steps fit even on very large files.
- Adding, moving or deleting a markup on a heavy drawing or a big scan no longer redraws the whole sheet: the page updates in a few hundredths of a second instead of up to several seconds.
- Zooming with the mouse wheel follows at once on heavy drawings; the page is drawn sharp as soon as the wheel stops, the middle of the window first. Big scans decode their picture once, so panning and zooming them is several times faster.
- Heavy CAD sheets: the first click, Erase content and reading a sheet for CAD mode are two to five times faster; Apply redactions and Sanitize on sheets without text take a couple of seconds instead of half a minute, and still remove hidden text exactly as before.
- Thumbnails of heavy sheets appear almost at once.
- The split view now follows night mode, thin lines, Show markups, field shading and the layers you show or hide.
- Filling in a form field that appears on several pages updates every page that shows it.
- At 125%, 150% and 175% Windows display scaling, big pages no longer leave thin lines of old pixels at tile and page edges.
- Delete comments works again on documents with markups.
- KanzonasPDF no longer closes suddenly when you search, select or copy text on certain pages (a picture or drawing marked with alternate text inside other alternate text, which crashed the PDF engine).

## 1.6.2 (es)

**Correcciones**
- Deshacer y rehacer son mucho más rápidos en archivos grandes y usan mucha menos memoria: cada paso guarda solo lo que cambió la edición en lugar de una copia de todo el documento. En un juego de planos de 80 MB una edición tarda una décima parte, y los 30 pasos de deshacer caben incluso en archivos muy grandes.
- Agregar, mover o eliminar una marca en un plano pesado o un escaneo grande ya no vuelve a dibujar toda la hoja: la página se actualiza en unas centésimas de segundo en lugar de hasta varios segundos.
- El zoom con la rueda del mouse sigue al instante en planos pesados; la página se dibuja nítida en cuanto la rueda se detiene, primero el centro de la ventana. Los escaneos grandes decodifican su imagen una sola vez, así que desplazarlos y hacer zoom es varias veces más rápido.
- Planos CAD pesados: el primer clic, Borrar contenido y la lectura de una hoja para el modo CAD son de dos a cinco veces más rápidos; Aplicar redacciones y Sanear en hojas sin texto tardan un par de segundos en lugar de medio minuto, y siguen quitando el texto oculto exactamente igual que antes.
- Las miniaturas de las hojas pesadas aparecen casi al instante.
- La vista dividida ahora sigue al modo nocturno, las líneas finas, Mostrar marcas, el sombreado de campos y las capas que muestra u oculta.
- Llenar un campo de formulario que aparece en varias páginas actualiza todas las páginas que lo muestran.
- Con la escala de pantalla de Windows al 125%, 150% y 175%, las páginas grandes ya no dejan líneas finas de píxeles viejos en los bordes de los mosaicos y de la página.
- Eliminar comentarios vuelve a funcionar en documentos con marcas.
- KanzonasPDF ya no se cierra de repente al buscar, seleccionar o copiar texto en ciertas páginas (una imagen o un dibujo marcado con texto alternativo dentro de otro texto alternativo, que hacía fallar el motor PDF).

## 1.6.1

**Fixed**
- Editing pages with many markups is much faster: with 1,000 markups on a page, adding them takes under half a second instead of over three, moving them half a second instead of thirteen, and deleting them a third of a second instead of four.
- Moving a markup no longer redraws it: it lands exactly where you put it, and a box made by another program no longer grows slightly each time it is moved.
- Long documents: inserting, deleting and turning pages no longer freeze the window (inserting 500 pages into a 2,000-page set took about 9 seconds, now a tenth of a second); thumbnails are no longer redrawn when you switch tabs; autosave, big forms and the markups list are much quicker.
- Every mouse move stays instant: selecting text, hovering over pages with many markups, Edit objects and Edit text, and the preview of CAD commands on big selections.
- Heavy drawings: CAD edits and copies are two to three times faster, undo takes far less memory, snapping is ready sooner, and night mode draws ten times faster.
- Restyling or editing a comment's markup no longer deletes the replies to it, and locking or hiding a measurement keeps its label.
- A value being typed in a form field is no longer lost when a page is moved, turned or deleted.
- Snapping follows Crop pages and the layers you show or hide.
- The selection highlight and repainting no longer lag when thousands of markups are selected or under a CAD selection box.

## 1.6.1 (es)

**Correcciones**
- Editar páginas con muchas marcas es mucho más rápido: con 1,000 marcas en una página, agregarlas tarda menos de medio segundo en lugar de más de tres, moverlas medio segundo en lugar de trece, y eliminarlas un tercio de segundo en lugar de cuatro.
- Mover una marca ya no la vuelve a dibujar: queda exactamente donde la pone, y un recuadro hecho por otro programa ya no crece un poco cada vez que se mueve.
- Documentos largos: insertar, eliminar y girar páginas ya no congela la ventana (insertar 500 páginas en un juego de 2,000 tardaba unos 9 segundos, ahora una décima de segundo); las miniaturas ya no se vuelven a dibujar al cambiar de pestaña; el autoguardado, los formularios grandes y la lista de marcas son mucho más rápidos.
- Cada movimiento del mouse sigue siendo instantáneo: seleccionar texto, pasar sobre páginas con muchas marcas, Editar objetos y Editar texto, y la vista previa de los comandos CAD con selecciones grandes.
- Planos pesados: las ediciones y copias CAD son dos a tres veces más rápidas, deshacer usa mucha menos memoria, el ajuste a objetos está listo antes y el modo nocturno dibuja diez veces más rápido.
- Cambiar el estilo o editar la marca de un comentario ya no elimina sus respuestas, y bloquear u ocultar una medida conserva su etiqueta.
- Un valor que se está escribiendo en un campo de formulario ya no se pierde al mover, girar o eliminar una página.
- El ajuste a objetos sigue a Recortar páginas y a las capas que muestra u oculta.
- El resaltado de la selección y el redibujado ya no se retrasan cuando hay miles de marcas seleccionadas o dentro de un recuadro de selección CAD.

## 1.6

**New**
- The Home tab starts with the three ways the mouse works: Select, Hand and CAD.
- CAD mode commands work as in AutoCAD both ways: select first and then the command, or the command first, then select and press Enter (or right-click).
- Trim asks for the cutting edges first (select them and press Enter, or just Enter to let every line cut), then cuts up to those.

**Fixed**
- CAD mode's selection takes everything at once: the drawing's lines, text and pictures and your markups on it, by click, box or lasso (the boxes only took markups before, so on a plain drawing nothing was selected). Move, Copy, Rotate, Delete and the other CAD commands work on all of it together, and one Ctrl+Z undoes it.
- Moving a text box, stamp or measurement no longer turns its words into page text, and moving the drawing's own text no longer removes a text box lying over it.
- Moving a whole sheet's text in CAD mode is much faster (45 s down to about 3 s on a heavy sheet) and uses far less memory.
- With cutting edges chosen, Trim leaves a line that crosses none of them instead of deleting it.
- Arrow keys and the right-click Delete work on the whole CAD selection; a locked comment can't be picked up through its comment card.

## 1.6 (es)

**Novedades**
- La pestaña Inicio empieza con las tres maneras de usar el mouse: Seleccionar, Mano y CAD.
- Los comandos del modo CAD funcionan como en AutoCAD de las dos maneras: seleccionar primero y luego el comando, o el comando primero, luego seleccionar y presionar Enter (o clic derecho).
- Recortar pide primero los bordes de corte (selecciónelos y presione Enter, o solo Enter para que corten todas las líneas) y luego recorta hasta ellos.

**Correcciones**
- La selección del modo CAD toma todo a la vez: las líneas, el texto y las imágenes del dibujo y sus marcas encima, con clic, recuadro o lazo (antes los recuadros solo tomaban marcas, así que en un dibujo sin marcas no se seleccionaba nada). Mover, Copiar, Girar, Eliminar y los demás comandos CAD trabajan sobre todo junto, y un solo Ctrl+Z lo deshace.
- Mover un cuadro de texto, un sello o una medida ya no convierte sus palabras en texto de la página, y mover el texto propio del dibujo ya no quita un cuadro de texto que esté encima.
- Mover todo el texto de un plano en el modo CAD es mucho más rápido (de 45 s a unos 3 s en un plano pesado) y usa mucha menos memoria.
- Con bordes de corte elegidos, Recortar deja una línea que no cruza ninguno en lugar de borrarla.
- Las teclas de flecha y Eliminar del clic derecho trabajan sobre toda la selección CAD; un comentario bloqueado no se puede tomar a través de su tarjeta.

## 1.5.1

**Fixed**
- Text added after saving showed no letters. It shows now.
- Save asks before replacing a file another program changed, and a file already open in another window isn't opened twice.
- Editing big plan sets is much quicker (each markup or change on a 200-sheet set: 3 s before, under half a second now).
- Sanitize and Apply redactions remove every script and program-launching link, and the data typed into forms.
- A second digital signature no longer breaks the first, and signed PDFs are always recognized.
- Forms: renaming fields, maximum length, dropdown values, fields on turned pages, tab order, and blank forms staying fillable after protecting them.
- Moving pages could show one page twice and put markups on the wrong page.
- Cut no longer applies pending redactions or removes letters from the lines around; Replace warns when text runs over.
- A bad settings value can no longer stop KanzonasPDF from starting.
- Printing follows each markup's "print" setting, shows its progress and can be canceled.
- Combining files keeps a PDF's copy protection; many smaller fixes.

## 1.5.1 (es)

**Correcciones**
- El texto agregado después de guardar no mostraba letras. Ahora se ve.
- Guardar pregunta antes de reemplazar un archivo que otro programa cambió, y un archivo ya abierto en otra ventana no se abre dos veces.
- Editar juegos de planos grandes es mucho más rápido (cada marca o cambio en un juego de 200 hojas: antes 3 s, ahora menos de medio segundo).
- Sanear y Aplicar censuras quitan todos los scripts y los vínculos que inician programas, y los datos escritos en los formularios.
- Una segunda firma digital ya no invalida la primera, y los PDF firmados siempre se reconocen.
- Formularios: cambiar el nombre de los campos, la longitud máxima, los valores de las listas desplegables, los campos en páginas giradas, el orden de tabulación, y los formularios en blanco siguen rellenables después de protegerlos.
- Mover páginas podía mostrar una página dos veces y poner marcas en la página equivocada.
- Cortar ya no aplica censuras pendientes ni quita letras de las líneas cercanas; Reemplazar avisa cuando el texto se sale.
- Un valor de configuración dañado ya no impide que KanzonasPDF se inicie.
- La impresión respeta la opción "imprimir" de cada marca, muestra su progreso y se puede cancelar.
- Combinar archivos conserva la protección contra copia de un PDF; muchas correcciones menores.

## 1.5

**New**
- Spanish: the whole app and its manual (File > Preferences > General > Language).
- Update now for installed copies: KanzonasPDF downloads the new version, checks it and installs it, then opens again.
- The update box lists what changed since your version, and KanzonasPDF also checks for updates while it stays open.
- Mouse mode: Standard, Hand or CAD, each with its own options (File > Preferences > Mouse).
- CAD mode selects like CAD: click, move, click for a box (left to right selects what's inside, right to left what it touches), or hold the button and draw a lasso; what it will select lights up as you go.
- A CAD tab (in CAD mode) with Move, Copy, Rotate, Scale, Mirror, Delete, Align, Array and Trim, plus the markup, measuring, snapping and clean-up tools you need next to them.
- A CAD command line at the bottom: type M, CO, RO, TR... (or any command's name) and press Enter, as in AutoCAD.
- In CAD mode, one-letter tool shortcuts can keep working (File > Preferences > Mouse). If you used the CAD-style mouse before, they still work.
- Free page movement: drag the page anywhere, even when it fits in the window.
- View > Go to: next, previous, first and last page, and Go to page (Ctrl+G). Home and End go to the first and last page.
- Faster on big CAD drawings: moving, copying, arrays and trimming are many times quicker.

**Fixed**
- Documents open while a setup updates KanzonasPDF, or while Windows shuts down, reopen at the next start when File > Preferences > Start-up and opening > "Reopen the documents..." is on, and their unsaved changes are kept as backups.
- CSV exports can't start a spreadsheet formula.
- The paragraph edit box always covers the whole paragraph.
- A straight level or vertical line selected with Edit objects rotates about its middle, has its handles on it, and can be brought forward.
- Picking another tool applies the text you were typing with Edit text.
- Ctrl+C copies a picture selected with Edit objects.
- Several smaller fixes from an outside review.

## 1.5 (es)

**Novedades**
- Español: toda la aplicación y su manual (Archivo > Preferencias > General > Idioma).
- Actualizar ahora en copias instaladas: KanzonasPDF descarga la nueva versión, la comprueba, la instala y se vuelve a abrir.
- El cuadro de actualización muestra lo que cambió desde su versión, y KanzonasPDF también busca actualizaciones mientras sigue abierto.
- Modo del mouse: Estándar, Mano o CAD, cada uno con sus propias opciones (Archivo > Preferencias > Mouse).
- El modo CAD selecciona como en CAD: clic, mover, clic para un recuadro (de izquierda a derecha selecciona lo que queda dentro, de derecha a izquierda lo que toca), o mantenga presionado el botón y dibuje un lazo; lo que seleccionará se resalta mientras lo dibuja.
- Una pestaña CAD (en el modo CAD) con Mover, Copiar, Girar, Escalar, Simetría, Eliminar, Alinear, Matriz y Recortar, además de las herramientas de marcas, medición, ajuste y limpieza que se necesitan junto a ellos.
- Una línea de comandos CAD en la parte inferior: escriba M, CO, RO, TR... (o el nombre de cualquier comando) y presione Enter, como en AutoCAD.
- En el modo CAD, los atajos de una letra de las herramientas pueden seguir funcionando (Archivo > Preferencias > Mouse). Si usaba el mouse estilo CAD antes, siguen funcionando.
- Movimiento libre de la página: arrastre la página a cualquier lugar, aunque quepa en la ventana.
- Ver > Ir a: página siguiente, anterior, primera y última, e Ir a la página (Ctrl+G). Inicio y Fin van a la primera y a la última página.
- Más rápido en dibujos CAD grandes: mover, copiar, las matrices y recortar son mucho más rápidos.

**Correcciones**
- Los documentos abiertos mientras un instalador actualiza KanzonasPDF, o mientras Windows se apaga, se vuelven a abrir en el siguiente inicio cuando Archivo > Preferencias > Inicio y apertura > "Volver a abrir los documentos..." está activado, y sus cambios sin guardar se conservan como copias de seguridad.
- Las exportaciones CSV no pueden iniciar una fórmula de hoja de cálculo.
- El cuadro de edición de párrafos siempre cubre el párrafo entero.
- Una línea recta horizontal o vertical seleccionada con Editar objetos gira sobre su centro, tiene sus controladores sobre ella y se puede traer hacia adelante.
- Al elegir otra herramienta se aplica el texto que estaba escribiendo con Editar texto.
- Ctrl+C copia una imagen seleccionada con Editar objetos.
- Varias correcciones menores de una revisión externa.
