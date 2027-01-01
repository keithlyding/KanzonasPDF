"""The user manual in French: Help > User manual (F1) when the interface is in French
(manual.manual_html() picks it). 1.23 (the owner, 18 Dec 2026: "I want the manual too in both
German and French"), translated with AI and corrected as readers report what reads wrong.

A translation of manual.MANUAL with the same HTML: the same <h2 id="..."> chapters and
<h3 id="..."> topics (ids in English), tables, lists and links. Names from the interface are
written exactly as kanzonas/locale/fr.po translates them (without the access key), so the
build's check that every menu command is in the manual also works in French, and keys as the
French menus show them (Ctrl, Maj, Suppr). Keep it in step with the English.
"""

MANUAL = """
<h1>Manuel d'utilisation de KanzonasPDF</h1>
<p>Un lecteur et éditeur de PDF gratuit. Choisissez un chapitre ci-dessous ou dans le sommaire à gauche (les rubriques de chaque chapitre figurent sous celui-ci). Ou effectuez une recherche : tapez dans la zone en haut ; les emplacements trouvés sont répertoriés à gauche, Entrée (ou F3) passe au suivant et Maj+Entrée (Maj+F3) au précédent. Les mots entre guillemets ne sont trouvés qu'en tant que mots entiers : "arc" trouve Arc, mais pas « démarche » ni « arcs ». Les flèches en haut, ou Alt+Gauche et Alt+Droite, permettent de revenir en arrière et d'avancer parmi les emplacements que vous avez ouverts. Lorsqu'un outil est sélectionné, F1 ouvre sa rubrique. A&minus; et A+ (Ctrl+Moins, Ctrl+Plus) modifient la taille du texte. Le dernier chapitre, <b>Toutes les commandes</b>, répertorie chaque commande avec son raccourci et ce qu'elle fait.</p>

<h2 id="start">Prise en main</h2>
<p class="intro">Ouvrir, créer et enregistrer des PDF, et vous repérer dans la fenêtre : le ruban en
haut, les panneaux sur les côtés et la barre en bas.</p>
<h3 id="start-0">Ouvrir un PDF</h3>
<p class="shortcut">Ctrl+O</p>
<p class="where">Fichier &gt; Ouvrir... ; Fichier &gt; Fichiers récents</p>
<ol>
<li>Choisissez <b>Fichier &gt; Ouvrir...</b>, ou faites glisser un fichier sur la fenêtre.</li>
<li>Sélectionnez le PDF.</li>
</ol>
<p>Chaque fichier s'ouvre dans son propre onglet, à la page et au zoom où vous l'aviez laissé. L'onglet au premier plan porte une ligne
bleue en haut ; les noms des autres sont un peu plus pâles.</p>
<p>Tous les onglets ont la même largeur : un nom long est raccourci au milieu (sa fin reste visible), et
pointer sur un onglet affiche le nom complet et le dossier.</p>
<p>Un onglet affiche le nom du fichier sans l'extension .pdf, pour qu'il en tienne davantage ; la
barre de titre affiche le nom complet.</p>
<p>Lorsque plus d'onglets sont ouverts qu'il n'en tient à cette largeur, ils se rétrécissent tous
ensemble pour tenir dans la fenêtre. Ce n'est que lorsqu'ils ne peuvent plus rétrécir que deux
petites flèches apparaissent à côté, pour faire défiler les onglets.</p>
<p><b>Ctrl+Tab</b> passe à l'onglet suivant et <b>Ctrl+Maj+Tab</b> au précédent, en revenant
du dernier au premier, comme dans les navigateurs web. La flèche à l'extrémité droite des onglets répertorie
tous les documents ouverts : choisissez-en un pour l'afficher, quel que soit leur nombre.</p>
<p>Lorsque KanzonasPDF est déjà ouvert, un PDF ouvert depuis l'Explorateur, un e-mail ou un navigateur s'ouvre dans
un nouvel onglet de celui-ci, et la fenêtre passe au premier plan (restaurée si elle était réduite). Ouvrir un
fichier déjà ouvert bascule sur son onglet ; si le fichier a été modifié sur le disque depuis son
ouverture, l'onglet l'affiche tel qu'il est maintenant (en demandant d'abord si l'onglet contient des modifications non enregistrées).</p>
<h3 id="start-1">Créer un nouveau PDF</h3>
<p class="shortcut">Ctrl+N</p>
<p class="where">Fichier &gt; Nouveau PDF... ; onglet Pages</p>
<ol>
<li>Choisissez <b>Fichier &gt; Nouveau PDF...</b>.</li>
<li>Choisissez le format de page (Lettre US, Légal US, Tabloïd, ANSI C à E, ARCH A à E, A4 à A0) et
l'orientation portrait ou paysage, ou tapez vos propres <b>Largeur</b> et <b>Hauteur</b> (en pouces, millimètres ou
points : le format devient <b>Personnalisé</b>).</li>
</ol>
<p>Un onglet nommé Sans titre 1 s'ouvre avec une page vierge. Ajoutez des pages avec <b>Pages &gt; Insérer une page vierge
après la page actuelle</b> ou <b>Pages &gt; Insérer des pages depuis un fichier...</b> (PDF et images), et
dessinez, tapez ou signez dessus comme sur n'importe quel PDF. Il n'est enregistré nulle part tant que vous ne l'enregistrez pas : Enregistrer demande
où, comme Enregistrer sous, et le fermer après des modifications demande s'il faut l'enregistrer.</p>
<p class="tip">Cochez <b>Ne plus demander</b> pour toujours utiliser le format choisi. Modifiez-le, ou revenez
à la question, dans Préférences &gt; Pages et affichage &gt; Format de page des nouveaux PDF.</p>
<p>Sans document ouvert, Insérer une page vierge crée un nouveau PDF de la même façon, et Insérer des pages depuis
un fichier crée un nouveau PDF non enregistré à partir des fichiers choisis. Lorsque les fichiers comprennent des images, Insérer
des pages depuis un fichier propose <b>Rendre les images interrogeables (reconnaître le texte, OCR)</b>, comme Créer un PDF
à partir d'images (le même choix, mémorisé) : le texte des pages créées à partir d'images est
reconnu une fois qu'elles sont insérées.</p>
<h3 id="start-2">Enregistrer</h3>
<p class="shortcut">Ctrl+S</p>
<p class="where">Fichier &gt; Enregistrer ; Fichier &gt; Enregistrer sous...</p>
<p><b>Enregistrer sous...</b> (Ctrl+Maj+S) enregistre sous un autre nom ou dans un autre dossier. Enregistrer est grisé tant qu'il n'y a rien à enregistrer (aucune modification depuis le dernier enregistrement). Pour une
copie d'archivage, voir <b>Enregistrer en PDF/A</b> dans <a href="#document">Outils de document</a>.</p>
<p>Un fichier ouvert dans un onglet n'est jamais écrasé : Enregistrer sous, Enregistrer en PDF/A, Extraire des pages,
Combiner des fichiers, les copies enregistrées par Compresser, Horodatage et la signature numérique, ainsi qu'une pièce
jointe enregistrée indiquent que le fichier est ouvert et n'écrivent rien. Fermez d'abord son onglet, ou enregistrez sous un autre
nom. (Enregistrer sous avec le nom même du document l'enregistre.)</p>
<h3 id="start-undo">Annuler et rétablir</h3>
<p class="shortcut">Ctrl+Z</p>
<p class="where">Édition &gt; Annuler ; Édition &gt; Rétablir ; les flèches à gauche des onglets du ruban</p>
<p><b>Rétablir</b> correspond à Ctrl+Y ou Ctrl+Maj+Z. Ce qui était sélectionné reste sélectionné après une annulation ou un rétablissement (sauf si l'étape l'a supprimé). Jusqu'à
100 étapes sont conservées. Chaque étape ne conserve que ce que la modification a changé : annuler et rétablir sont donc rapides
et les 100 étapes tiennent même pour de très gros PDF. L'historique reste malgré tout dans un budget de mémoire
(256 Mo par document, 512 Mo pour l'ensemble des documents ouverts ; les étapes les plus anciennes disparaissent en premier).</p>
<p>Annulez ou rétablissez jusqu'au point du dernier enregistrement du document (ou de son ouverture) et l'* de son onglet
disparaît : il n'y a rien à enregistrer. Une étape de plus dans un sens ou dans l'autre le fait réapparaître.</p>
<p class="tip">Lorsque Annuler devient gris avant que vous soyez revenu au point de départ, les étapes précédentes
dépassent les 100 conservées (ou le budget de mémoire) et ne peuvent pas être annulées. Le fichier tel qu'il a été ouvert reste
sur le disque tant que vous ne l'écrasez pas en enregistrant.</p>
<h3 id="start-5">Fermer KanzonasPDF</h3>
<p class="shortcut">Alt+F4</p>
<p class="where">Fichier &gt; Quitter</p>
<p>Avec un seul document ouvert, il vous est demandé de l'enregistrer s'il contient des modifications non enregistrées. Avec plusieurs
documents ouverts, une seule question vous est posée : elle répertorie ceux qui ont des modifications non enregistrées et propose <b>Tout
enregistrer</b>, <b>Ne pas enregistrer</b> ou <b>Annuler</b> (Annuler laisse tout ouvert). Lorsqu'aucun n'a de
modifications non enregistrées, elle demande « Les fermer tous et quitter ? » ; désactivez-la dans Préférences &gt; Démarrage et ouverture
&gt; <b>Demander avant de fermer KanzonasPDF avec plusieurs documents ouverts</b>. Fermer un onglet
(<b>Fichier &gt; Fermer l'onglet</b>, Ctrl+W) ne pose la question que pour ce document.</p>
<h3 id="start-6">Ruban</h3>
<p>Les commandes sont regroupées dans des onglets : Accueil, Annoter, Dessin, Mesure, Organiser, Révision, Protéger, Formulaires,
Pages, Imprimer, Affichage, Lecture et CAO. Ouvrir, enregistrer, imprimer, annuler, rétablir, Retour et Avancer se trouvent à gauche des
onglets, et la zone Rechercher (avec son nombre de résultats et ses flèches haut et bas) à leur droite.</p>
<p align="center"><img src="kz:ribbon/Home/Tools"><br><span class="cap">Le groupe Outils de l'onglet
Accueil</span></p>
<p>L'onglet <b>Annoter</b> ne contient que des annotations : commentaires, notes, zones de texte, bulles d'appel, tampons,
légendes, formes et icônes de fichiers joints. Les annotations restent modifiables dans n'importe quel lecteur PDF (Adobe Reader,
navigateurs) tant que vous ne les aplatissez pas. Tout le reste de ce que vous ajoutez (images, texte tapé avec Modifier le texte,
signatures, initiales, dates) est écrit dans la page elle-même : dans un lecteur, il a donc l'aspect et le comportement d'un contenu
aplati ; Modifier le texte et Modifier les objets (onglet Accueil) permettent toujours de le modifier ici, comme dans Acrobat et
PDF-XChange.</p>
<p>Le ruban est compact : deux rangées de boutons, et chaque onglet tient sur un écran de 1366 pixels de large, en
anglais, en espagnol et en italien. Les commandes moins utilisées partagent un bouton avec une flèche à côté :
cliquez sur le bouton pour la commande qu'il affiche, ou sur la flèche pour les autres (le bouton affiche alors
la dernière utilisée).</p>
<ul>
<li>Onglet Accueil : la flèche de Surligner contient Surlignage de zone, Souligner et Barrer ; celle de Commentaire, Note ;
celle de Zone de texte, Bulle d'appel ; celle de Signer, Initiales. Zoom arrière et Zoom avant sont des icônes sous Taille
réelle.</li>
<li>Onglet Annoter : la flèche de Surligner contient Surlignage de zone ; celle de Commentaire, Note ; celle de Bulle d'appel, Zone de
texte.</li>
<li>Onglet Pages : la flèche d'En-tête et pied de page contient Filigrane et Arrière-plan ; celle d'Extraire,
Remplacer.</li>
</ul>
<p>D'autres sont répertoriées sous la flèche étroite à l'extrémité droite d'un groupe : Paramètres de la grille à côté
des boutons d'accrochage, Monter et Descendre dans le groupe Organiser de l'onglet Pages, Pièces jointes et
Renvois de feuilles dans son groupe Document, Réduire et Noms de groupe dans le groupe Ruban de l'onglet Affichage,
Aligner dans le groupe Modifier de l'onglet CAO. Si la fenêtre est trop étroite pour un onglet, faites-le défiler latéralement
avec la molette de la souris ou la fine barre située dessous.</p>
<p><b>Modifier le ruban</b> (menu Affichage) :</p>
<ul>
<li><b>Affichage &gt; Afficher les noms de groupe sur le ruban</b> ajoute un nom sous chaque groupe de boutons (un
peu plus haut, comme dans Microsoft Office).</li>
<li><b>Affichage &gt; Afficher la barre de menus</b> (Ctrl+Maj+M) masque ou affiche la barre de menus Fichier, Édition, Affichage...
Lorsqu'elle est masquée, le bouton &#9776; à droite des onglets du ruban contient tous les menus, et
tous les raccourcis clavier fonctionnent toujours.</li>
<li><b>Affichage &gt; Réduire le ruban</b> (Ctrl+F1, ou double-cliquez sur un onglet) n'affiche que les noms des onglets.
Cliquez sur un onglet pour l'ouvrir un instant : il se referme lorsque vous utilisez une commande, cliquez ailleurs
dans la fenêtre ou appuyez sur Échap (ce clic ne fait rien d'autre). Double-cliquez sur un onglet pour garder le
ruban ouvert.</li>
<li>Décochez <b>Affichage &gt; Ruban (au lieu des barres d'outils)</b> pour les barres d'outils compactes classiques (le zoom,
le numéro de page et Rechercher reviennent alors dans la barre d'outils du haut).</li>
</ul>
<p>Les menus contiennent toujours toutes les commandes. Le menu <b>Outils</b> répertorie tous les outils : Sélection, Main,
Modifier le texte et Modifier les objets d'abord, les autres dans des sous-menus par type : Annotations, Formes, Mesurer, Signer,
Champs de formulaire, Outils de page et Dessin.</p>
<h3 id="start-statusbar">Barre du bas</h3>
<p>En bas à droite : la navigation entre les pages (première, précédente, numéro de page, suivante, dernière page), Page
entière, Pleine largeur, Taille réelle, un curseur de zoom et la zone de zoom avec zoom arrière et zoom avant, comme
PDF-XChange Editor. La liste de la zone de zoom contient Pleine largeur, Ajuster au contenu, Page entière et Ajuster à la
page et aux annotations après ses pourcentages. Viennent ensuite le format de la page et la position du pointeur sur celle-ci (« 8.50 &times; 11.00
in&nbsp;&nbsp;(1.25, 3.40) » : depuis le coin supérieur gauche de la page telle qu'elle est affichée, dans les
unités des règles), <b>Réutiliser</b>, et l'échelle de dessin de la page actuelle (en gris clair, « non définie », lorsqu'elle n'en a
pas ; cliquez dessus pour la définir).</p>
<p>Dans une fenêtre étroite (ancrée sur une moitié de l'écran, par exemple), la barre conserve la navigation entre les pages et la
zone de zoom et masque le reste jusqu'à ce que tout tienne : d'abord la position du pointeur, puis le curseur de zoom, les
trois boutons de zoom (Page entière, Pleine largeur, Taille réelle), Réutiliser et l'échelle. Ils réapparaissent lorsque la fenêtre est de nouveau assez large.</p>
<p><b>Réutiliser</b> activé (par défaut) : après avoir dessiné une annotation, son outil reste sélectionné pour la
suivante. Désactivé : l'outil revient à celui du mode de souris (Sélection, Main ou Modifier les objets), comme
le bouton Reuse de Bluebeam. Dans les deux cas, ce que vous avez dessiné reste sélectionné : Propriétés permet donc de
le modifier.</p>
<p class="tip">Un message de la barre du bas trop long pour la place disponible à gauche des commandes de page se termine
par « ... » : survolez-le pour le lire en entier.</p>
<h3 id="start-3">Panneaux</h3>
<p class="where">Menu Affichage ; la barre des panneaux sur le bord gauche</p>
<p>Touches : F4 Pages, F9 Signets, F6 Propriétés, F8 Coffre à outils, F7 Liste des annotations, F10 Vue fractionnée.</p>
<p>Pages, Signets, Calques, Objets et Jeux s'ouvrent à gauche, Propriétés et le Coffre à outils à
droite, la Liste des annotations en bas. <b>Affichage &gt; Panneau Calques</b>, <b>Panneau Objets</b>
et <b>Panneau Jeux</b> ouvrent et ferment les trois autres (Affichage &gt; Raccourcis clavier... permet de leur attribuer
des touches). Chaque touche, commande de menu et icône de la barre des panneaux ouvre son panneau, ou le ferme lorsqu'il est
affiché.</p>
<p><b>Plusieurs panneaux à la fois :</b> les panneaux ouverts du même côté sont empilés les uns au-dessus des autres.
Faites glisser la poignée située entre deux d'entre eux pour donner plus de hauteur à l'un, et la poignée située entre les panneaux
et la page pour élargir ce côté.</p>
<p><b>Déplacer un panneau :</b> faites-le glisser par son titre vers l'autre côté ou vers un autre emplacement à part
(au-dessus ou au-dessous des panneaux qui s'y trouvent), ou sur un autre panneau pour en faire les deux onglets d'un même panneau. Ou
cliquez avec le bouton droit sur son titre &gt; <b>Déplacer sur le côté gauche</b> ou <b>Déplacer sur le côté droit</b> ; le
reste de ce menu répertorie les panneaux et barres d'outils à afficher ou masquer.</p>
<p>Les panneaux ouverts à la fermeture de KanzonasPDF (leurs côtés, leurs tailles et celui qui est au premier plan
lorsque des panneaux sont en onglets) réapparaissent au démarrage suivant. Une fenêtre dans laquelle un onglet est détaché
démarre avec les panneaux de la fenêtre d'origine. La Vue fractionnée démarre toujours fermée.</p>
<h3 id="start-7">Barre des panneaux</h3>
<p class="where">Les icônes du bord gauche</p>
<p>Elles ouvrent les panneaux Pages, Signets, Calques, Objets, Jeux, Propriétés, Coffre à outils et Liste des
annotations, autant à la fois que vous le souhaitez ; une icône allumée correspond à un panneau affiché. Cliquez de nouveau sur une icône allumée pour
fermer son panneau et gagner de la place pour la page (un panneau qui est un onglet derrière un autre passe d'abord
au premier plan). L'icône Pièces jointes s'y trouve également.</p>
<p class="tip"><b>Affichage &gt; Afficher la barre des panneaux (bord gauche)</b> masque la barre ; le menu Affichage et
le bouton de fermeture de chaque panneau permettent toujours d'ouvrir et de fermer les panneaux.</p>
<h3 id="start-4">Un document dans sa propre fenêtre</h3>
<p class="shortcut">Ctrl+Maj+N</p>
<p class="where">Affichage &gt; Déplacer l'onglet vers une nouvelle fenêtre ; clic droit sur un onglet &gt; Déplacer vers une nouvelle fenêtre</p>
<p>Pour un second écran : faites glisser un onglet vers le haut ou vers le bas hors de la barre d'onglets et relâchez-le, ou utilisez l'une des
commandes ci-dessus. Le document n'est pas rouvert : les modifications non enregistrées et l'historique d'annulation suivent. Déposez un
onglet sur les onglets d'une autre fenêtre KanzonasPDF (ou cliquez dessus avec le bouton droit &gt; <b>Déplacer vers la fenêtre</b>) pour l'y
déplacer.</p>
<p>Chaque fenêtre a ses propres panneaux, outils et zone Rechercher, avec les mêmes paramètres. Les options d'affichage
(grille, accrochage, zones de commentaire, mise en évidence des champs de formulaire, affichage des annotations, vérification de l'orthographe, thème, mode
de souris) sont les mêmes dans toutes les fenêtres : modifiez-en une et le menu de chaque fenêtre suit.</p>
<p>Fermer le dernier onglet d'une fenêtre détachée ferme cette fenêtre. Fermer la fenêtre principale (la
première) les ferme toutes, et la réouverture des derniers fichiers au démarrage restaure les
documents de toutes les fenêtres, dans la fenêtre principale. Fermer une fenêtre détachée contenant plusieurs
documents ne pose la question que pour les documents de cette fenêtre.</p>
<h3 id="start-8">Palette de commandes</h3>
<p class="shortcut">Ctrl+Maj+P</p>
<p class="where">Aide &gt; Palette de commandes... ; onglet Affichage</p>
<ol>
<li>Ouvrez la palette de commandes.</li>
<li>Tapez quelques lettres de ce que vous voulez faire.</li>
<li>Choisissez la commande dans la liste ; Entrée exécute la première.</li>
</ol>
<p>Toutes les commandes de menu et tous les outils s'y trouvent avec leur menu et leur raccourci : inutile de les chercher
sur le ruban. Les lettres doivent seulement apparaître dans l'ordre (« enr so » trouve Enregistrer sous, « pivo g »
trouve Faire pivoter la page vers la gauche), et les commandes exécutées récemment depuis la palette apparaissent en premier.</p>
<h3 id="start-13">Thème</h3>
<p class="where">Affichage &gt; Thème</p>
<p>Comme Windows (Comme le système sous Linux et macOS), Clair ou Sombre. Les menus, y compris les menus contextuels,
suivent le thème ; le gris autour des pages reste gris.</p>
<p><b>Affichage &gt; Afficher les libellés dans les barres d'outils</b> ajoute des noms sous les icônes. Survolez n'importe quel
bouton ou zone d'une barre d'outils ou du ruban pour afficher une info-bulle indiquant ce qu'il fait et son raccourci clavier (celui
que vous avez défini dans Raccourcis clavier) ; un bouton qui regroupe plusieurs outils (Formes, Mesure) nomme
l'outil qu'il affiche et sa touche. Dans l'onglet CAO, l'info-bulle donne les lettres à taper sur la ligne de
commande (Déplacer : tapez M et appuyez sur Entrée).</p>
<h3 id="start-9">Mode nuit (lignes blanches sur noir)</h3>
<p class="shortcut">F12</p>
<p class="where">Menu Affichage ; onglet Affichage ; Préférences &gt; Pages et affichage</p>
<p>Dessine les pages comme un écran de CAO. La luminosité est inversée et les couleurs sont conservées : les traits
et le texte noirs deviennent blancs sur une feuille noire, tandis qu'un trait rouge reste rouge et un surlignage jaune reste
jaune. Les images et les numérisations sont également inversées, comme un négatif.</p>
<p>Seul l'écran change : l'impression, l'exportation, Capturer une zone et le fichier enregistré sont les mêmes que
d'habitude. Votre choix est mémorisé.</p>
<h3 id="start-10">Améliorer les traits fins</h3>
<p class="where">Menu Affichage ; Préférences &gt; Pages et affichage ; activé par défaut</p>
<p>Chaque trait est dessiné avec une largeur d'au moins un pixel d'écran, comme l'option du même nom d'Acrobat.
Les dessins de CAO utilisent des traits très fins (un dixième de point ou moins) ; à leur largeur réelle, ils ne couvrent
qu'une partie d'un pixel d'écran en zoom arrière et apparaissent gris pâle. Avec cette option activée, ils restent foncés
et lisibles à n'importe quel zoom.</p>
<p>Seul l'écran change : l'impression, l'exportation, l'OCR, Comparer et le fichier enregistré utilisent les largeurs
de trait réelles. Votre choix est mémorisé.</p>
<h3 id="start-11">Afficher les épaisseurs de ligne</h3>
<p class="where">Menu Affichage ; la flèche du groupe Rendu de l'onglet Affichage ; Préférences &gt; Pages et
affichage ; activé par défaut</p>
<p>Les traits sont dessinés avec les largeurs que leur donne le dessin. Désactivez cette option pour dessiner tous les traits du
dessin de la page en fin, avec une largeur d'un pixel d'écran, comme le font les programmes de CAO lorsque les épaisseurs de ligne sont masquées : un contour
épais et une ligne de cote fine se ressemblent, et les traits proches restent distincts en zoom arrière.
Les annotations conservent leurs propres largeurs.</p>
<p>Seul l'écran change : l'impression, l'exportation, l'OCR, Comparer et le fichier enregistré utilisent les largeurs
de trait réelles. Votre choix est mémorisé.</p>
<h3 id="start-12">Annotations hors de la page</h3>
<p>Placez des annotations, des images et des feuilles capturées n'importe où dans le gris autour d'une page : à côté d'un
dessin, ou d'autres feuilles collées à côté pour reconstituer un plan réparti sur plusieurs
feuilles (Capturer une zone, Maj+P, les garde nettes). Une page avec des annotations à côté reçoit juste la
place dont elles ont besoin, de ces côtés (la même à gauche et à droite, pour que les pages restent alignées ; avec
deux pages côte à côte, la page suivante se décale pour que rien ne soit recouvert). Un clic ou un glissement dans le
gris s'applique à la page la plus proche.</p>
<p>Ces annotations sont enregistrées dans le fichier, mais <b>ne sont pas imprimées</b> sauf si vous le choisissez dans la fenêtre
Imprimer (Annotations hors des pages), et les autres programmes PDF comme Acrobat ne les affichent pas (dans
Acrobat, vous pouvez tout au plus les voir en faisant un zoom arrière) : utilisez-les donc pour vos propres notes.</p>
<p class="tip">Pour donner cette place à tout le monde, utilisez plutôt <b>Pages &gt; Ajouter de l'espace autour de la page...</b> :
cet espace fait partie de la page.</p>
<ul>
<li><b>Affichage &gt; Ajuster à la page et aux annotations</b> (également dans la liste de la zone de zoom) affiche une page avec
tout ce qui se trouve à côté ; Page entière et Pleine largeur ajustent les pages comme toujours.</li>
<li><b>Révision &gt; Afficher les annotations</b> les masque ou les affiche toutes ; <b>Afficher les annotations sur la page</b>
et <b>Afficher les annotations hors des pages</b> masquent l'un ou l'autre type (lorsque celles hors des pages sont masquées, la
place autour des pages se resserre).</li>
<li>Nettoyer le document et Supprimer les informations masquées (lors de l'application des caviardages) suppriment les
annotations entièrement hors d'une page.</li>
</ul>
<p>La première fois dans un document que quelque chose que vous dessinez, collez ou déplacez dépasse de la page,
KanzonasPDF demande comment imprimer ces annotations : <b>Ne pas les imprimer</b>, <b>Même feuille</b> ou <b>Feuille
supplémentaire</b>. Votre réponse est le réglage de départ de la fenêtre Imprimer (vous pouvez toujours le modifier à cet endroit). Cochez
<b>Ne plus demander</b> pour ne plus voir la question.</p>


<h2 id="free">Gratuit</h2>
<p class="intro">Les versions officielles de KanzonasPDF restent gratuites, pour un usage personnel et
commercial.</p>
<ul>
<li>Pas d'abonnement ni d'expiration de période d'essai.</li>
<li>Pas de niveaux de fonctionnalités payants : les dons facultatifs ne débloquent jamais de fonctionnalités.</li>
<li>Pas de compte obligatoire ni de service cloud payant obligatoire.</li>
</ul>
<p>Le code source est disponible sous licence GNU AGPL-3.0.</p>


<h2 id="navigate">Se déplacer</h2>
<p class="intro">Tourner les pages, sauter à un endroit et revenir, zoomer et déplacer la vue, suivre et créer des liens, rechercher et
remplacer du texte, et voir deux endroits à la fois.</p>
<h3 id="navigate-0">Page suivante / précédente</h3>
<p class="where">Affichage &gt; Atteindre ; les boutons &#9664; &#9654; à côté du numéro de page dans la barre
du bas</p>
<ul><li>Page suivante ou précédente : Droite ou Gauche, Pg suiv ou Pg préc.</li><li>Première ou dernière page : Origine ou Fin.</li><li>Aller à la page : Ctrl+Alt+G.</li></ul>
<p>Tapez un numéro de page dans la zone de page et appuyez sur Entrée pour vous y rendre. <b>Affichage &gt; Atteindre &gt; Aller à
la page...</b> (Ctrl+Alt+G) place le curseur dans la zone de page, prêt pour un numéro. Avec les barres d'outils
classiques, les boutons et la zone de page se trouvent dans la barre d'outils.</p>
<p>Affichage &gt; Atteindre contient aussi <b>Page suivante</b>, <b>Page précédente</b>, <b>Première page</b> et <b>Dernière
page</b> : la palette de commandes et la ligne de commande CAO les trouvent donc aussi (« page suivante », « dernière
page »).</p>
<h3 id="navigate-1">Retour / Avancer</h3>
<p class="shortcut">Alt+Gauche / Alt+Droite</p>
<p class="where">Affichage &gt; Atteindre &gt; Retour et Avancer ; les flèches à côté d'Annuler et Rétablir, à gauche
des onglets du ruban ; les deux premiers éléments du menu affiché par un clic droit sur la page</p>
<p><b>Retour</b> revient à l'endroit où vous étiez avant un saut, au même emplacement et au même zoom, et
<b>Avancer</b> avance de nouveau après Retour. Un saut, c'est :</p>
<ul><li>suivre un lien, y compris un lien vers un autre PDF (Retour revient au document dans lequel vous
étiez, en le rouvrant si vous avez fermé son onglet) ;</li><li>un signet, Aller à la page, Première page ou Dernière
page, ou une page cliquée dans le panneau Pages ;</li><li>une annotation choisie dans la Liste des annotations ou avec
Commentaire suivant / Commentaire précédent, ou une feuille choisie dans un jeu ;</li><li>le premier résultat d'une recherche (les
résultats suivants n'ajoutent pas d'étapes).</li></ul>
<p>Le défilement et la page suivante ou précédente ne sont pas des sauts. Jusqu'à 100 étapes sont conservées dans chaque sens ; un
nouveau saut après Retour repart de là. Un lien vers une page affiche cette page à partir de l'emplacement que
le lien indique, y compris sur les feuilles tournées d'un quart de tour, et jamais si bas que la page sorte de la
fenêtre.</p>
<h3 id="navigate-2">La destination d'un lien à part</h3>
<p class="where">Clic du milieu sur un lien ; Préférences &gt; Souris &gt; Un clic du milieu sur un lien
ouvre</p>
<ol><li>Cliquez avec le bouton du milieu sur un lien vers une page du même document (en maintenant Ctrl, comme pour un clic gauche,
sauf avec l'outil Main).</li><li>La première fois, choisissez où il s'ouvre : un <b>nouvel
onglet</b> du document, à droite de son propre onglet, ou la <b>vue fractionnée</b>. Cochez <b>Mémoriser mon
choix</b> pour ne plus voir la question.</li></ol>
<p>Vous voyez où mène le lien sans quitter l'endroit où vous êtes. Le nouvel onglet est en lecture seule, et son
nom l'indique : « (lecture seule) ». Il suit chaque modification apportée dans l'onglet propre du document, mais c'est là que vous modifiez,
annotez, enregistrez et annulez (Enregistrer et Annuler dans l'onglet en lecture seule agissent sur celui-ci). Fermer l'onglet en lecture
seule laisse le document ouvert, et fermer le document ferme ses onglets en lecture seule. La vue fractionnée
est également en lecture seule.</p>
<p class="tip">Maintenir la molette enfoncée et faire glisser déplace toujours la page : seul un clic avec le
bouton du milieu ouvre le lien.</p>
<h3 id="navigate-3">Zoom avant / Zoom arrière</h3>
<p class="shortcut">Ctrl+Plus / Ctrl+Moins</p>
<p class="where">Menu Affichage ; onglet Accueil &gt; Zoom ; le curseur et la zone de zoom de la barre du
bas</p>
<p>Ctrl+molette de la souris zoome aussi, et <b>Ctrl+=</b> effectue également un zoom avant (sans Maj). <b>Pleine largeur</b> correspond à Ctrl+2, <b>Page entière</b> à Ctrl+0, <b>Ajuster au contenu</b> à Ctrl+3 et <b>Taille réelle</b> à Ctrl+1. Les quatre commandes d'ajustement se trouvent aussi à la fin de la liste de la zone de zoom.</p>
<p><b>Affichage &gt; Ajuster au contenu</b> zoome de sorte que ce qui est dessiné sur la page occupe la largeur de la fenêtre,
sans ses marges latérales vides, et conserve votre position sur la page, comme Pleine largeur : un
livre aux larges marges s'affiche plus grand sur un ordinateur portable, et un petit dessin sur une grande feuille occupe la
fenêtre d'un bord à l'autre.</p>
<p>Les annotations affichées comptent comme faisant partie du dessin ; une page vierge utilise Page entière.</p>
<p>Dans la zone de zoom, tapez un pourcentage de 10 % à 6400 % : 25.5 et 25,5 fonctionnent tous deux, de même que 1,000
pour 1000 %. Un zoom qui n'est pas un pourcentage entier s'affiche avec une décimale.</p>
<p>Avec la molette de la souris, la page suit immédiatement, un peu floue, et est redessinée nette dès que
la molette s'arrête. Les dessins lourds et les grandes numérisations se complètent de la même façon après tout zoom ou défilement,
le centre de la fenêtre en premier : la fenêtre ne les attend donc jamais.</p>
<p><b>Pleine largeur</b>, <b>Page entière</b> et <b>Ajuster au contenu</b> continuent d'ajuster lorsque la fenêtre ou un panneau
latéral change de taille, jusqu'à ce que vous choisissiez vous-même un zoom. Les documents s'ouvrent en Pleine largeur, à la page où vous étiez
la dernière fois ; modifiez ces deux réglages dans Préférences &gt; Démarrage et ouverture (<b>Zoom à l'ouverture</b> et
<b>Rouvrir à la dernière page consultée</b>).</p>
<p class="tip">Un document très long ne peut pas zoomer tout à fait autant : toutes ses pages, les unes sous les autres,
doivent rester dans la plus grande taille qu'une fenêtre puisse dessiner.</p>
<h3 id="navigate-4">Miniatures des pages</h3>
<p class="shortcut">F4</p>
<p class="where">Affichage &gt; Miniatures des pages ; onglet Affichage &gt; Panneaux ; la barre des panneaux</p>
<p>Affiche ou masque le panneau Pages, une petite image de chaque page. Cliquez sur l'une d'elles pour aller à cette page
(Retour permet de revenir). Voir <a href="#pages">Pages</a> pour déplacer, ajouter et supprimer des pages
à cet endroit.</p>
<h3 id="navigate-5">Liens dans le PDF</h3>

<p>Pointez sur un lien pour voir où il mène. Avec l'outil <b>Main</b>, cliquez dessus (le pointeur devient
une main). Avec tout autre outil, dans tous les modes de souris, faites <b>Ctrl+clic</b> dessus (maintenir Ctrl au-dessus d'un lien
affiche une main et sa destination).</p>
<ul><li>Un lien vers une page du document y mène.</li><li>Une adresse web ou e-mail demande d'abord confirmation,
puis s'ouvre dans votre navigateur ou votre programme de messagerie (cochez <b>Ne plus demander</b> pour ne plus voir la question
par la suite).</li><li>Un lien vers un autre PDF l'ouvre dans un nouvel onglet ; un lien vers un emplacement nommé de celui-ci
l'ouvre à cet emplacement.</li><li>Un lien vers un autre type de fichier demande confirmation avant de l'ouvrir. Seuls les
documents, images, médias et dessins courants sont ouverts : les liens qui lanceraient un programme, un script
ou un fichier contenant des macros sont refusés.</li><li>Un lien vers un fichier situé sur un autre ordinateur (un partage réseau) demande d'abord confirmation ; sous Windows, l'ouvrir envoie votre identification Windows à cet ordinateur.</li></ul>
<p>Les liens écrits par AutoCAD et d'autres programmes de CAO lors du traçage d'un jeu de feuilles fonctionnent ainsi,
y compris les liens vers des fichiers dont le nom contient des espaces.</p>
<p><b>Lorsque le fichier lié ne se trouve pas là où l'indique le lien</b> (un index créé sur l'ordinateur d'une autre
personne pointe vers son propre dossier utilisateur, C:\\Users\\<i>son nom</i>\\..., ou les dossiers
ont été déplacés ou synchronisés ailleurs), KanzonasPDF le cherche à partir du dossier du document
que vous lisez : le nom de fichier du lien dans ce dossier, ou ses derniers dossiers et son nom de fichier
(Drawings\\14854940.pdf) dans ce dossier ou quelques dossiers au-dessus. S'il trouve le fichier, il l'ouvre
et la barre d'état indique quel fichier il a ouvert ; sinon, le message indique où pointe le lien
et, sous Windows, s'il s'agit du dossier utilisateur d'une autre personne.</p>
<p class="tip">Pourquoi Ctrl : un simple clic sélectionne, dessine sur ou modifie ce sur quoi se trouve le lien : travailler
sur du texte, des images ou des annotations liés n'ouvre donc jamais le lien par accident.</p>
<h3 id="navigate-6">Faire de n'importe quoi un lien</h3>
<p class="where">Clic droit sur la sélection &gt; Ajouter un lien...</p>
<ol><li>Sélectionnez ce qui doit être cliquable : des <b>mots</b> avec l'outil Sélection, des <b>annotations</b>
(tampons, zones de texte, formes, images, signatures), ou les <b>images, formes et
texte</b> propres à la page avec Modifier les objets.</li><li>Cliquez dessus avec le bouton droit et choisissez <b>Ajouter un lien...</b>.</li><li>Tapez une
adresse web ou e-mail (www.example.com suffit ; https:// est ajouté), ou choisissez une page de ce
document.</li><li>Choisissez son <b>Aspect</b>.</li></ol>
<p>Seuls les mots sélectionnés deviennent cliquables ; une sélection sur plusieurs lignes crée un seul lien. Les
aspects :</p>
<ul><li><b>Soulignement</b> : une fine ligne bleue dessinée dans la page (par défaut pour les mots).</li>
<li><b>Cadre autour</b>.</li><li><b>Rien</b> (par défaut pour les images, les formes et les annotations ;
le pointeur trouve quand même le lien).</li></ul>
<p>Les mots, l'image ou l'annotation eux-mêmes ne changent pas.</p>
<h3 id="navigate-7">Les liens restent avec ce sur quoi ils se trouvent</h3>
<p>Déplacez, redimensionnez ou faites pivoter une annotation, une image, une forme ou un paragraphe lié, ou déplacez une ligne liée
avec Modifier le texte, et le lien (et son soulignement) suit ; supprimez-le et son lien disparaît aussi.
Modifier des mots liés avec Modifier le texte conserve leur lien, y compris les liens qu'AutoCAD écrit sur un
jeu de feuilles.</p>
<p>Un lien se souvient de ce sur quoi il a été créé, et seul cet élément l'emporte : un nuage ou un cadre dessiné
autour de mots liés n'emporte pas le lien des mots lorsqu'il est déplacé ou supprimé. Lorsque des liens se chevauchent,
Supprimer le lien et Modifier le lien agissent sur le plus petit sous le pointeur (le lien des mots, pas le
lien d'un nuage qui les entoure).</p>
<h3 id="navigate-8">Nouveau texte de lien</h3>
<p class="where">Onglet Accueil &gt; Insérer &gt; Liens ; Outils &gt; Outils de page &gt; Liens</p>
<ol><li>Choisissez l'outil <b>Liens</b>.</li><li>Cliquez sur une zone vide du papier, ou tracez un cadre dessus.</li><li>Tapez
l'adresse, ou choisissez une page. <b>Écrire ce texte sur la page</b> est coché, et le texte reprend
l'adresse au fur et à mesure que vous la tapez ; tapez plutôt vos propres mots si vous le souhaitez (« Notre site web »).</li></ol>
<p>Le texte est écrit dans la page, en bleu et souligné, à la taille du nouveau texte de Modifier le texte
(ou de façon à remplir le cadre), et le lien le couvre exactement.</p>
<p class="tip">Tracez un cadre sur ce qui se trouve déjà sur la page (un dessin, une numérisation) pour rendre cette zone
cliquable sans rien écrire.</p>
<h3 id="navigate-9">Modifier ou supprimer un lien</h3>
<p class="where">Clic droit sur un lien &gt; Modifier le lien... ou Supprimer le lien ; cliquez dessus avec l'outil
Liens</p>
<p><b>Modifier le lien...</b> change sa destination, son aspect et les mots qu'il a écrits. <b>Supprimer le
lien</b> retire le lien et son soulignement ; les mots ou l'image sur lesquels il se trouvait restent, et les mots
que le lien a écrits lui-même disparaissent avec lui. Cliquer sur un lien avec l'outil Liens l'ouvre également pour
le modifier, avec <b>Supprimer le lien</b>.</p>
<p>L'outil Liens affiche les liens de la page sous forme de cadres bleus en pointillés. Toutes les parties d'un même lien
(plusieurs lignes) changent et disparaissent ensemble. Ctrl+Z annule n'importe laquelle de ces opérations.</p>
<p class="tip">Pour tout un jeu de plans, <b>Pages &gt; Lier les renvois de feuilles...</b> crée les liens
pour vous à partir des numéros de feuille.</p>
<h3 id="navigate-10">Déplacer la vue</h3>
<p class="shortcut">H</p>
<p class="where">Outils &gt; Main ; les barres de défilement</p>
<p>Choisissez l'outil Main et faites glisser la page, ou utilisez les barres de défilement. Avec n'importe quel outil, <b>maintenez Espace et faites glisser</b> ou <b>maintenez la molette enfoncée et faites glisser</b> : le pointeur est une main tant qu'Espace
est maintenu, et relâcher Espace rend l'outil (un espace tapé dans une zone de texte ou un
champ reste un espace). <b>Maj+molette</b> (ou Maj+Gauche et Maj+Droite) fait toujours défiler vers la gauche et la droite, dans tous les modes de souris, y compris là où un cran de molette tournerait sinon la page. KanzonasPDF démarre avec l'outil Main dans
le mode de souris Main.</p>
<p class="tip">Au-dessus d'une liste déroulante ou d'une zone numérique avec des flèches haut et bas, dans une fenêtre, un panneau ou
le ruban, la molette fait défiler ce qui la contient et ne modifie pas sa valeur : cliquez dessus, ou utilisez les touches
fléchées ou ses flèches, pour la modifier.</p>
<h3 id="navigate-11">Mode de souris</h3>
<p class="shortcut">F2</p>
<p class="where">Onglet Accueil &gt; Souris (Sélection, Main et CAO) ; le menu Affichage ; Préférences &gt;
Souris</p>
<p>Trois façons de travailler, chacune avec ses propres options (voir <a href="#preferences">Préférences</a>).
Votre choix est mémorisé.</p>
<ul><li><b>Souris : Standard (flèche, la molette fait défiler)</b> : KanzonasPDF démarre avec l'outil Sélection
(la flèche) et Échap y revient ; la molette fait défiler et Ctrl+molette zoome. Rien ne fait glisser la
page dans ce mode : choisir l'outil Main (H) donne Sélection ; maintenez donc la molette (ou Espace) enfoncée et
faites glisser pour déplacer la page, ou passez au mode de souris Main.</li>
<li><b>Souris : Main (faire glisser la page)</b> : démarre avec l'outil Main, qui sert uniquement à consulter : il fait glisser la
page, suit les liens et remplit les champs de formulaire, et ne sélectionne jamais de texte, d'annotations ni d'objets (choisissez
Sélection, V, pour cela). Le déplacement libre de la page est activé dans ce mode : la Main fait donc glisser la page n'importe où,
même lorsqu'elle tient dans la fenêtre. C'est ainsi que KanzonasPDF démarre la première fois.</li>
<li><b>Souris : CAO (la molette zoome, maintenez la molette pour déplacer la vue)</b> : comme dans AutoCAD, la molette zoome en avant
et en arrière autour du curseur et maintenir la molette enfoncée déplace la feuille : vous pouvez ainsi vous déplacer dans un
dessin quel que soit l'outil actif. Comme dans Bluebeam, maintenez <b>Ctrl</b> et tournez la molette pour faire défiler vers le haut
et vers le bas. Les pages reposent sur un canevas ouvert, le pointeur est une <b>croix</b> (sauf avec la Main),
la sélection fonctionne comme en CAO et l'onglet <b>CAO</b> apparaît, au premier plan, avec Déplacer, Copier, Faire pivoter et
les autres commandes de CAO (voir <a href="#cad">Mode CAO</a>). F2 l'active, puis le désactive pour revenir au
mode précédent.</li></ul>
<h3 id="navigate-12">Déplacement libre de la page (faire glisser la page au-delà de ses bords)</h3>
<p class="where">Menu Affichage ; sous la flèche de l'onglet Affichage &gt; Rendu</p>
<p>Un canevas ouvert autour des pages : l'outil Main (ou la molette maintenue) fait glisser la page n'importe où,
vers le haut, vers le bas et latéralement, même lorsque la page entière tient dans la fenêtre, par exemple après Page
entière.</p>
<p>Le menu l'active ou le désactive pour le mode de souris en cours ; chaque mode mémorise son propre réglage (activé en
mode Main, désactivé en mode Standard, activé en mode CAO).</p>
<h3 id="navigate-13">Faire défiler d'une page par cran de molette</h3>
<p class="where">Menu Affichage ; activé par défaut</p>
<p>Lorsque la page entière tient dans la fenêtre, de haut en bas et d'un côté à l'autre (par exemple après
<b>Page entière</b>), chaque cran de la molette passe à la page suivante ou précédente, centrée,
au lieu de faire défiler un peu. Dès que vous zoomez au point qu'un bord de la page sort de la
fenêtre, la molette fait défiler normalement. Désactivez cette option pour un défilement continu. Chaque mode de souris mémorise
son propre réglage ; en mode CAO, la molette zoome à la place.</p>
<p class="tip">Maintenez <b>Maj</b> pour faire défiler vers la gauche et la droite au lieu de tourner la page.</p>
<h3 id="navigate-14">Rechercher du texte</h3>
<p class="shortcut">Ctrl+F</p>
<p class="where">Édition &gt; Rechercher ; la zone Rechercher à droite des onglets du ruban</p>
<ol><li>Appuyez sur Ctrl+F.</li><li>Tapez ce que vous cherchez.</li><li>Appuyez sur Entrée (ou F3, <b>Suivant</b>) pour le résultat suivant et sur Maj+Entrée (ou Maj+F3, <b>Précédent</b>) pour le précédent, ou utilisez les flèches haut et bas à côté de la zone.</li></ol>
<p>Le compteur à côté de la zone indique sur quel résultat vous êtes et combien il y en a (« 3 sur 120 » ; « Aucun
résultat » lorsqu'il n'y en a pas). Un mot coupé par un trait d'union en fin de ligne compte comme un seul résultat.</p>
<p>La recherche commence à la page où vous êtes et affiche le premier résultat dès qu'elle le trouve. Dans
les longs documents, elle continue de chercher dans le reste en arrière-plan (le compteur indique « 3 sur 120+ » et la
barre d'état indique combien de pages ont été parcourues) pendant que vous continuez à travailler. Modifier le texte ou le
document relance une nouvelle recherche.</p>
<p>Le résultat sur lequel vous êtes est ombré en orange, avec un cadre orange épais qui reste assez grand pour être repéré
même en zoom arrière lorsque le texte est minuscule. En affichage <b>Page entière</b>, chaque résultat amène sa
page entière au premier plan, centrée.</p>
<h3 id="navigate-15">Remplacer le texte...</h3>
<p class="shortcut">Ctrl+H</p>
<p class="where">Édition &gt; Remplacer le texte...</p>
<ol><li>Tapez ce qu'il faut rechercher et ce par quoi le remplacer.</li><li>Cochez <b>Respecter la casse</b> ou <b>Mots entiers
uniquement</b> si nécessaire.</li><li>Choisissez <b>Toutes les pages</b> ou cette page.</li><li>Cliquez sur <b>Tout
remplacer</b>.</li></ol>
<p>Cette commande modifie le texte propre du PDF (pas les commentaires). Chaque ligne modifiée est réécrite comme le fait Modifier
le texte, dans la police de la ligne lorsque celle-ci contient les caractères, chaque mot conservant son propre
style (gras, italique, couleur...). Les pages comportant des marques de caviardage pas encore appliquées sont ignorées
(la commande indique lesquelles). Ctrl+Z annule l'ensemble du remplacement.</p>
<p class="tip">Une ligne est réécrite sur place et n'est pas remise en forme : lorsque le nouveau texte empiète sur un autre
texte ou dépasse le bord de la page, Remplacer le texte indique sur quelles pages. Annulez-le, ou remettez en forme le
paragraphe avec Modifier le texte.</p>
<h3 id="navigate-16">Vue fractionnée</h3>
<p class="shortcut">F10</p>
<p class="where">Affichage &gt; Vue fractionnée ; onglet Affichage &gt; Panneaux</p>
<p>Une seconde vue qui défile indépendamment, sous les documents, ou à côté avec <b>Côte à
côte</b> sur sa barre (mémorisé). Faites glisser la barre qui les sépare pour répartir la place. Elle sert uniquement à
consulter : apportez les modifications dans la vue principale (elles apparaissent dans les deux).</p>
<p>Sa liste affiche <b>Le document au premier plan</b> (il suit les onglets) ou tout autre document ouvert,
pour comparer un plan avec une feuille de détail ou une révision avec une autre. Si ce document est fermé,
elle affiche celui qui est au premier plan.</p>
<p>Cochez <b>Synchroniser</b> pour déplacer et zoomer les deux vues ensemble, comme la fonction Sync de Bluebeam :</p>
<ul><li><b>Par numéro de page</b> garde la même page dans les deux (deux révisions d'un jeu).</li><li><b>Par
les pages affichées</b> garde associées les deux pages affichées au moment où vous l'avez coché, à leurs zooms (un plan
et son détail) ; déplacer l'une des vues déplace l'autre.</li></ul>
<h3 id="navigate-17">Règles</h3>
<p class="shortcut">Ctrl+R</p>
<p class="where">Affichage &gt; Règles ; onglet Affichage &gt; Rendu</p>
<p>Des règles le long du haut et de la gauche du document. Elles mesurent la page sous le pointeur (ou
la page affichée) à partir de son coin supérieur gauche tel qu'il est affiché, en unités papier : la longueur propre de la page
correspond à la bande plus claire, et une ligne indique où se trouve le pointeur.</p>
<p>Cliquez avec le bouton droit sur une règle (ou sur le carré où elles se rejoignent) pour choisir Pouces, Millimètres ou Points ;
la position du pointeur dans la barre du bas utilise les mêmes unités. La première fois, elles sont en pouces si
l'ordinateur mesure en pouces, en millimètres ailleurs. Elles restent affichées pour tous les documents jusqu'à ce que vous
les masquiez.</p>


<h2 id="reading">Lire confortablement</h2>
<p class="intro">Lisez sur tout l'écran, une page ou deux côte à côte, en grand texte brut, ou à
voix haute. Ces fonctions se trouvent dans le menu Affichage et dans l'onglet <b>Lecture</b> du ruban.</p>
<h3 id="reading-0">Plein écran</h3>
<p class="shortcut">F11</p>
<p class="where">Affichage &gt; Plein écran ; onglet Lecture &gt; Écran</p>
<p>Uniquement les pages, sur tout l'écran : les barres d'outils ou le ruban, la barre de menus, les panneaux, les onglets et la barre
d'état sont masqués. Amenez le pointeur tout en haut de l'écran : une fine barre descend,
avec la page précédente et la page suivante, le zoom, les dispositions des pages, le Mode Lecture, Lire cette page et
<b>Quitter le plein écran</b> ; elle disparaît lorsque le pointeur redescend.</p>
<p><b>Échap</b> quitte le plein écran, tout comme un nouvel appui sur F11 ; tout revient comme
avant. Lorsqu'un outil est choisi, le premier Échap le dépose, comme d'habitude, et le suivant quitte le plein écran (dans
le Mode Lecture aussi).</p>
<p class="tip">F11 active le plein écran, comme dans la plupart des programmes ; Ctrl+Maj+L fonctionne aussi. Le mode de souris
CAO est F2.</p>
<h3 id="reading-1">Présentation</h3>
<p class="shortcut">F5</p>
<p class="where">Affichage &gt; Présentation ; onglet Lecture &gt; Écran</p>
<p>Les pages une à une, chacune ajustée à tout l'écran sur fond noir, pour les montrer à un
public.</p>
<ul><li><b>Page suivante</b> : clic, Espace, la flèche Droite ou Bas, Pg suiv, Entrée ou N (ou tournez
la molette).</li><li><b>Page précédente</b> : clic droit, Retour arrière, la flèche Gauche ou Haut, Pg préc
ou P.</li><li><b>Origine</b> et <b>Fin</b> : la première et la dernière page ; tapez un numéro de page et appuyez sur
Entrée pour y aller.</li><li><b>B</b> (ou la touche point) rend l'écran noir et <b>W</b> (ou
la touche virgule) blanc, pour détourner les regards du public de la diapositive ; n'importe quelle touche fait revenir la
page.</li><li><b>L</b> affiche un <b>pointeur laser</b> : un point rouge qui suit la souris.</li>
<li><b>Les liens</b> fonctionnent : cliquez sur un lien pour le suivre (le pointeur devient une main au-dessus d'un lien).
<b>Alt+Gauche</b> revient à la page d'où vous venez et <b>Alt+Droite</b> avance de nouveau. Une adresse
web demande d'abord confirmation, puis s'ouvre dans votre navigateur ; un lien vers un autre fichier termine la présentation et
l'ouvre dans la fenêtre.</li><li><b>Zoom</b> : <b>Ctrl+molette</b> zoome ou dézoome là où se trouve le
pointeur, <b>Ctrl+Plus</b> et <b>Ctrl+Moins</b> au centre de l'écran, et <b>Ctrl+0</b> ajuste de nouveau la
page (tout comme le passage à une autre page). Après un zoom avant, faites glisser pour vous déplacer dans la page ; un clic sans
glisser tourne toujours la page ou suit un lien.</li></ul>
<p>Le pointeur de la souris se masque après deux secondes d'immobilité. <b>Échap</b> termine la
présentation, et la fenêtre affiche la page sur laquelle vous l'avez terminée. Un nouvel appui sur F5 ramène la présentation
au premier plan.</p>
<p>Les annotations s'affichent telles qu'elles sont sur la page (sauf si Afficher les annotations est désactivé). La présentation ne fait
qu'afficher le document : rien de ce qu'on y fait ne modifie le fichier. Une modification faite pendant ce temps dans la fenêtre (avec
la présentation sur un second écran) s'affiche aussitôt, Appliquer les caviardages et Annuler compris.</p>
<h3 id="reading-2">Disposition des pages</h3>
<p class="where">Affichage &gt; Disposition des pages ; onglet Lecture &gt; Disposition des pages</p>
<p>Mémorisée pour chaque document, comme sa page et son zoom.</p>
<ul><li><b>Page unique</b> (Ctrl+5) : une page à la fois. Faites défiler jusqu'à sa fin (molette, Pg suiv ou la flèche
Bas en bas de la page) et la page suivante prend sa place ; en haut, Pg préc ou la flèche
Haut revient à la fin de la page précédente.</li>
<li><b>Continu</b> (Ctrl+6) : les pages les unes sous les autres (comme KanzonasPDF les a toujours
affichées).</li>
<li><b>Deux pages</b> (Ctrl+7) : deux pages côte à côte, une double page à la fois, qui se tournent comme en Page
unique.</li>
<li><b>Deux pages en continu</b> (Ctrl+8) : deux pages côte à côte, les doubles pages les unes sous les autres.</li>
<li><b>Afficher la page de couverture séparément</b> : avec deux pages côte à côte, la première page (la couverture
d'un livre) est seule à droite, de sorte que les pages de gauche et de droite du livre sont alignées : 2 et 3, 4 et 5,
etc. Sans cette option, les pages vont par paires 1 et 2, 3 et 4.</li></ul>
<p>Avec deux pages côte à côte, les flèches Gauche et Droite, Page suivante et Page précédente avancent d'une
double page entière ; Pleine largeur ajuste les deux pages à la largeur de la fenêtre et Page entière toute la double page.</p>
<p>Chaque outil fonctionne dans chaque disposition, et en plein écran aussi (chaque modification est une étape qu'Annuler
défait). Avec deux pages côte à côte, <b>Coller</b> (Ctrl+V) de Modifier les objets place ce qui a été copié sur
la page sous le pointeur, une sélection glissée d'une page sur sa voisine y est
déplacée, et <b>Déplacer</b> et <b>Copier</b> du mode CAO l'amènent sur l'autre page lorsque le second point
y est cliqué.</p>
<h3 id="reading-3">Mode Lecture</h3>
<p class="shortcut">Ctrl+4</p>
<p class="where">Affichage &gt; Mode Lecture ; onglet Lecture &gt; Lecture</p>
<p>Le texte de la page dans un panneau latéral, remis en forme en paragraphes simples, en grands caractères qui s'adaptent
à la largeur du panneau, pour un petit écran ou des yeux fatigués. Les titres sont plus grands, comme sur la
page ; les images sont omises. Les colonnes sont lues dans l'ordre (la colonne de gauche, puis celle de droite), autant
que le texte de la page le permet.</p>
<p>Agrandissez ou réduisez les caractères avec <b>A+</b> et <b>A&minus;</b> ou Ctrl+molette dans le panneau
(mémorisé). Le panneau suit la page sur laquelle vous êtes, et le PDF n'est pas modifié.</p>
<p class="tip">Une page numérisée n'a aucun texte à afficher tant qu'elle n'est pas passée par Reconnaître le texte
(OCR).</p>
<h3 id="reading-4">Lecture à voix haute</h3>
<p class="where">Affichage &gt; Lecture à voix haute ; onglet Lecture &gt; Lecture à voix haute ; Fichier &gt; Préférences &gt;
Lecture</p>
<p>Lit avec les voix de l'ordinateur : les voix de Windows sous Windows, les voix du système sous macOS,
Speech Dispatcher sous Linux.</p>
<ul><li><b>Lire cette page</b> (Ctrl+Maj+V) lit la page sur laquelle vous êtes.</li>
<li><b>Lire à partir du texte sélectionné</b> lit à partir du texte que vous avez sélectionné avec l'outil Sélection (ou à partir
du haut de la page) jusqu'à la fin du document.</li>
<li><b>Lire tout le document</b> (Ctrl+Maj+B) lit de la première page à la dernière.</li>
<li><b>Suspendre ou reprendre la lecture</b> (Ctrl+Maj+C) et <b>Arrêter la lecture</b> (Ctrl+Maj+E).</li></ul>
<p>Le texte est lu phrase par phrase, dans l'ordre que suit un lecteur (les titres, puis les colonnes
l'une après l'autre). La phrase en cours de lecture est ombrée en bleu clair sur la page et le mot
prononcé en bleu plus foncé (avec les voix qui indiquent le mot en cours), et la page défile pour suivre.
Choisissez la voix et la vitesse dans Fichier &gt; Préférences &gt; Lecture.</p>
<p class="tip">Sous Linux, installez Speech Dispatcher (le paquet speech-dispatcher, avec une voix
comme espeak-ng) si la lecture indique qu'aucune synthèse vocale n'est disponible.</p>
<h3 id="reading-5">Défilement automatique</h3>
<p class="shortcut">Ctrl+Maj+A</p>
<p class="where">Affichage &gt; Défilement automatique ; onglet Lecture &gt; Lecture</p>
<p>Le document défile lentement tout seul. Les flèches Haut et Bas le ralentissent ou l'accélèrent
(la vitesse est mémorisée), et Échap ou un nouveau Défilement automatique l'arrête. En Page unique et en Deux pages,
il tourne aussi les pages.</p>


<h2 id="cad">Mode CAO : sélection et onglet CAO</h2>
<p class="intro">En mode CAO, KanzonasPDF sélectionne et modifie comme un logiciel de CAO : cliquer, déplacer, cliquer
au lieu de faire glisser, une ligne de commande où taper, et les commandes Déplacer, Copier, Faire pivoter et les
autres de l'onglet CAO.</p>
<h3 id="cad-mode">Activer le mode CAO</h3>
<p class="shortcut">F2</p>
<p class="where">Affichage &gt; Souris : CAO ; onglet Accueil &gt; Souris ; Préférences &gt; Souris</p>
<p>Le mode CAO démarre avec <b>Modifier les objets</b>, qui sélectionne tout à la fois : les propres
lignes, textes et images du dessin et les annotations tracées dessus (nuages, lignes, notes...), dans une seule
sélection. Déplacer, Copier, Faire pivoter, Échelle, Miroir, Aligner, Réseau et Supprimer agissent alors sur l'ensemble
à la fois, et un seul Ctrl+Z l'annule. Le texte du dessin est déplacé et copié, mais pas pivoté,
mis à l'échelle ni mis en miroir.</p>
<p><b>Sélection</b> (dans l'onglet CAO, ou V lorsque les lettres ne vont pas dans la ligne de commande) ne sélectionne que
vos annotations, ou les caractères du texte de la page, de la même façon.</p>
<h3 id="cad-clicks">Uniquement des clics, comme dans AutoCAD</h3>
<ol>
<li>Cliquez pour commencer : le premier coin d'un cadre de sélection, une poignée, la sélection, le premier
point d'une forme.</li>
<li>Déplacez la souris sans maintenir de bouton. Ce que vous faites suit le pointeur : vous le voyez
avant qu'il soit créé.</li>
<li>Cliquez de nouveau pour terminer.</li>
</ol>
<p>En mode CAO, vous ne maintenez jamais le bouton de la souris enfoncé : ce que d'autres programmes font en faisant glisser se fait ici par
<b>cliquer, déplacer, cliquer</b>.</p>
<ul>
<li><b>Échap</b> ou un <b>clic droit</b> l'arrête et remet tout comme avant.</li>
<li>Appuyer, faire glisser et relâcher compte comme un clic et un déplacement : rien n'est créé au
relâchement, c'est le clic suivant qui termine.</li>
<li>Chaque cliquer, déplacer, cliquer correspond à un Ctrl+Z.</li>
<li>Maintenir la <b>molette</b> enfoncée et faire glisser déplace toujours la vue, même en cours de route.</li>
</ul>
<p class="tip">Pour faire glisser à la place, désactivez <b>Cliquer, déplacer, cliquer</b> dans Préférences &gt; Souris &gt;
Options de CAO.</p>
<h3 id="cad-0">Clic</h3>
<p>Cliquez sur un élément pour l'ajouter à la sélection ; <b>Maj+clic</b> l'en retire. <b>Échap</b>
efface toute la sélection, y compris juste après une lettre tapée pour la ligne de commande ou un clic qui
a commencé un cadre de sélection.</p>
<ul>
<li>Cliquer sur le papier vide conserve la sélection.</li>
<li>Une annotation se trouve au-dessus du dessin : un clic sur elle prend donc l'annotation. Une annotation verrouillée n'est pas
prise.</li>
<li>La sélection est dessinée en <b>pointillés</b> (tirets bleus sur blanc, pour qu'elle se voie aussi sur une ligne
bleue) avec de petites <b>poignées</b> bleues à ses extrémités et à ses angles, comme dans AutoCAD.</li>
<li>Les <b>touches fléchées</b> décalent toute la sélection, les objets du dessin et les annotations
ensemble.</li>
<li>Faites un clic droit sur une annotation pour obtenir son propre menu, sur les objets du dessin pour obtenir le leur.</li>
<li><b>Double-cliquez</b> sur du texte pour le modifier : le texte propre à la page s'ouvre dans Modifier le texte, le
texte d'une annotation (une zone de texte, une note, le commentaire d'une forme) dans son éditeur.</li>
</ul>
<p><b>Avant de cliquer</b>, le pointeur montre ce qu'un clic prendrait. Au-dessus d'un élément qu'il peut prendre
(une annotation, ou avec Modifier les objets une ligne, un texte ou une image propre au dessin) la croix reçoit un petit
<b>carré de sélection</b> en son centre, comme dans AutoCAD, et cet élément <b>s'estompe</b> (il est dessiné plus clair) tant que
le pointeur est dessus : vous voyez ainsi ce que Déplacer, Copier, Miroir, Échelle et les autres commandes
prendront. Un élément déjà sélectionné ne s'estompe pas (il est dessiné en pointillés), une annotation verrouillée n'a ni l'un ni l'autre,
et ni l'un ni l'autre ne s'affiche pendant qu'une commande demande des points.</p>
<p><b>Sur plusieurs pages :</b> ce qui est sélectionné sur une page reste sélectionné (entouré de pointillés bleus) pendant
que vous ajoutez des éléments à la sélection sur une autre. Supprimer supprime le tout en une seule étape (un seul Annuler rétablit
tout) ; les autres commandes (déplacement, touches fléchées, Copier, Propriétés...) agissent sur la sélection
de la page sur laquelle vous êtes.</p>
<h3 id="cad-3">Cliquer, déplacer, cliquer</h3>
<ol>
<li>Cliquez sur le papier vide.</li>
<li>Déplacez le pointeur : le cadre le suit.</li>
<li>Cliquez de nouveau.</li>
</ol>
<ul>
<li>De gauche à droite, c'est une <b>fenêtre bleue</b> en trait plein : elle prend ce qui se trouve entièrement à l'intérieur.</li>
<li>De droite à gauche, c'est un <b>cadre de capture vert</b> en pointillés : il prend tout ce qu'il touche, y compris une ligne
qui le traverse.</li>
<li>Maintenez Maj au second clic pour retirer des éléments à la place.</li>
<li>Une fenêtre prend une courbe lorsque la courbe telle qu'elle est dessinée se trouve à l'intérieur (ses points de contrôle peuvent
dépasser).</li>
</ul>
<p>Le premier coin est marqué dès que vous cliquez, et la barre d'état demande l'autre coin.
Un clic rapide compte comme un clic même si la souris a un peu bougé pendant l'appui, et cliquer de nouveau sur
le premier coin conserve le cadre. Appuyer sur le papier vide, faire glisser et relâcher commence aussi un
cadre : son autre coin est le clic suivant. Échap abandonne un cadre commencé.</p>
<p>Un cadre (ou un lasso) peut aussi commencer et finir dans la <b>zone grise autour de la page</b>, pratique lorsque
la feuille est couverte. Une forme remplie ou une image couvrant toute la feuille (un arrière-plan, une numérisation)
compte ici comme du papier vide : un clic dessus commence un cadre, et seule une fenêtre entourant toute la feuille
la prend (une forme remplie, aussi un clic pile sur son bord).</p>
<p>Pendant que vous tracez un cadre ou un lasso, ce qu'il prendrait <b>s'illumine</b> (en bleu pour une fenêtre, en vert pour
un cadre de capture) : vous voyez ce que vous obtiendrez avant le second clic (ou, avec un lasso, avant de
relâcher) ; une fois pris, c'est dessiné en pointillés avec des poignées. Sur un très grand dessin, l'affichage se complète en quelques
instants pendant que vous bougez.</p>
<p>Avec Sélection, un cadre ou un lasso qui ne prend aucune annotation sélectionne du texte : les caractères situés à l'intérieur d'une
fenêtre, ou ceux que touche un cadre de capture (Ctrl+C les copie).</p>
<h3 id="cad-4">Lasso</h3>
<p class="where">Préférences &gt; Souris &gt; Options de CAO</p>
<p>Le lasso est la seule chose du mode CAO qui maintient le bouton enfoncé : il est donc désactivé tant que vous n'activez pas
<b>Maintenez le bouton enfoncé et faites glisser pour tracer un lasso</b>. Maintenir alors le bouton et faire glisser depuis le papier
vide trace un lasso qui suit le pointeur.</p>
<ul>
<li>Tracé d'abord vers la droite, c'est un lasso fenêtre bleu (ce qui est entièrement à l'intérieur).</li>
<li>Vers la gauche, c'est un lasso de capture vert (ce qu'il touche).</li>
<li>Maj+lasso retire des éléments.</li>
</ul>
<h3 id="cad-7">Déplacement</h3>
<ol>
<li>Cliquez sur la sélection pour la prendre. Au-dessus d'un élément sélectionné, le pointeur est la flèche
à quatre directions.</li>
<li>Déplacez le pointeur : toute la sélection (les annotations et les propres lignes, textes et images de la page
ensemble) le suit, son contour en pointillés, sans maintenir de bouton.</li>
<li>Cliquez à l'emplacement voulu pour la déposer (avec l'accrochage comme pour le dessin ; aussi dans la zone grise à côté de la
page).</li>
</ol>
<p>Ou, au lieu du dernier clic, tapez une distance dans la ligne de commande et appuyez sur Entrée : la sélection se déplace
d'autant vers le pointeur, dans l'unité de mesure de la page (12'-6" fonctionne aussi), comme la saisie directe de distance
d'AutoCAD.</p>
<ul>
<li>C'est une seule étape d'annulation ; Échap ou un clic droit la remet en place.</li>
<li>Un clic n'importe où ailleurs sélectionne, ou commence un cadre, et ne déplace rien.</li>
<li>Double-cliquer sur une annotation sélectionnée modifie toujours son texte.</li>
</ul>
<p>Le bouton <b>Déplacer</b> de l'onglet CAO déplace à partir d'un point de base (voir <a href="#cad-17">Déplacer</a>).</p>
<h3 id="cad-8">Poignées</h3>
<p>Les poignées fonctionnent de la même façon : cliquez sur l'une d'elles pour l'activer, déplacez, cliquez à l'emplacement voulu. La barre d'état
indique ce que fait le clic suivant. Les poignées sont :</p>
<ul>
<li>les poignées carrées qui redimensionnent une annotation, les objets du dessin ou le cadre autour de plusieurs
éléments ;</li>
<li>les deux extrémités d'une ligne, et le losange en son milieu qui la courbe ;</li>
<li>les sommets d'un polygone, d'une polyligne ou d'une mesure ;</li>
<li>la poignée ronde au-dessus d'une forme qui la <b>fait pivoter</b> (l'angle s'affiche pendant le déplacement ; Maj : par pas de
15&deg;).</li>
</ul>
<p><b>Redimensionnement :</b> une annotation sélectionnée seule affiche ses propres poignées (les coins et les côtés d'un rectangle, les
extrémités d'une ligne) ; les propres formes et images du dessin affichent des poignées autour d'elles ; plusieurs éléments (ou
des annotations avec des objets du dessin) affichent un seul cadre avec des poignées autour de l'ensemble. Cliquez sur une
poignée et elle est <b>active</b> : elle suit le pointeur ; cliquez de nouveau à l'emplacement voulu. Toute la modification
correspond à un Ctrl+Z. Le texte propre au dessin ne peut qu'être déplacé.</p>
<p>Préférences &gt; Souris active ou désactive chacun de ces éléments (voir
<a href="#preferences">Préférences</a>).</p>
<p class="tip">Un coin conserve les proportions. Maintenez Maj pendant que vous le déplacez et au second
clic pour redimensionner librement (Maj au premier clic retire un élément de la sélection).</p>
<h3 id="cad-commands">Utiliser les commandes CAO</h3>
<p class="where">Onglet CAO &gt; Modifier ; menu CAO ; la ligne de commande</p>
<ol>
<li>Sélectionnez ce qu'il faut modifier.</li>
<li>Lancez la commande.</li>
<li>Répondez à ses invites dans la ligne de commande : cliquez sur des points de la page, tapez une valeur et appuyez sur
Entrée, ou cliquez sur un bouton à cet endroit.</li>
</ol>
<p>Comme dans AutoCAD, vous pouvez aussi lancer d'abord la commande : sans sélection, elle vous demande de
<b>sélectionner des objets</b> (clics, cadres, lassos comme ci-dessus), et <b>Entrée</b> (ou un clic droit) continue
avec ce que vous avez sélectionné.</p>
<ul>
<li>Les points cliqués s'accrochent aux extrémités des lignes et aux angles, comme avec les outils de dessin ; maintenez Alt pour ne pas
accrocher.</li>
<li>Maintenez <b>Maj</b> ou <b>Ctrl</b> en cliquant un point pour le garder exactement à l'horizontale ou
à la verticale du point précédent, tel que la page est affichée (comme le mode Ortho d'AutoCAD) : un axe de symétrie
horizontal ou vertical, un déplacement ou une copie dans une seule direction. Un point accroché à un objet garde
l'autre coordonnée de cet objet, pour pouvoir toujours être aligné sur lui.</li>
<li>Échap (ou Annuler) arrête une commande ; le clic droit équivaut à Entrée.</li>
<li>Chaque modification correspond à un Ctrl+Z.</li>
</ul>
<h3 id="cad-tab">L'onglet CAO</h3>
<p class="where">Affiché uniquement en mode CAO, avec le menu CAO</p>
<p>Pour que le mode CAO n'ait besoin d'aucun autre onglet au quotidien, l'onglet CAO contient aussi les outils les plus utilisés à côté
de ses commandes (ils restent aussi sur leurs propres onglets). Les outils semblables partagent un bouton, comme sur
le ruban d'AutoCAD : cliquez sur le bouton pour l'outil qu'il affiche, ou sur la flèche à côté pour en choisir un autre ;
le bouton affiche ensuite le dernier utilisé (ou l'outil actif).</p>
<ul>
<li><b>Sélection</b> : Sélection et Modifier les objets.</li>
<li><b>Modifier</b> : Déplacer, Copier, Faire pivoter, Échelle, Miroir, Supprimer, Réseau et Ajuster ; Aligner se trouve sous la
flèche à l'extrémité droite du groupe.</li>
<li><b>Annotations</b> : Rectangle (flèche : Nuage, Polygone, Masque), Cercle (flèche : Arc), Ligne (flèche :
Polyligne, Courbe, Stylo), Flèche, Zone de texte (flèche : Bulle d'appel), Tampon (flèche : Image, Légende). En mode
CAO, leurs raccourcis à une lettre s'écrivent dans la ligne de commande.</li>
<li><b>Mesure</b> : Longueur (flèche : Cote, Polylongueur, Surface, Angle, Rayon, Périmètre,
Découpe, Trouver similaires, Volume, Comptage, Espace, Étalonner le mètre ruban), et en dessous Accrocher aux
objets, Accrocher à la grille et Accrocher à la page sous forme d'icônes (comme dans la barre d'état d'AutoCAD ; survolez-en une pour
voir son nom).</li>
<li><b>Édition</b> : Effacer le contenu ; Mettre au premier plan (flèche : Avancer, Reculer, Mettre en
arrière-plan) ; Aligner à gauche (flèche : les autres alignements, Répartir horizontalement et Répartir
verticalement) ; Modifier le texte, qui modifie les mots déjà présents sur la page, et un clic sur un emplacement
vide saisit du nouveau texte dans la page.</li>
</ul>
<p class="tip">Préférences &gt; Souris &gt; Options de CAO &gt; <b>Afficher l'onglet CAO (Déplacer, Copier,
Faire pivoter...)</b> masque ou affiche l'onglet.</p>
<h3 id="cad-line">La ligne de commande</h3>
<p class="where">Le long du bas de la fenêtre, en mode CAO</p>
<ol>
<li>Commencez à taper au-dessus du dessin ; inutile de cliquer d'abord dans la ligne.</li>
<li>Appuyez sur <b>Entrée</b>. Espace tape une espace, comme dans « page entière ».</li>
</ol>
<p>Elle fonctionne comme celle d'AutoCAD. Tapez le nom court AutoCAD d'une commande CAO, ou le début de son nom
(MOV, COP, ROT, TRI...) :</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tapez</th><th>Commande</th></tr>
<tr><td>M</td><td>Déplacer</td></tr>
<tr><td>CO ou CP</td><td>Copier</td></tr>
<tr><td>RO</td><td>Faire pivoter</td></tr>
<tr><td>SC</td><td>Échelle</td></tr>
<tr><td>MI</td><td>Miroir</td></tr>
<tr><td>E, ERASE ou DEL</td><td>Supprimer</td></tr>
<tr><td>AL</td><td>Aligner</td></tr>
<tr><td>AR</td><td>Réseau</td></tr>
<tr><td>TR</td><td>Ajuster</td></tr>
</table>
<p><b>Toute autre commande</b> par son nom, tel que la palette de commandes (Ctrl+Maj+P) le trouve : « rect »,
« nuage », « page entière », « enregistrer sous »...</p>
<ul>
<li>Dès la deuxième lettre, une liste s'affiche au-dessus de la ligne avec les commandes dont le nom, ou un mot de
celui-ci, commence par ce que vous avez tapé (« piv » donne Faire pivoter, Faire pivoter la page vers la gauche et Faire pivoter la page vers la droite), avec
les noms courts des commandes CAO, ainsi que le menu et le raccourci de chaque commande. Elle se raccourcit à chaque
lettre tapée.</li>
<li>Les commandes CAO viennent en premier ; puis les commandes dont le nom commence par ce que vous avez tapé, avant
celles où c'est un mot suivant qui correspond, les plus récemment exécutées en premier. Les commandes inutilisables pour l'instant
ne sont pas listées.</li>
<li>Choisissez-en une avec la souris, ou avec Haut et Bas puis Entrée.</li>
<li>Entrée sur une ligne vide répète la dernière commande.</li>
</ul>
<p><b>Seule une correspondance sûre s'exécute</b> : le nom entier de la commande, ou au moins trois lettres qui commencent
le nom (ou l'un de ses mots) de cette seule commande et d'aucune autre. Les accents et les majuscules ne comptent
pas. Tout le reste n'exécute rien : la barre d'état indique <b>Commande inconnue</b> (ou que plusieurs
commandes correspondent) et la ligne garde ce que vous avez tapé, pour le corriger ou pour choisir une commande dans la liste
avec Haut et Bas puis Entrée. Un paramètre basculé en tapant son nom indique s'il est maintenant activé ou
désactivé.</p>
<p class="tip">Les commandes qui ferment la fenêtre ou retirent des éléments du document (Quitter, Fermer
l'onglet, Supprimer des pages, Supprimer les filigranes...) ne s'exécutent que si elles sont tapées en entier : un EX tapé par erreur ne
quitte donc jamais.</p>
<h3 id="cad-values">Saisir des valeurs et des réponses</h3>
<p>Pendant l'exécution d'une commande, la ligne indique quoi faire ensuite et prend ce que vous tapez :</p>
<ul>
<li>un angle ou un facteur d'échelle, puis Entrée ;</li>
<li>un choix : les premières lettres du nom d'un bouton suffisent (C pour Conserver, S pour
Supprimer) ;</li>
<li>la réponse à une question (« supprimer les originaux ? » de Miroir, « mettre à l'échelle ? » d'Aligner) : <b>Oui</b>
ou <b>Non</b>, ou simplement O ou N, comme dans AutoCAD ; Entrée seul vaut Non.</li>
</ul>
<p>Échap efface ce que vous avez tapé ; si rien n'est tapé, il annule la commande. Sans commande
en cours, Échap abandonne aussi une poignée ou une forme commencée, ou sinon un cadre commencé et la
sélection.</p>
<p>La ligne prend aussi une valeur sans commande en cours :</p>
<ul>
<li>pendant le tracé d'un cercle (son centre cliqué), tapez son rayon et appuyez sur Entrée ;</li>
<li>pendant que la sélection suit le pointeur (prise par un clic), tapez la distance de déplacement.</li>
</ul>
<h3 id="cad-letters">Raccourcis à une lettre en mode CAO</h3>
<p class="where">Préférences &gt; Souris &gt; Options de CAO</p>
<p>En mode CAO, les raccourcis d'outils à une lettre (V pour Sélection, H pour Main...) s'écrivent à la place dans la ligne
de commande, et les outils sont à portée d'un nom (« main », « sélection »).</p>
<ul>
<li>Les raccourcis Maj+lettre (Maj+M Longueur, Maj+A Surface...) fonctionnent toujours tant que rien n'est
tapé.</li>
<li>Les raccourcis Ctrl et Alt (Ctrl+S, Ctrl+Z...) fonctionnent comme toujours.</li>
<li>Entrée termine toujours un polygone ou une surface en cours de tracé, et Espace et Entrée remplissent toujours le champ
de formulaire atteint avec Tab.</li>
</ul>
<p>Pour les garder comme raccourcis d'outils, désactivez <b>Les lettres tapées sur le dessin vont dans la ligne de
commande</b> ; cliquez alors dans la ligne de commande pour taper une commande.</p>
<h3 id="cad-17">Déplacer</h3>
<p class="where">CAO &gt; Déplacer ; onglet CAO &gt; Modifier ; ligne de commande : M</p>
<ol>
<li>Cliquez sur le point de base.</li>
<li>Cliquez sur la destination, sur cette page ou sur une autre.</li>
</ol>
<p>Sur une autre page, la sélection (les lignes, images et textes du dessin, et les annotations qui les accompagnent)
y est placée, à la même distance du point cliqué sur cette page qu'elle l'était du point de base, tel que les pages
sont affichées (y compris sur une page orientée autrement). Les contours suivent le pointeur sur l'autre
page, et les clics y sont accrochés aux lignes de cette page. Un seul Ctrl+Z la remet sur sa page.</p>
<h3 id="cad-18">Copier</h3>
<p class="where">CAO &gt; Copier ; onglet CAO &gt; Modifier ; ligne de commande : CO ou CP</p>
<ol>
<li>Cliquez sur le point de base.</li>
<li>Cliquez sur la destination de chaque copie, autant que vous le souhaitez, sur cette page ou d'autres (comme Déplacer).</li>
<li>Appuyez sur Entrée ou Échap, ou cliquez sur <b>Terminé</b>, pour finir.</li>
</ol>
<h3 id="cad-19">Faire pivoter</h3>
<p class="where">CAO &gt; Faire pivoter ; onglet CAO &gt; Modifier ; ligne de commande : RO</p>
<ol>
<li>Cliquez sur le point de base.</li>
<li>Tapez l'angle en degrés et appuyez sur Entrée, ou cliquez sur un point : la sélection pivote de sorte que
« l'est » pointe vers lui.</li>
</ol>
<p>Les angles vont dans le sens inverse des aiguilles d'une montre ; -90 fait pivoter dans le sens des aiguilles d'une montre.</p>
<h3 id="cad-20">Échelle</h3>
<p class="where">CAO &gt; Échelle ; onglet CAO &gt; Modifier ; ligne de commande : SC</p>
<ol>
<li>Cliquez sur le point de base.</li>
<li>Tapez le facteur et appuyez sur Entrée, ou cliquez sur un point à une longueur connue, puis sur le point à la
longueur qu'elle doit avoir.</li>
</ol>
<p>2 double la taille, 0.5 la divise par deux ; le facteur va de 0.001 à 1000.</p>
<h3 id="cad-21">Miroir</h3>
<p class="where">CAO &gt; Miroir ; onglet CAO &gt; Modifier ; ligne de commande : MI</p>
<ol>
<li>Cliquez sur deux points de l'axe de symétrie.</li>
<li>Choisissez <b>Conserver</b> (une copie en miroir ; tapez N ou Non, ou appuyez sur Entrée) ou <b>Supprimer</b> (les originaux sont remplacés ; tapez O ou Oui).</li>
</ol>
<h3 id="cad-22">Supprimer</h3>
<p class="where">CAO &gt; Supprimer ; onglet CAO &gt; Modifier ; ligne de commande : E, ERASE ou DEL</p>
<p>Supprime la sélection.</p>
<h3 id="cad-23">Aligner</h3>
<p class="where">CAO &gt; Aligner ; onglet CAO &gt; Modifier, sous la flèche ; ligne de commande : AL</p>
<ol>
<li>Cliquez sur un point de la sélection, puis sur sa destination.</li>
<li>Cliquez sur un second point, puis sur sa destination.</li>
<li>Choisissez <b>Échelle</b> (pour que les seconds points coïncident aussi ; O ou Oui) ou <b>Ne pas mettre à l'échelle</b> (N, Non ou
Entrée).</li>
</ol>
<h3 id="cad-24">Réseau</h3>
<p class="where">CAO &gt; Réseau ; onglet CAO &gt; Modifier ; ligne de commande : AR</p>
<ol>
<li>Choisissez les lignes et les colonnes (jusqu'à 50 de chaque).</li>
<li>Cliquez sur le point de base.</li>
<li>Cliquez sur la destination de la copie de la colonne suivante (avec plus d'une colonne) et sur celle de la copie de la ligne
suivante (avec plus d'une ligne). La direction compte aussi.</li>
</ol>
<p>Un réseau qui créerait plus de 20 000 objets demande d'abord confirmation (un groupe compte chaque objet qu'il
dessine), tout comme un réseau qui créerait plus de 1 000 annotations.</p>
<p>Un grand réseau (plus de 20 copies d'une grande sélection) est créé comme les logiciels de CAO créent des blocs : la
sélection est placée une seule fois dans le fichier, sous forme de groupe de dessin, et chaque copie place ce groupe : c'est donc
rapide et le fichier reste petit. Dans Modifier les objets, chacune de ces copies est un groupe ; Dissocier en
défait un. Cela ne se fait que pour de simples lignes, formes et images qui sont toutes sous le même
détourage et dans le même calque, où le résultat est exactement le même qu'en copiant chaque objet ; tout le reste
(groupes, objets dans des calques différents) est copié objet par objet, ce qui prend plus de temps.</p>
<p>Les copies d'une telle sélection (Copier, la copie de Miroir et les réseaux de toute taille) sont dessinées ensemble
au-dessus des originaux, comme les logiciels de CAO dessinent les nouveaux objets ; une sélection répartie sur plusieurs calques
ou détourages garde chaque copie juste au-dessus de son propre original.</p>
<h3 id="cad-25">Ajuster</h3>
<p class="where">CAO &gt; Ajuster ; onglet CAO &gt; Modifier ; ligne de commande : TR</p>
<ol>
<li>Choisissez les <b>arêtes de coupe</b>, comme dans AutoCAD : les lignes sélectionnées avant TR, ou celles que vous
sélectionnez lorsqu'il le demande, puis Entrée (Entrée sans sélection : toutes les lignes coupent).</li>
<li>Cliquez sur la partie d'une ligne à supprimer : elle disparaît jusqu'aux arêtes de coupe les plus proches qui la croisent de
part et d'autre (ou jusqu'à son extrémité, lorsqu'aucune ne la croise de ce côté).</li>
<li>Cliquez encore et encore ; Entrée, Échap ou <b>Terminé</b> termine.</li>
</ol>
<ul>
<li>Sans arêtes de coupe choisies, une ligne qu'aucune ne croise disparaît entièrement ; avec des arêtes de coupe
choisies, une ligne qui n'en croise aucune est conservée (un message l'indique).</li>
<li>Le clic prend la ligne la plus proche et n'est pas accroché ; un clic pile à un croisement de lignes
l'indique à la place (cliquez un peu à côté).</li>
<li>Chaque ajustement correspond à un Ctrl+Z.</li>
</ul>
<p><b>Ce qu'il ajuste :</b></p>
<ul>
<li>Les propres lignes et courbes du dessin : une courbe ajustée reste une courbe, coupée exactement là où les
lignes la croisent.</li>
<li>Les lignes qu'un dessin peint comme de fines barres remplies (comme certains logiciels de CAO écrivent toutes les lignes) : les parties
restantes sont des barres aussi épaisses qu'avant.</li>
<li>Les annotations Ligne, Flèche, Polyligne, Stylo, Arc et Courbe : ce qui reste d'un arc est un arc du
même cercle, d'une courbe (une ligne courbée) la même courbe, et une flèche garde sa pointe sur la partie située à
son extrémité (les autres parties deviennent de simples lignes).</li>
<li>Les cercles et les ellipses, là où des lignes les croisent : ce qui reste d'un cercle est un arc, d'une
ellipse une polyligne qui la suit. Si moins de deux lignes les croisent, ils disparaissent entièrement, comme dans
AutoCAD.</li>
</ul>
<p><b>Les rectangles, polygones et nuages</b> sont aussi ajustés, et leurs propres angles coupent tout comme
les lignes qui les croisent. Cliquer sur un côté d'un rectangle ou d'un nuage isolé supprime ce côté d'un
angle à l'autre, et cliquer de nouveau en supprime un autre. Ce qui reste est une seule annotation ouverte qui commence
et finit à l'ouverture : un rectangle ou un polygone devient une polyligne (même couleur, même épaisseur et même opacité ;
ses angles continuent de couper), et un nuage reste un nuage, ses côtés restants ayant exactement le même aspect
qu'avant (il se déplace, pivote, se met en miroir, change de style et s'ajuste comme toute annotation ; les autres lecteurs PDF l'affichent tel qu'il est
dessiné). Une ellipse en nuage n'est coupée que là où des lignes la croisent. Un clic pile sur un angle l'indique
à la place (cliquez sur le côté, un peu à l'écart de l'angle).</p>
<p class="tip">Les formes remplies (un Masque aussi, mais pas les fines barres ci-dessus) et les images ne sont pas
ajustées.</p>
<h3 id="cad-big">Grands dessins</h3>
<p>Sur un grand dessin, le mode CAO lit les lignes de la page en arrière-plan quand vous ne faites
rien, un peu à la fois pour que la fenêtre ne cesse jamais de répondre : le premier cadre, le premier lasso
ou la première commande démarre donc immédiatement. Le pointeur affiche un curseur d'attente pendant qu'une commande travaille.</p>
<h3 id="cad-limits">Ce que les commandes ne font pas</h3>
<ul>
<li>Le texte propre au dessin se déplace (Déplacer) et se copie (Copier, Réseau : comme texte de page, chaque mot dans
son propre style, comme le copie Modifier les objets), mais une rotation, une mise à l'échelle ou un miroir le laisse là où il
est, avec un message (Modifier le texte le modifie).</li>
<li>Le texte propre à la page ne peut pas dépasser le bord de la page, ni ses images et formes en sortir
entièrement (les annotations le peuvent).</li>
<li>Les surlignages et autres annotations de texte restent sur leurs mots : ils ne peuvent donc qu'être déplacés et copiés.</li>
<li>Une image ou un tampon mis en miroir reste lisible dans le bon sens.</li>
<li>Les zones de texte pivotent par quarts de tour.</li>
</ul>


<h2 id="select">Sélectionner et modifier des annotations</h2>
<p class="intro">Choisissez des annotations pour les déplacer, les redimensionner, changer leur style ou les supprimer, et sélectionnez du texte pour le copier.
L'outil Main sert uniquement à afficher.</p>
<h3 id="select-0">Outil Sélection (V)</h3>
<p class="shortcut">V</p>
<p class="where">Outils &gt; Sélection ; onglet CAO &gt; Sélection</p>
<ol>
<li>Choisissez <b>Sélection</b>.</li>
<li>Cliquez sur une annotation pour la sélectionner.</li>
<li>Faites-la glisser pour la déplacer, faites glisser une poignée carrée pour la redimensionner, ou modifiez son aspect dans le panneau
Propriétés.</li>
</ol>
<p>Faites glisser sur du texte pour le sélectionner, y compris par-dessus l'espace entre les pages : il reste surligné (voir
<a href="#clipboard">Copier, couper et coller</a>).</p>
<p>Son pointeur est la flèche, et le curseur de texte au-dessus d'un texte qu'un glissement sélectionne. Dans le mode de souris
CAO, le pointeur reste la croix ou la flèche : le curseur de texte ne s'y affiche qu'avec les outils qui
agissent sur du texte (Modifier le texte, Surligner et les autres annotations de texte, Caviarder) et dans la zone où vous
tapez.</p>
<p>Dans le mode de souris <b>CAO</b>, Sélection fonctionne à la place comme dans AutoCAD : fenêtres bleues et cadres de
capture verts, un lasso, des clics qui ajoutent à la sélection, Maj pour retirer, Échap pour effacer,
et faire glisser ne déplace rien (voir <a href="#cad">Mode CAO</a>).</p>
<h3 id="select-tools">Sélectionner avec un outil de dessin</h3>
<p>Avec un outil de dessin actif (rectangle, ligne, bulle d'appel...), cliquer sur une annotation existante la sélectionne
aussi : inutile de revenir à la flèche. Deux exceptions :</p>
<ul>
<li>en mode CAO, où un outil de dessin dessine toujours ;</li>
<li>avec le Stylo, qui dessine toujours : l'écriture manuscrite croise ses propres traits. Prenez un trait avec
Sélection.</li>
</ul>
<h3 id="select-hand">L'outil Main</h3>
<p class="shortcut">H</p>
<p class="where">Outils &gt; Main ; l'outil propre au mode de souris Main</p>
<p>L'<b>outil Main</b> ne sélectionne pas : il sert uniquement à afficher, comme un lecteur.</p>
<ul>
<li>Son pointeur est toujours une main : la main fermée pendant qu'elle déplace la page, une main qui pointe sur un
lien.</li>
<li>Un glissement n'importe où déplace la page. Il ne sélectionne jamais de texte, d'annotations ni d'objets.</li>
<li>Un double-clic ne modifie rien (un fichier joint à la page s'ouvre).</li>
<li>Son menu contextuel contient Retour, Avancer, Copier (ce qui est déjà sélectionné) et Sélection.</li>
<li>Un clic sur un lien le suit, y compris sur une annotation posée sur un lien propre au PDF (un surlignage sur une
entrée de table des matières). Un clic sur un champ de formulaire permet de le remplir.</li>
</ul>
<p>Dans le mode de souris Standard, il n'y a pas de Main : la choisir donne Sélection.</p>
<p class="tip">Une annotation transformée en lien ouvre son lien lorsqu'on fait Ctrl+clic dessus avec n'importe quel autre outil (un simple
clic avec Sélection la sélectionne). Une annotation posée sur un lien présent d'origine dans le PDF est sélectionnée par Sélection : cliquez sur
le lien à côté de l'annotation pour l'ouvrir.</p>
<h3 id="select-2">Contours et remplissages</h3>
<p>Un rectangle, une ellipse, un nuage, un polygone ou une mesure de surface sans remplissage se prend par son
contour (à quelques pixels près, quel que soit le zoom, ou par l'étiquette d'une surface), comme dans Bluebeam. Une forme remplie
se prend n'importe où à l'intérieur.</p>
<p class="tip">Ainsi, avec un outil de dessin ou de mesure, appuyer à l'intérieur d'une pièce délimitée par une Surface
ou un nuage dessine à cet endroit (une Longueur à travers la pièce, un Comptage, un autre nuage) au lieu de déplacer le
contour.</p>
<h3 id="select-3">Plusieurs annotations</h3>
<ol>
<li>Faites Ctrl+clic sur chacune, ou tracez un cadre depuis un espace vide avec l'outil Sélection (Ctrl+glisser trace toujours
un cadre de sélection).</li>
<li>Faites glisser n'importe quelle annotation sélectionnée pour les déplacer toutes. Supprimer les supprime toutes, et les modifications
de Propriétés s'appliquent à toutes.</li>
</ol>
<p>Ctrl+clic sur une annotation transformée en lien ouvre le lien : tracez plutôt un cadre autour de celle-ci.</p>
<p><b>Sur plusieurs pages :</b> ce qui est sélectionné sur une page reste sélectionné (entouré de pointillés bleus)
pendant que vous ajoutez des éléments à la sélection sur une autre.</p>
<ul>
<li>Supprimer supprime le tout en une seule étape (un seul Annuler rétablit tout).</li>
<li>Les autres commandes (déplacement, touches fléchées, Copier, Propriétés...) agissent sur la sélection de
la page sur laquelle vous êtes.</li>
<li>Un simple clic recommence la sélection.</li>
</ul>
<h3 id="select-4">Supprimer</h3>
<p class="shortcut">Suppr, Retour arrière</p>
<p>Appuyez sur Suppr ou Retour arrière, choisissez <b>Édition &gt; Supprimer l'annotation sélectionnée</b>, ou faites un clic droit sur
l'annotation &gt; <b>Supprimer</b>.</p>
<ul>
<li>Supprimer une annotation qui a des réponses demande d'abord confirmation, et emporte ses réponses et ses statuts
(un seul Ctrl+Z les rétablit tous).</li>
<li>Si vous faites un clic droit sur un texte surligné sélectionné, le menu propose <b>Supprimer le
surlignage</b>.</li>
<li>Dans la liste des annotations (F7), faites un clic droit sur une ligne pour <b>Supprimer</b>, ou appuyez sur Suppr.</li>
</ul>
<h3 id="select-text">Modifier le texte d'un commentaire</h3>
<p>Double-cliquez sur l'annotation, ou faites un clic droit dessus &gt; <b>Modifier le texte...</b>. Dans la liste des annotations
(F7), double-cliquez sur une ligne pour modifier son texte, ou faites un clic droit sur la ligne &gt; <b>Modifier le texte...</b> (lorsque
son texte peut être modifié).</p>
<p>Les mesures, tampons, légendes et emplacements de signature affichent un texte tiré de ce qu'ils sont :
ils ne proposent donc pas Modifier le texte. Ajoutez une note ou une zone de texte pour les commenter.</p>
<p class="tip">Double-cliquez sur un tampon à remplir pour modifier ses valeurs.</p>
<h3 id="select-5">Déplacer avec les touches fléchées</h3>
<p>Avec des annotations sélectionnées (ou des images et des formes sélectionnées avec Modifier les objets), chaque appui sur une
touche fléchée les déplace :</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Touches</th><th>Déplace la sélection de</th></tr>
<tr><td>Touche fléchée</td><td>1 pt</td></tr>
<tr><td>Maj+flèche</td><td>10 pt</td></tr>
<tr><td>Ctrl+flèche</td><td>0.1 pt, pour les réglages fins</td></tr>
</table>
<ul>
<li>Une série d'appuis correspond à un seul Ctrl+Z.</li>
<li>Les annotations liées au texte (surlignages, soulignements, barrés) restent avec leur texte.</li>
<li>Sans sélection, Gauche et Droite tournent la page comme d'habitude.</li>
</ul>
<h3 id="select-6">Échap</h3>
<p class="shortcut">Échap</p>
<p>Échap efface la sélection. Sans sélection, il dépose l'outil choisi, quel qu'il soit (un
tampon, une forme, une mesure, Rogner...) et revient à votre outil par défaut :</p>
<ul>
<li>la Main dans le mode de souris Main ;</li>
<li>Sélection dans le mode Standard ;</li>
<li>Modifier les objets dans le mode CAO.</li>
</ul>
<p>Cela fonctionne même juste après qu'une boîte de dialogue ou un clic dans une barre d'outils a pris le focus du clavier.</p>


<h2 id="clipboard">Copier, couper et coller</h2>
<p class="intro">Copiez, coupez et collez du texte, des annotations, le texte propre à la page, ses images et ses formes, et
des pages entières, dans le même document ou dans un autre document ouvert.</p>
<h3 id="clipboard-keys">Les touches</h3>
<p class="where">Menu Édition ; le menu contextuel</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Touches</th><th>Commande</th></tr>
<tr><td>Ctrl+C</td><td><b>Édition &gt; Copier</b></td></tr>
<tr><td>Ctrl+X</td><td><b>Édition &gt; Couper</b></td></tr>
<tr><td>Ctrl+V</td><td><b>Édition &gt; Coller</b>, à l'emplacement de la souris</td></tr>
<tr><td>Ctrl+D</td><td><b>Édition &gt; Dupliquer</b></td></tr>
<tr><td>Ctrl+A</td><td><b>Édition &gt; Sélectionner tout le texte</b></td></tr>
</table>
<p>Elles agissent sur ce qui est sélectionné : du texte, des annotations, le texte et le dessin propres à la page, ou des pages lorsque
vous avez cliqué dans la liste des pages.</p>
<h3 id="clipboard-0">Texte</h3>
<ol>
<li>Avec l'outil Sélection, faites glisser le pointeur sur le texte. La sélection reste en surbrillance. Le glissement peut franchir
l'espace entre les pages, et les pages intermédiaires sont incluses.</li>
<li>Choisissez <b>Copier</b> (Ctrl+C) ou <b>Couper</b> (Ctrl+X).</li>
</ol>
<ul>
<li><b>Double-cliquez</b> sur un mot pour le sélectionner, et cliquez une <b>troisième fois</b> pour sélectionner toute sa
ligne.</li>
<li><b>Sélectionner tout le texte</b> (Ctrl+A) sélectionne tout le texte de la page.</li>
<li>Échap ou un clic ailleurs efface la sélection.</li>
</ul>
<p>Copier place le texte dans le Presse-papiers, avec une ligne vide entre les pages. Couper retire aussi ces
lettres de la page (Annuler les rétablit) ; les lignes au-dessus et en dessous gardent les leurs, même dans un
texte très serré.</p>
<p class="tip">Sur une page portant des marques de caviardage pas encore appliquées, Couper laisse le texte en
place (couper appliquerait les marques) : appliquez-les ou supprimez-les d'abord.</p>
<h3 id="clipboard-1">Menu contextuel</h3>
<p>Cliquez avec le bouton droit sur la page pour <b>Couper</b>, <b>Copier</b>, <b>Coller</b>, <b>Supprimer</b> (pour les
annotations sélectionnées) et <b>Sélectionner tout le texte</b>. Un clic droit sur une annotation la sélectionne d'abord.</p>
<p>Lorsque du texte est sélectionné, il propose aussi <b>Surligner</b>, <b>Souligner</b>, <b>Barrer</b>,
<b>Commenter le texte...</b> et <b>Marquer pour caviardage</b> pour ce texte.</p>
<h3 id="clipboard-2">Annotations</h3>
<ol>
<li>Sélectionnez une ou plusieurs annotations.</li>
<li>Choisissez <b>Copier</b> ou <b>Couper</b>.</li>
<li>Pointez l'endroit où elles doivent aller, sur n'importe quelle page ou dans un autre document ouvert, et choisissez <b>Coller</b>
(Ctrl+V).</li>
</ol>
<ul>
<li>Collées sur une page orientée autrement (une page pivotée), elles sont tournées pour apparaître comme
à l'endroit où vous les avez copiées ; une zone de texte reste lisible à l'endroit.</li>
<li>Une annotation coupée puis collée garde ses réponses et ses statuts de révision (avec leurs auteurs
et leurs dates) ; une copie est collée sans eux.</li>
</ul>
<h3 id="clipboard-3">Dupliquer</h3>
<p class="shortcut">Ctrl+D</p>
<p class="where">Édition &gt; Dupliquer</p>
<p>Des copies des annotations sélectionnées apparaissent légèrement décalées, sélectionnées pour que vous puissiez les faire glisser à leur
place.</p>
<ul>
<li>Dans la liste des pages, Ctrl+D duplique les pages sélectionnées.</li>
<li>Avec l'outil Modifier les objets, il duplique le texte, les images et les formes sélectionnés de la
page.</li>
</ul>
<h3 id="clipboard-4">Le texte propre à la page</h3>
<p class="where">Outil Modifier les objets ou Modifier le texte</p>
<ol>
<li>Sélectionnez du texte (un clic).</li>
<li>Choisissez <b>Copier</b> (Ctrl+C), <b>Couper</b> (Ctrl+X) ou <b>Dupliquer</b> (Ctrl+D), avec les touches,
le menu Édition ou le menu contextuel.</li>
<li>Pointez l'endroit où il doit aller, sur n'importe quelle page ou dans un autre document ouvert, et choisissez <b>Coller</b>
(Ctrl+V).</li>
</ol>
<p>Coller l'écrit dans la page comme un nouveau texte tapé avec Modifier le texte : avec sa police (incorporée
avec lui, pour qu'il s'affiche de la même façon là où l'autre document ne l'a pas), sa taille, sa couleur, le gras,
l'italique, le soulignement et le barré, la largeur à laquelle il revient à la ligne et ses sauts de ligne. Chaque morceau
collé forme ensuite un seul bloc pour Modifier le texte (voir
<a href="#edittext-2">Modifier le texte que vous avez ajouté</a>).</p>
<ul>
<li>Les autres programmes reçoivent les mots en texte brut.</li>
<li>Le texte du PDF qui n'a pas été ajouté ici est copié aussi : le texte courant continue de revenir à la ligne selon sa
largeur, les autres lignes gardent leurs sauts de ligne, alignées à gauche.</li>
<li>Ctrl+Z annule un collage, une coupe ou une duplication en une seule étape.</li>
</ul>
<h3 id="clipboard-5">Les images et formes propres à la page</h3>
<p class="where">Outil Modifier les objets, ou la sélection du mode souris CAO</p>
<ol>
<li>Sélectionnez-les, avec du texte aussi si vous le souhaitez.</li>
<li>Choisissez <b>Copier</b> (Ctrl+C) ou <b>Couper</b> (Ctrl+X).</li>
<li>Pointez l'endroit où elles doivent aller et choisissez <b>Coller</b> (Ctrl+V) : leur coin supérieur gauche s'y place, sur n'importe quelle
page, une page orientée autrement ou dans un autre document ouvert.</li>
</ol>
<p>Elles apparaissent exactement comme avant : couleurs, épaisseurs et tirets des lignes, transparence, images avec
leurs masques de transparence, motifs, et un contour de détourage qui leur appartient (une bande d'image
dans sa propre fenêtre, telle que « Print to PDF » les écrit) ou sous lequel elles étaient dessinées.</p>
<p>Elles redeviennent du contenu propre à la page : Modifier les objets les sélectionne, les déplace, les copie et les supprime
comme avant (un groupe reste un groupe).</p>
<ul>
<li>Dans le même document, une image n'est enregistrée qu'une fois, quel que soit le nombre de collages, et le contenu
collé reste sur son calque.</li>
<li>Dans un autre document, chaque image y est copiée une seule fois (un nouveau collage la réutilise), et le
contenu n'y est sur aucun calque (l'autre document n'a pas ce calque : placez-le sur un calque avec le
panneau Calques si nécessaire).</li>
<li>En mode CAO, les annotations sélectionnées avec elles sont aussi emportées.</li>
<li>Les autres programmes reçoivent une image de ce qui a été copié (pas pour un grand dessin, ce qui prendrait trop
de temps).</li>
<li>Ctrl+Z annule un collage ou une coupe en une seule étape.</li>
</ul>
<h3 id="clipboard-6">Images et texte provenant d'autres programmes</h3>
<p><b>Coller</b> (Ctrl+V) place une image copiée (une capture d'écran, par exemple) sous forme d'annotation image, ou un texte
copié sous forme de zone de texte, à l'emplacement de la souris.</p>
<p>Avec l'outil Modifier les objets, le texte copié va plutôt dans la page elle-même, avec la police,
la taille et la couleur de Modifier le texte pour un nouveau texte.</p>
<h3 id="clipboard-7">Couleurs du dessin et du texte propres à la page</h3>
<p class="where">Outil Modifier les objets, ou la sélection du mode souris CAO ; clic droit</p>
<ol>
<li>Sélectionnez des formes ou du texte.</li>
<li>Cliquez avec le bouton droit et choisissez <b>Couleur de ligne...</b> (le contour des formes sélectionnées), <b>Couleur de
remplissage...</b> (l'intérieur des formes remplies) ou <b>Couleur du texte...</b> (le texte sélectionné, chaque mot
gardant sa police, sa taille, le gras et l'italique).</li>
</ol>
<ul>
<li>Chacune est une seule étape pour tout ce qui est sélectionné (Ctrl+Z l'annule), et la sélection reste.</li>
<li>Une commande est grisée quand rien de ce qui est sélectionné ne s'y prête (Couleur de remplissage pour des lignes sans remplissage, Couleur
du texte sans texte).</li>
<li>La dernière couleur choisie pour chacune est proposée en premier.</li>
<li>Les images et les groupes gardent leurs couleurs (Dissocier d'abord pour colorer les formes d'un groupe).</li>
</ul>
<p class="tip">Pour colorer seulement quelques mots d'une ligne, utilisez Modifier le texte et Couleur du texte dans Propriétés.</p>
<h3 id="clipboard-8">Pages</h3>
<p class="where">Menu Pages ; clic droit sur une page sélectionnée dans la liste des pages</p>
<ol>
<li>Déverrouillez la liste des pages (bouton de verrou au-dessus des miniatures).</li>
<li>Sélectionnez des miniatures : Ctrl+clic ajoute ou retire une page, Maj+clic sélectionne une suite de
pages.</li>
<li>Cliquez avec le bouton droit sur l'une des pages sélectionnées (toute la sélection reste sélectionnée) ou utilisez le menu
Pages : <b>Copier les pages</b>, <b>Couper les pages</b>, <b>Coller les pages après la sélection</b>, <b>Dupliquer
les pages</b> et <b>Supprimer des pages</b>.</li>
</ol>
<p>Après un clic dans la liste des pages, Ctrl+C, Ctrl+X, Ctrl+V et Ctrl+A agissent sur les pages, et Suppr (ou
Retour arrière) supprime les pages sélectionnées, après confirmation. Les pages peuvent aussi être collées dans un autre document
ouvert.</p>
<p>Les liens des pages copiées sont conservés : un lien vers une autre page copiée mène à sa copie, et un lien
vers une page non copiée fonctionne toujours sur une duplication ou un collage dans le même document (dans un autre
document, il est omis).</p>


<h2 id="markup">Annotations de texte et commentaires</h2>
<p class="intro">Marquez le texte d'une page et laissez des commentaires. Ce sont des annotations : tout le monde peut les voir,
les déplacer ou y répondre dans n'importe quel lecteur PDF, jusqu'à ce qu'elles soient aplaties dans la page.</p>
<p align="center"><img src="kz:page/markup"><br><span class="cap">Surlignage, soulignement, texte barré,
une note et une bulle d'appel</span></p>
<h3 id="markup-highlight">Surligner, Souligner et Barrer</h3>
<p class="shortcut">Ctrl+Maj+H, Ctrl+Maj+U, Ctrl+Maj+X</p>
<p class="where">Onglet Accueil, groupe Annoter le texte ; onglet Annoter ; Outils &gt; Annotations</p>
<ol>
<li>Choisissez <b>Surligner</b>, <b>Souligner</b> ou <b>Barrer</b>.</li>
<li>Faites glisser le pointeur sur le texte. La sélection se fait lettre par lettre.</li>
</ol>
<p align="center"><img src="kz:ribbon/Home/Mark up text"></p>
<p class="tip">Dans l'onglet Accueil, Surligner, Surlignage de zone, Souligner et Barrer partagent un seul bouton :
celui que vous avez utilisé en dernier s'y affiche, les autres sont sous sa flèche.</p>
<h3 id="markup-area">Surlignage de zone</h3>
<p class="where">Sous la flèche de Surligner dans les onglets Accueil et Annoter ; Outils &gt; Annotations</p>
<ol>
<li>Choisissez <b>Surlignage de zone</b>.</li>
<li>Tracez un cadre sur ce qu'il faut surligner : une page numérisée, un dessin, un tableau, une image.</li>
</ol>
<p>Sa couleur se mélange à ce qui se trouve dessous comme l'encre d'un surligneur, si bien que le texte noir qu'il contient reste
noir. C'est un rectangle sans bordure : déplacez-le ou redimensionnez-le, et modifiez sa couleur ou son opacité dans
Propriétés.</p>
<h3 id="markup-comment">Commentaire</h3>
<p class="shortcut">C</p>
<ol>
<li>Choisissez <b>Commentaire</b>.</li>
<li>Sélectionnez le texte.</li>
<li>Tapez votre commentaire.</li>
</ol>
<p>Le texte est marqué (surlignage, soulignement, barré ou soulignement ondulé : à choisir dans Propriétés) et le
commentaire s'affiche dans une zone à côté.</p>
<p class="tip">Masquez les zones avec Affichage &gt; Afficher les zones de commentaire.</p>
<h3 id="markup-note">Note</h3>
<p class="shortcut">N</p>
<ol>
<li>Choisissez <b>Note</b>.</li>
<li>Cliquez à l'endroit voulu et tapez.</li>
</ol>
<p class="tip">Commentaire et Note partagent un seul bouton dans les onglets Accueil et Annoter : celui que vous avez utilisé
en dernier s'y affiche, l'autre est sous sa flèche.</p>
<h3 id="markup-textbox">Zone de texte</h3>
<p class="shortcut">T</p>
<ol>
<li>Choisissez <b>Zone de texte</b>.</li>
<li>Tracez un cadre, ou cliquez.</li>
<li>Tapez. Ctrl+Entrée termine la saisie.</li>
</ol>
<p>Une zone de texte est un commentaire (une annotation) : on peut la déplacer, la modifier ou la supprimer dans n'importe quel lecteur PDF jusqu'à
ce qu'elle soit aplatie. Sa police peut être Helvetica, Times ou Courier (Propriétés &gt; Police) : ce sont les
polices dont dispose tout lecteur PDF, si bien que le commentaire a le même aspect partout. Les lettres que ces polices n'ont pas
(chinois, japonais, coréen, arabe, grec, russe...) proviennent de polices intégrées à l'application,
avec tous leurs caractères.</p>
<p>Chaque paragraphe prend son sens d'écriture de son propre texte : un paragraphe en arabe, en persan ou en hébreu se lit
de droite à gauche et s'aligne à droite, y compris dans la fenêtre où vous le tapez.</p>
<p><b>Interligne</b> dans Propriétés définit l'espace d'une ligne à la suivante pour une zone de texte ou
une bulle d'appel : 1 pour simple (par défaut), 1.5 pour un interligne et demi, 2 pour double. Une zone qui suit son texte
s'agrandit ou se réduit avec lui.</p>
<p class="tip">Pour écrire du texte qui fait partie de la page, cliquez sur un emplacement vide avec <b>Modifier le texte</b>
(voir <a href="#edittext">Modifier le texte propre au PDF</a>).</p>
<h3 id="markup-callout">Bulle d'appel</h3>
<p class="shortcut">K</p>
<ol>
<li>Choisissez <b>Bulle d'appel</b>.</li>
<li>Appuyez sur le point que vous désignez.</li>
<li>Faites glisser jusqu'à l'endroit où va le texte.</li>
</ol>
<p class="tip">Zone de texte et Bulle d'appel partagent un seul bouton dans les onglets Accueil et Annoter : celui que vous avez
utilisé en dernier s'y affiche, l'autre est sous sa flèche.</p>
<h3 id="markup-leaders">Plusieurs lignes de repère sur une bulle d'appel</h3>
<p class="where">Comme Add Leader de Bluebeam</p>
<ol>
<li>Sélectionnez la bulle d'appel.</li>
<li>Cliquez avec le bouton droit là où une autre ligne de repère doit pointer et choisissez <b>Ajouter une ligne de repère</b>.</li>
</ol>
<p>Avec un clic droit sur sa zone, la nouvelle ligne de repère part de la zone dans la direction opposée, en face de la première.
Chaque ligne de repère aboutit au milieu du côté le plus proche de la zone et reprend la pointe de flèche et la
Taille de la pointe de flèche de la première ; faites glisser la poignée de son extrémité pour la diriger ailleurs. <b>Supprimer la ligne de repère</b> retire la
ligne de repère ajoutée la plus proche de l'endroit du clic droit (la première reste).</p>
<p>Elles sont dessinées dans la bulle d'appel elle-même, si bien que les autres lecteurs PDF les affichent ; un lecteur qui redessine la
bulle d'appel à partir de ses paramètres n'affiche que la première ligne de repère.</p>
<h3 id="markup-fit">Les zones de texte et bulles d'appel s'ajustent à leur texte</h3>
<p>La zone garde sa largeur et prend la hauteur de son texte, qui y revient à la ligne, lorsqu'elle est créée, lorsque son
texte ou sa taille de police change et lorsque vous faites glisser son côté pour l'élargir ou la rétrécir. Faites glisser son bord supérieur
ou inférieur (ou un coin) pour lui donner une hauteur choisie : elle garde alors ce cadre.</p>
<ul>
<li><b>Ajuster la zone au texte</b> (clic droit) réduit ou agrandit la zone autour de son texte : aussi haute que son
texte et aussi étroite que sa ligne la plus longue (les lignes se coupent là où elles se coupaient), et fait suivre son texte, désormais,
à une zone créée avant cette version ou par un autre programme.</li>
<li><b>Ajuster le texte à la zone</b> (clic droit) fait l'inverse : la zone reste telle quelle et le texte
devient aussi grand que la zone le permet (sa taille de police, au dixième de point près).</li>
</ul>
<p>C'est la case <b>Ajuster la zone à son texte</b> dans Propriétés, qui fait partie du style de l'outil (Définir par
défaut la conserve), activée au départ.</p>
<h3 id="markup-edit">Modifier le texte d'une zone de texte ou d'une bulle d'appel</h3>
<p>Double-cliquez dessus avec Sélection, ou cliquez dessus avec l'outil Zone de texte ou Bulle d'appel (toujours choisi après
en avoir tracé une ; un glissement la déplace) : son texte s'ouvre pour être modifié, et une zone qui s'ajuste à son texte le
suit.</p>
<h3 id="markup-dot">Point numéroté</h3>
<p class="shortcut">B</p>
<ol>
<li>Choisissez <b>Point numéroté</b>.</li>
<li>Cliquez sur chaque point dans l'ordre : chaque clic place un point portant le numéro suivant (1, 2, 3...).</li>
</ol>
<p>Utilisez-le pour repérer des points dans l'ordre, comme des points de cote sur un plan d'étage. Pendant que vous les placez,
Propriétés affiche les paramètres de l'outil : une modification à cet endroit s'applique aux points suivants ; pour modifier un
point, sélectionnez-le.</p>
<ul>
<li>Dans Propriétés, choisissez <b>Plein</b> ou <b>Contour seul</b>, sa couleur, sa taille et l'épaisseur de sa bordure,
et ce qu'il <b>Affiche</b> : rien, son numéro, un texte, ou le numéro et un texte.</li>
<li><b>Position</b> les place à droite, en dessous, à gauche ou au-dessus du point ; avec les deux, le texte s'y place
et le numéro de l'autre côté. Ou cochez <b>Numéro dans le point</b> (le point grandit pour
le contenir ; sur un point plein, la couleur du texte devient blanche si elle était noire, et toute couleur de texte peut être
choisie).</li>
<li>Chaque nouveau point prend le numéro qui suit le plus élevé du document, de même que les copies
(Dupliquer, copier et coller) et les points des pages copiées avec Dupliquer les pages, ou Copier les pages et
Coller les pages après la sélection (les pages coupées avec Couper les pages puis recollées gardent leurs numéros) ; pour
modifier le numéro d'un point, sélectionnez-le et définissez <b>Numéro</b>.</li>
<li>Lorsque le point affiche un texte, vous le tapez après le clic (Annuler ne place rien) ; double-cliquez
sur un point pour le modifier. Un point déjà placé que vous faites passer à l'affichage d'un texte dans Propriétés demande son texte s'il
n'en a pas.</li>
<li>Sur les pages pivotées, le numéro et le texte restent à l'endroit.</li>
</ul>
<p class="tip">Pour compter des éléments par groupe, avec des totaux, utilisez Comptage (voir
<a href="#measure">Mesure</a>).</p>
<h3 id="markup-author">Nom d'auteur</h3>
<p class="where">Édition &gt; Nom d'auteur des annotations</p>
<p>Il est enregistré dans vos annotations et imprimé sur les tampons.</p>
<h3 id="markup-spelling">Vérifier l'orthographe</h3>
<p class="where">Menu Édition, activé au départ</p>
<p>Pendant que vous tapez un commentaire, une zone de texte, un champ de formulaire de plusieurs lignes, ou avec Modifier le texte,
les mots mal orthographiés sont soulignés d'une ligne ondulée rouge (anglais américain). Cliquez sur l'un d'eux avec le bouton droit pour obtenir des corrections, ou sur
<b>Ajouter au dictionnaire</b> pour qu'il ne soit plus signalé (vos mots sont mémorisés). Si le clic tombe juste
à côté du mot, c'est le mot où se trouve le curseur de texte qui reçoit les corrections.</p>
<p>Les abréviations en capitales (HVAC) et les noms contenant des capitales (KanzonasPDF) ne sont pas signalés.
Cliquez à nouveau sur Vérifier l'orthographe pour la désactiver.</p>



<h2 id="review">Révision des commentaires (menu Révision)</h2>
<p class="intro">Parcourez les commentaires et annotations d'un document, répondez-y, attribuez-leur un statut,
et envoyez-les, résumez-les, supprimez-les ou aplatissez-les. Le menu Révision contient toutes les commandes ; l'onglet Révision
contient les plus utilisées.</p>
<h3 id="review-0">Ajouter</h3>
<p class="shortcut">C, N</p>
<p class="where">Révision &gt; Commentaire ; Révision &gt; Note ; onglet Révision &gt; Ajouter</p>
<p>L'outil <b>Commentaire</b> (C) marque du texte et ajoute un commentaire à côté ; l'outil <b>Note</b> (N)
ajoute une note n'importe où. Voir <a href="#markup-comment">Commentaire</a> et
<a href="#markup-note">Note</a>.</p>
<h3 id="review-1">Commentaire suivant</h3>
<p class="shortcut">Alt+Bas / Alt+Haut</p>
<p class="where">Menu Révision ; onglet Révision &gt; Navigation</p>
<p><b>Révision &gt; Commentaire suivant</b> (Alt+Bas) et <b>Commentaire précédent</b> (Alt+Haut) parcourent
tous les commentaires et annotations dans l'ordre de lecture, page par page, en sélectionnant chacun d'eux. Arrivé à la fin,
le parcours reprend au début.</p>
<p>La barre d'état indique où vous en êtes : « Annotation 3 sur 12 (page 2) ».</p>
<h3 id="review-2">Liste des annotations</h3>
<p class="shortcut">F7</p>
<p class="where">Affichage &gt; Liste des annotations ou Révision &gt; Liste des annotations ; onglet Révision &gt; Navigation ;
onglet Affichage &gt; Panneaux</p>
<p>Toutes les annotations dans un tableau, en commençant par la page 1.</p>
<ul>
<li>Cliquez sur un en-tête de colonne pour trier selon celle-ci.</li>
<li>Filtrez-la, et cliquez sur une ligne pour atteindre son annotation.</li>
<li>Exportez-la au format CSV, dans l'ordre affiché. Si le fichier ne peut pas être écrit (s'il est ouvert dans Excel, par exemple), un
message vous en informe.</li>
</ul>
<p class="tip">Un clic sur une annotation verrouillée y mène sans la sélectionner, et la commande Supprimer de la liste
la laisse en place : déverrouillez-la d'abord.</p>
<h3 id="review-3">Afficher les annotations</h3>
<p class="where">Révision &gt; Afficher les annotations ; onglet Révision &gt; Afficher ; onglet Affichage &gt; Rendu</p>
<p>Décochez <b>Afficher les annotations</b> pour masquer tous les commentaires et annotations et voir la page comme si elle n'était pas annotée.
Rien n'est supprimé ; cochez de nouveau la commande pour les faire réapparaître.</p>
<ul>
<li><b>Afficher les zones de commentaire</b> (menu Affichage ou Révision) masque seulement les zones jaunes à côté du texte
commenté.</li>
<li><b>Afficher les annotations sur la page</b> et <b>Afficher les annotations hors des pages</b> masquent l'un ou
l'autre type (voir <a href="#start-12">Annotations hors de la page</a>).</li>
</ul>
<h3 id="review-4">Répondre...</h3>
<p class="where">Menu Révision, menu contextuel d'une annotation ou ligne de la Liste des annotations</p>
<p>Répond à l'annotation sélectionnée, ou à une réponse, avec votre nom (<b>Édition &gt; Nom d'auteur des
annotations...</b>) et la date.</p>
<ul>
<li>Les réponses sont conservées selon la norme PDF (une note « en réponse à » l'annotation) : Acrobat,
PDF-XChange et Bluebeam les affichent comme une même conversation, et leurs réponses s'affichent ici.</li>
<li>Une réponse n'est jamais une icône sur la page : elle s'affiche dans la Liste des annotations, en retrait sous son
annotation, et au-dessus du texte lorsque vous ouvrez l'annotation (double-cliquez dessus, ou Modifier le texte...).</li>
<li>Déplacer l'annotation déplace ses réponses.</li>
</ul>
<p>Pour modifier ou supprimer une réponse, cliquez dessus avec le bouton droit dans la Liste des annotations &gt; <b>Modifier la réponse...</b> ou
<b>Supprimer la réponse</b> (les réponses à celle-ci sont supprimées aussi).</p>
<h3 id="review-5">Définir l'état</h3>
<p class="where">Révision &gt; Définir l'état ; les menus contextuels</p>
<p>Attribue un statut aux annotations sélectionnées : <b>Accepté</b>, <b>Refusé</b>, <b>Annulé</b>,
<b>Terminé</b> ou <b>Aucun statut</b>, et une coche <b>Marqué</b> distincte (une coche pour votre propre
suivi).</p>
<ul>
<li>Chaque modification est conservée, avec son auteur et sa date (affichés lorsque vous ouvrez l'annotation), et la
plus récente constitue le statut de l'annotation.</li>
<li>Les statuts sont enregistrés comme Acrobat les enregistre : ils accompagnent donc le fichier.</li>
</ul>
<h3 id="review-6">Liste des annotations</h3>
<p><b>Fils de discussion et statuts</b> dans la Liste des annotations :</p>
<ul>
<li>La colonne Réponses indique le nombre de réponses d'une annotation ; cliquez dessus pour les replier ou les
déplier.</li>
<li>La colonne État affiche son statut (une coche lorsqu'elle est marquée).</li>
<li>Le second filtre n'affiche que les annotations d'un statut donné (ou sans statut, ou marquées, ou
non marquées).</li>
<li>Le filtre de texte trouve aussi une annotation d'après les mots de ses réponses.</li>
<li>Le tri sur n'importe quelle colonne garde chaque fil de discussion sous son annotation.</li>
</ul>
<h3 id="review-7">Exporter les commentaires...</h3>
<p class="where">Révision &gt; Exporter les commentaires... ; le bouton Exporter les commentaires... de la Liste des annotations</p>
<p>Enregistre les commentaires (les annotations avec leurs réponses et leurs statuts) dans un fichier XFDF (le format XML
qu'Acrobat et d'autres programmes lisent ; ou FDF, sa forme PDF), pour les envoyer sans le PDF entier.</p>
<ul>
<li>Le bouton <b>Exporter les commentaires...</b> de la Liste des annotations n'exporte que les annotations qu'elle affiche
(filtrez d'abord).</li>
<li>Les images et les fichiers joints ne sont pas exportés : ils restent dans le PDF.</li>
</ul>
<h3 id="review-import">Importer des commentaires...</h3>
<p class="where">Révision &gt; Importer des commentaires...</p>
<p><b>Importer des commentaires...</b> ajoute les commentaires d'un fichier XFDF ou FDF à une autre copie du document,
sur les mêmes pages, en une seule étape d'annulation.</p>
<ul>
<li>Un commentaire déjà présent dans le document (le même nom) est mis à jour s'il a changé et laissé tel quel
sinon : les commentaires échangés dans un sens puis dans l'autre ne s'accumulent pas.</li>
<li>Les réponses se rattachent aux annotations auxquelles elles répondent.</li>
<li>Les commentaires destinés à des pages que le document n'a pas sont ignorés, et un message indique combien ont été
ajoutés, mis à jour et ignorés, et pourquoi.</li>
<li>Les notes écrites en texte enrichi (comme Acrobat les écrit) gardent leur texte et leur mise en forme dans les deux
sens.</li>
</ul>
<p class="tip">Un fichier de commentaires ne peut rien exécuter : les liens, scripts et autres actions qu'il contient sont
omis, et un fichier qui déclare des entités XML ou dépasse 64 MB n'est pas lu. Un commentaire dont la
position ou la taille n'est pas un nombre utilisable (NaN, infini, ou au-delà de 10 millions de points) est ignoré
et indiqué dans le message ; les autres sont importés. Un tampon image d'un fichier de commentaires n'est dessiné qu'à
partir de votre propre bibliothèque de tampons, d'après son nom, jamais depuis un autre emplacement de votre ordinateur ou du
réseau.</p>
<h3 id="review-8">Résumer les commentaires...</h3>
<p class="where">Révision &gt; Résumer les commentaires...</p>
<p>Crée un nouveau PDF répertoriant tous les commentaires : leur page, leur type, leur auteur, leur date, leur statut et leur texte, avec leurs
réponses en retrait en dessous.</p>
<ul>
<li>Triez-le par page, auteur, date ou type.</li>
<li>Trié par page, la miniature de chaque page figure à côté de ses commentaires, comme dans le résumé d'Acrobat ;
décochez Miniatures des pages pour obtenir une simple liste.</li>
</ul>
<p>Il s'ouvre dans un nouvel onglet : imprimez-le (Ctrl+P) ou enregistrez-le (Ctrl+S).</p>
<h3 id="review-9">Supprimer les commentaires</h3>
<p class="where">Révision &gt; Supprimer des commentaires... ; onglet Révision &gt; Gérer</p>
<p>Supprime les commentaires de tout le monde, seulement les vôtres, ou seulement ceux d'une personne, sur toutes les pages ou sur la
page actuelle. Annuler les rétablit.</p>
<h3 id="review-10">Aplatir les commentaires</h3>
<p class="where">Révision &gt; Aplatir les commentaires... ; onglet Révision &gt; Gérer</p>
<p>Intègre définitivement les commentaires et annotations à la page, tandis que les champs de formulaire restent remplissables.
(<b>Document &gt; Aplatir...</b> aplatit aussi les champs de formulaire, avec les annotations ou sans elles.) Le texte d'une zone de texte ou d'une
bulle d'appel aplatie, dans n'importe quelle langue, se copie et se recherche toujours tel qu'il a été tapé.</p>
<p>Les marques de caviardage pas encore appliquées ne sont jamais aplaties : incrustées, elles ressembleraient à un
caviardage avec le texte toujours en dessous. S'il y en a, une question est posée d'abord :</p>
<ul>
<li><b>Les appliquer d'abord</b> : la commande habituelle Appliquer les caviardages, pour toutes les marques du document ;</li>
<li><b>Les conserver comme marques</b> : elles restent des annotations, le reste est aplati ;</li>
<li>Annuler.</li>
</ul>
<p>Les annotations deviennent réellement du dessin de la page : aucun programme PDF ne les voit plus comme des annotations. Les programmes
qui modifient le contenu des pages (Modifier le PDF d'Acrobat, Edit Content de PDF-XChange, Modifier les
objets de KanzonasPDF) peuvent toujours déplacer ce dessin, comme le reste de la page, et vous aussi (Modifier
les objets sélectionne chaque annotation aplatie comme un groupe ; Modifier le texte change son texte). L'aplatissement n'est pas un
verrou ; il en va de même dans Acrobat et Bluebeam.</p>
<p class="tip">L'aplatissement sert à envoyer un fichier dont tout le monde voit et imprime les annotations exactement comme
vous les avez faites. Pour rendre toute modification ultérieure détectable, signez numériquement le PDF avec le verrou contre les
modifications (certification) : les lecteurs PDF qui vérifient les signatures (Acrobat, PDF-XChange, KanzonasPDF) signalent alors
toute modification ultérieure.</p>


<h2 id="shapes">Formes, lignes et stylo</h2>
<p class="intro">Dessinez des formes, des lignes et des traits à main levée sous forme d'annotations par-dessus la page. Pour dessiner
dans la page elle-même, utilisez l'onglet Dessin (voir <a href="#drawing">Onglet Dessin</a>).</p>
<h3 id="shapes-tools">Les outils</h3>
<p class="where">Onglet Annoter &gt; Formes ; Outils &gt; Formes</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Touches</th><th>Outil</th></tr>
<tr><td>R / E / O</td><td>Rectangle / Ellipse / Cercle</td></tr>
<tr><td>D / Y</td><td>Nuage / Polygone</td></tr>
<tr><td>L / A / Maj+L</td><td>Ligne / Flèche / Polyligne</td></tr>
<tr><td>P</td><td>Stylo</td></tr>
</table>
<p>Masque, Arc et Courbe n'ont pas de touche. Avec les barres d'outils classiques, les formes partagent un seul bouton de
barre d'outils : cliquez sur sa flèche pour en choisir une autre.</p>
<h3 id="shapes-1">Arc</h3>
<p class="where">Onglet Annoter &gt; Formes ; Outils &gt; Formes &gt; Arc ; onglet CAO, sous la flèche de
Cercle</p>
<ol>
<li>Choisissez <b>Arc</b> (comme l'ARC à trois points d'AutoCAD).</li>
<li>Cliquez sur le début, puis sur un point par lequel passe l'arc, puis sur la fin. L'arc suit le
pointeur avant le dernier clic.</li>
</ol>
<p>Faites glisser ses trois points pour modifier sa forme.</p>
<h3 id="shapes-2">Courber une ligne ou une flèche</h3>
<ol>
<li>Sélectionnez la ligne ou la flèche.</li>
<li>Faites glisser le losange en son milieu (en mode CAO : cliquez dessus, déplacez, cliquez).</li>
</ol>
<p>Elle devient une courbe lisse passant par ce point ; les extrémités restent en place et une pointe de flèche
suit la courbe. Ramenez le losange sur la ligne droite pour la redresser.</p>
<p class="tip">L'outil <b>Courbe</b> en trace une directement : cliquez sur le début, sur la fin, puis à l'endroit vers lequel elle
se courbe.</p>
<h3 id="shapes-3">Cercle</h3>
<p class="shortcut">O</p>
<ol>
<li>Choisissez <b>Cercle</b>.</li>
<li>Faites glisser du centre vers un point du cercle.</li>
</ol>
<p>En mode CAO, cliquez sur le centre, puis sur un point du cercle, ou tapez le rayon dans la ligne de commande
et appuyez sur Entrée. Le rayon est exprimé dans l'unité de mesure de la page, telle que <b>Mesure &gt; Définir
l'échelle...</b> l'indique (12'-6" fonctionne aussi, de même qu'une virgule décimale, 2,5) ; en pouces sur le papier lorsque
aucune échelle n'est définie.</p>
<p>Il crée une annotation ellipse : Propriétés, la bordure en nuage, le déplacement et le redimensionnement fonctionnent comme pour une
ellipse.</p>
<h3 id="shapes-4">Masque</h3>
<p class="where">Onglet Annoter &gt; Formes ; Outils &gt; Formes &gt; Masque</p>
<ol>
<li>Choisissez <b>Masque</b>.</li>
<li>Tracez un cadre sur ce qu'il faut cacher.</li>
</ol>
<p>Le contenu est recouvert d'un cadre blanc sans contour (comme Wipeout d'AutoCAD). Propriétés permet de modifier
sa couleur de remplissage ou de lui donner un contour (Sans bordure retire à nouveau le contour).</p>
<p class="tip">Un masque cache ce qui se trouve dessous à l'écran et à l'impression, mais ce contenu reste dans le
fichier : utilisez Caviarder pour le supprimer définitivement.</p>
<h3 id="shapes-5">En mode CAO</h3>
<p>Les outils qui dessinent d'un point à un autre fonctionnent comme dans AutoCAD : cliquez au point de départ, déplacez
(la forme suit le pointeur sans bouton enfoncé), et cliquez au point d'arrivée. Ce sont Ligne,
Flèche, Rectangle, Ellipse, Cercle, Nuage, Masque, Zone de texte, Bulle d'appel, Longueur, Rayon, Étalonner le mètre
ruban, le cadre de la Gomme, Effacer le contenu, Capturer une zone, Rogner les pages, Liens, les espaces réservés pour signature
et les légendes.</p>
<ul>
<li>L'accrochage fonctionne, de même que Maj, comme lors d'un glissement.</li>
<li>Appuyer, faire glisser et relâcher équivaut à un clic suivi d'un déplacement : la forme continue de suivre le
pointeur jusqu'à ce que vous cliquiez au point d'arrivée. Un clic qui tremble un peu reste un clic.</li>
<li>Échap ou un clic droit annule la forme en cours de dessin ; un zoom ou un défilement entre les deux
clics ne déplace pas son premier point.</li>
<li>Un clic sur une annotation avec la Gomme la supprime toujours immédiatement, un clic sur un lien avec l'outil
Liens l'ouvre toujours, et deux clics au même endroit avec Zone de texte en créent une de la taille
par défaut.</li>
<li>Note, Tampon, Comptage, Point numéroté et Image se placent toujours d'un seul clic.</li>
<li>Le <b>Stylo</b> dessine d'un clic au suivant : cliquez pour commencer, déplacez pour dessiner (sans bouton
enfoncé), cliquez pour terminer ; Échap abandonne le trait.</li>
<li><b>Surligner</b> et les autres outils de texte (Souligner, Barrer, Caviarder...) marquent d'un clic
sur la première lettre à un clic sur la dernière.</li>
<li>Les points d'une <b>Cote</b> sont aussi des clics (dans les autres modes, un glissement donne ses deux
premiers).</li>
</ul>
<h3 id="shapes-6">Polygone / polyligne</h3>
<p class="shortcut">Y, Maj+L</p>
<ol>
<li>Choisissez <b>Polygone</b> ou <b>Polyligne</b>.</li>
<li>Cliquez sur chaque point.</li>
<li>Double-cliquez ou appuyez sur Entrée pour terminer.</li>
</ol>
<p>Retour arrière retire le dernier point ; Échap annule.</p>
<h3 id="shapes-select">Un outil de dessin sur une annotation</h3>
<p>Avec un outil de dessin (autre que le Stylo, qui dessine toujours), un clic sur une annotation existante
la sélectionne, et un glissement la déplace, elle ou ses points, sans changer d'outil.</p>
<ul>
<li><b>Maj+clic sur une annotation</b> commence plutôt une nouvelle annotation à cet endroit (pour commencer une ligne à
l'extrémité d'une autre, par exemple) : rien n'est sélectionné ni déplacé, et le point s'accroche à l'extrémité ou au
coin de l'annotation lorsque l'accrochage est activé. Le pointeur affiche la croix de dessin tant que Maj est enfoncée.</li>
<li><b>En mode CAO</b>, un outil de dessin dessine toujours, comme dans AutoCAD, sans Maj : un clic
sur une annotation y commence la nouvelle (accrochée à son extrémité ou à son coin). Sélectionnez les annotations avec Modifier
les objets ou Sélection.</li>
</ul>
<h3 id="shapes-8">Maintenir Maj enfoncée</h3>
<p>Pendant le dessin :</p>
<ul>
<li>les lignes, flèches, mesures et segments de polyligne s'alignent par pas de 45&deg; (horizontal,
vertical ou diagonal) ;</li>
<li>les rectangles, ellipses et nuages deviennent des carrés et des cercles parfaits.</li>
</ul>
<h3 id="shapes-9">Maintenir Maj enfoncée pendant le redimensionnement</h3>
<ul>
<li>Depuis un coin : les carrés et les cercles restent parfaits, les autres annotations gardent leurs proportions.</li>
<li>En faisant glisser l'extrémité d'une ligne : elle reste alignée par pas de 45&deg;.</li>
<li>En faisant glisser un coin d'un polygone, d'une polyligne ou d'une mesure : ses côtés restent droits (0, 45
ou 90&deg;). Près d'un endroit où ses deux côtés sont droits, le coin s'y place (un angle
droit) ; ailleurs, il glisse le long du côté droit le plus proche, qui s'allonge ou se
raccourcit.</li>
</ul>
<h3 id="shapes-10">Gomme</h3>
<p class="shortcut">X</p>
<p class="where">Onglet Annoter &gt; Effacer ; Outils &gt; Annotations &gt; Gomme</p>
<p>Cliquez sur une annotation pour la supprimer, ou tracez un cadre pour supprimer toutes les annotations qu'il contient.</p>
<h3 id="shapes-11">Effacer le contenu</h3>
<p class="shortcut">Maj+E</p>
<p class="where">Onglet Accueil &gt; Outils ; Outils &gt; Outils de page &gt; Effacer le contenu ; onglet CAO &gt;
Édition</p>
<ol>
<li>Choisissez <b>Effacer le contenu</b> (comme dans Bluebeam).</li>
<li>Tracez un cadre : le contenu propre à la page qu'il contient (texte, images et lignes) est supprimé
définitivement.</li>
</ol>
<ul>
<li>Les lignes et courbes qui traversent le bord du cadre y sont coupées : un mur qui traverse le
cadre garde ses parties extérieures.</li>
<li>Une forme remplie qui traverse le bord (une couleur unie, une hachure ou un dégradé) garde sa
partie extérieure et perd ce qui était dans le cadre ; une forme entièrement à l'intérieur est supprimée.</li>
<li>Les annotations ne sont pas touchées (utilisez pour elles la Gomme, qui supprime une annotation entière).</li>
<li>Ctrl+Z l'annule.</li>
</ul>
<p class="tip">Contrairement au caviardage, il ne laisse aucun rectangle noir. Pour les informations confidentielles, utilisez Caviarder,
qui nettoie aussi les copies cachées (Effacer le contenu garde dans le fichier, masqué, le contour d'un remplissage
coupé).</p>
<h3 id="shapes-12">Capturer une zone</h3>
<p class="shortcut">Maj+P</p>
<p class="where">Onglet Accueil &gt; Outils (Capture) ; Outils &gt; Outils de page &gt; Capturer une zone</p>
<ol>
<li>Choisissez <b>Capturer une zone</b> (comme Snapshot de Bluebeam).</li>
<li>Tracez un cadre : cette zone est copiée, annotations comprises.</li>
<li>Appuyez sur Ctrl+V dans KanzonasPDF, sur n'importe quelle page ou dans un autre document : elle est collée à la même
taille, <b>dans la page elle-même</b> (contenu de la page, pas une annotation).</li>
</ol>
<p><b>Modifier les objets</b> (Maj+O) la déplace, la redimensionne ou la supprime, et <b>Effacer le contenu</b> y efface
du contenu, comme dans le reste de la page. Elle est constituée du contenu <b>vectoriel</b> d'origine : les lignes et le texte
restent nets à tout niveau de zoom et à l'impression.</p>
<ul>
<li>Une image qu'elle contient, comme une feuille numérisée, ne garde que ses pixels situés dans le cadre, à sa propre
résolution : une capture d'une numérisation est aussi nette que la numérisation et pas plus grande que la zone.</li>
<li>Seul ce qui est à l'intérieur du cadre est conservé : le texte, les images et les lignes situés à l'extérieur sont retirés de la
copie ; une ligne qui traverse le bord est conservée entière, mais seule sa partie intérieure s'affiche.</li>
<li>Collée en dépassant le bord de la page, dans la zone grise à côté, elle est insérée plutôt sous forme d'annotation image
(la page elle-même n'affiche rien au-delà de son bord) ; déplacez-la comme n'importe quelle annotation.</li>
<li>Une capture ne prend aucun temps : ses images sont réduites à la zone en arrière-plan, ce qui est terminé
avant que vous ne colliez (un collage juste après la capture d'une grande numérisation attend un instant).</li>
<li>Les captures collées auparavant que vous capturez à nouveau restent telles quelles dans la nouvelle (les lignes
restent des lignes). Après de nombreuses captures de captures d'un même endroit, celles qui contiennent le plus sont conservées
chacune sous forme d'une seule image, à leur propre résolution, pour que la page reste rapide à afficher.</li>
</ul>
<p>La capture se colle aussi sous forme d'image dans Word, Excel, les e-mails et d'autres programmes.</p>
<h2 id="snap">Grille et accrochage</h2>
<p class="intro">Une grille par-dessus la page, et l'accrochage, qui fait sauter les points que vous
dessinez ou faites glisser vers la grille, vers des objets ou vers la page.</p>
<h3 id="snap-where">Où se trouvent les commandes</h3>
<p class="where">Menu Affichage ; onglet Affichage &gt; Grille &amp; accrochage ; onglet Mesure &gt; Échelle &amp; accrochage ;
onglet Organiser &gt; Accrochage</p>
<p>Les options d'accrochage se trouvent dans le menu et la barre d'outils Affichage, dans le groupe <b>Grille &amp; accrochage</b> de
l'onglet Affichage du ruban, le groupe <b>Échelle &amp; accrochage</b> de l'onglet Mesure et le groupe <b>Accrochage</b>
de l'onglet Organiser, dans Paramètres de la grille, et dans Préférences &gt; Pages et affichage. Le groupe Mesure de
l'onglet CAO contient aussi les trois commandes d'accrochage, sous forme d'icônes.</p>
<h3 id="snap-0">Afficher la grille</h3>
<p class="where">Affichage &gt; Afficher la grille ; le bouton Grille des groupes d'accrochage du ruban</p>
<p><b>Affichage &gt; Afficher la grille</b> dessine une grille par-dessus la page. Elle n'existe qu'à l'écran : elle n'est ni enregistrée
dans le PDF ni imprimée avec lui.</p>
<h3 id="snap-1">Paramètres de la grille</h3>
<p class="where">Affichage &gt; Paramètres de la grille... ; sur le ruban, sous la flèche à droite des
commandes d'accrochage</p>
<p>Définit l'espacement en pouces, en millimètres ou en points, mesuré sur le papier, et la fréquence
d'une ligne plus foncée (au départ, 0.5 pouce et une ligne sur quatre). Lorsque le zoom est très éloigné, seules les
lignes plus foncées sont affichées.</p>
<h3 id="snap-2">Accrocher à la grille</h3>
<p class="where">Affichage &gt; Accrocher à la grille</p>
<p>Les points que vous dessinez ou faites glisser sautent à l'intersection de grille la plus proche.</p>
<h3 id="snap-3">Accrocher aux objets</h3>
<p class="where">Affichage &gt; Accrocher aux objets</p>
<p>Les points sautent :</p>
<ul>
<li>aux coins, milieux des côtés, centres et extrémités de ligne des annotations proches ;</li>
<li>aux extrémités de ligne, milieux et coins du dessin lui-même (pratique sur les plans de CAO) ;</li>
<li>aux coins, milieux des côtés et centre des images de la page (même pivotées), de sorte que le point
de base d'une commande de CAO peut être le coin d'une image.</li>
</ul>
<h3 id="snap-5">Accrocher à la page</h3>
<p class="where">Affichage &gt; Accrocher à la page</p>
<p>Les points sautent aux coins de la page, aux milieux de ses bords et à son centre, ainsi que sur ses bords,
pour qu'une annotation puisse être alignée exactement sur le bord ou le milieu de la page.</p>
<h3 id="snap-what">Ce qui s'accroche</h3>
<ul>
<li>Un carré rose indique un accrochage à un objet, un cercle vert un accrochage à la page, une croix bleue un accrochage
à la grille.</li>
<li>Lorsque plusieurs sont activés, un objet proche l'emporte, puis la page, puis la grille.</li>
<li>L'accrochage fonctionne pour les formes, les lignes, les mesures, les polygones, les bulles d'appel, les zones de texte, les tampons, les notes
et les comptages, ainsi que pour le déplacement ou le redimensionnement des annotations.</li>
<li>Le stylo et les outils d'annotation du texte ne s'accrochent pas.</li>
</ul>
<h3 id="snap-8">Faire glisser une annotation ou une image</h3>
<p>Lorsque vous faites glisser une annotation ou une image (y compris une image ou un autre élément de la page elle-même, déplacé avec
Modifier les objets), c'est tout son cadre qui s'accroche :</p>
<ul>
<li>Avec <b>Accrocher à la page</b>, son bord gauche, son centre ou son bord droit s'aligne sur le bord gauche, le centre
ou le bord droit de la page, et son haut, son milieu ou son bas sur ceux de la page, chaque sens indépendamment. Un
repère vert en tirets montre ce sur quoi il s'est aligné (déposez une image près du milieu de la feuille et
elle se place exactement au milieu).</li>
<li>Avec <b>Accrocher aux objets</b>, l'un de ses coins, milieux de côté ou son centre se place sur un point d'une
annotation proche ou sur un point du dessin lui-même (extrémités et milieux de ligne, coins ; pour les éléments propres
à la page déplacés avec Modifier les objets, pas leurs propres points à leur ancien emplacement). Avec les deux activés,
le plus proche des deux.</li>
<li>Avec <b>Accrocher à la grille</b>, son coin supérieur gauche se place sur la grille.</li>
</ul>
<h3 id="snap-9">Maintenir Alt</h3>
<p>Maintenez Alt enfoncée pendant que vous dessinez ou faites glisser pour placer un point librement, sans accrochage.</p>


<h2 id="kinds">Annotation ou contenu de la page</h2>
<p class="intro">Ce que vous ajoutez à un PDF est de l'un de deux types, et KanzonasPDF indique lequel à chaque
étape.</p>
<h3 id="kinds-0">Annotations</h3>
<p>Les annotations (surlignages, commentaires, notes, formes et lignes dessinées avec les outils de l'onglet
Annoter, tampons, mesures) se placent <b>par-dessus la page</b>.</p>
<ul>
<li>Elles peuvent être déplacées, masquées, supprimées, placées sur des calques ou aplaties.</li>
<li>La page en dessous reste telle qu'elle était.</li>
<li>Les autres lecteurs PDF les listent comme des commentaires.</li>
</ul>
<h3 id="kinds-1">Contenu de la page</h3>
<p>Le contenu de la page est la page elle-même : son propre texte, ses lignes et ses images. Ces outils le modifient :</p>
<ul>
<li><b>Modifier le texte</b> (y compris le nouveau texte) et <b>Modifier les objets</b> ;</li>
<li>l'outil <b>Image</b> et <b>Effacer le contenu</b> ;</li>
<li>les outils de l'onglet <b>Dessin</b>.</li>
</ul>
<p>Ce qu'ils écrivent fait partie de la page : tous les lecteurs l'affichent et l'impriment, et cela ne peut pas être masqué
ni retiré comme une annotation.</p>
<h3 id="kinds-2">Comment les distinguer</h3>
<p>Le panneau Propriétés affiche une étiquette au-dessus de son titre, pour ce qui est sélectionné et pour l'outil que vous
allez utiliser :</p>
<ul>
<li><b>Annotation : par-dessus la page</b> (violet) ;</li>
<li><b>Contenu de la page : modifie la page elle-même</b> (bleu-vert).</li>
</ul>
<p>L'info-bulle de chaque outil commence aussi par <b>Annotation :</b> ou <b>Contenu de la page :</b>.</p>
<h3 id="kinds-3">Surligner du texte de deux façons</h3>
<ul>
<li>L'outil <b>Surligner</b> (onglet Annoter) ajoute une annotation de surlignage sur les mots : elle peut être
retirée, et un relecteur la voit comme un commentaire.</li>
<li><b>Arrière-plan du texte</b> (Propriétés, ou le bouton <b>ab</b> au-dessus du cadre pendant la modification du texte)
colore l'arrière-plan des mots dans la page elle-même, comme un surligneur sur du papier. Il fait partie du style de chaque
mot : il se déplace et se remet en forme avec ses mots, s'imprime toujours et n'est pas un commentaire.</li>
</ul>
<p>Il en va de même pour <b>Souligner</b> et <b>Barré</b> : ceux de l'onglet Annoter sont des annotations ; ceux
de Propriétés pendant la modification du texte modifient le texte lui-même.</p>
<h3 id="kinds-4">Le texte de la page dans Propriétés</h3>
<p>Sélectionnez du texte avec Modifier les objets (ou en mode CAO) et Propriétés affiche sa <b>Police</b>, sa <b>Taille de
police</b>, <b>Gras</b>, <b>Italique</b>, <b>Souligner</b>, <b>Barré</b>, <b>Couleur du texte</b>
et <b>Arrière-plan du texte</b> (vide, ou « plusieurs », lorsque le texte sélectionné diffère).</p>
<p>Une modification s'applique à tout le texte sélectionné : il est réécrit dans la page à son emplacement, chaque mot
conservant le reste de son style, en une seule étape qu'Annuler défait, et il reste sélectionné.</p>
<ul>
<li>Une nouvelle taille ou police remet en forme un paragraphe de plusieurs lignes sur sa propre largeur, comme le fait
Modifier le texte.</li>
<li>Une ligne seule (une étiquette), le texte vertical et les blocs de texte que vous avez ajoutés sont écrits à leur
emplacement, leurs lignes s'écartant (ou se rapprochant) d'autant que la taille augmente (ou diminue).</li>
<li>Le texte incliné selon un angle autre qu'un quart de tour (un filigrane en diagonale) ne reçoit ni soulignement,
ni barré, ni arrière-plan.</li>
</ul>
<p class="tip">Pour modifier des mots isolés, modifiez le texte (Modifier le texte) et sélectionnez-les dans le cadre.</p>


<h2 id="drawing">Onglet Dessin</h2>
<p class="intro">L'onglet <b>Dessin</b> dessine des lignes et des formes dans la page elle-même, comme son propre
dessin vectoriel, de la même façon que les lignes d'un logiciel de CAO font partie d'une feuille tracée. Les
formes de l'onglet Annoter restent des annotations, par-dessus la page (voir <a href="#kinds">Annotation ou contenu de la page</a>).</p>
<h3 id="drawing-0">Outils</h3>
<p class="where">Onglet Dessin &gt; Dessiner ; Outils &gt; Dessin</p>
<p>Ligne, Flèche, Polyligne, Polygone, Rectangle, Ellipse, Cercle, Arc, Nuage et Stylo. Ils se dessinent
exactement comme les formes du même nom de l'onglet Annoter :</p>
<ul>
<li>par un glissement (en mode CAO, clic, déplacement, clic) ;</li>
<li>Polyligne et Polygone : un clic à chaque point, double-clic ou Entrée pour terminer ;</li>
<li>Arc : le début, un point par lequel il passe, puis la fin.</li>
</ul>
<p>Les aperçus, l'accrochage, Maj (pas de 45&deg;, carrés et cercles) et la ligne de commande de CAO
fonctionnent de la même façon. Un outil Dessin dessine toujours : un clic sur une annotation ne la sélectionne pas.</p>
<p class="tip">Sur la ligne de commande de CAO, « rect » reste le Rectangle de l'onglet Annoter : saisissez « drawing
rect » pour celui-ci.</p>
<h3 id="drawing-1">Style</h3>
<p class="where">Panneau Propriétés ; onglet Dessin &gt; Styles</p>
<p>Lorsqu'un outil Dessin est sélectionné, le panneau Propriétés affiche le style de cet outil pour les prochaines
formes :</p>
<ul>
<li>Couleur de ligne, Remplissage (et Sans bordure, Sans remplissage) ;</li>
<li>Épaisseur de ligne et Style de ligne ;</li>
<li>la Pointe de flèche de début, la Pointe de flèche de fin et la Flèche centrale des lignes (aucune, ouverte ou fermée) ;</li>
<li>Opacité et Opacité du remplissage.</li>
</ul>
<p>Noir, 1 pt, par défaut, comme le sont habituellement les lignes d'un dessin ; enregistré pour la prochaine fois, séparément des
styles des outils d'annotation. Une forme sans couleur de ligne ni remplissage ne dessine rien.</p>
<h3 id="drawing-2">Son propre calque</h3>
<p>Tout ce que dessine l'onglet Dessin va sur un seul calque du PDF, <b>KanzonasPDF drawing</b>,
créé la première fois que vous dessinez.</p>
<ul>
<li>Le panneau Calques le liste : décochez-le pour masquer le dessin, à l'écran et à l'impression, comme le font les autres
logiciels PDF qui affichent les calques.</li>
<li>Dessiner de nouveau dessus alors qu'il est masqué l'affiche.</li>
</ul>
<h3 id="drawing-3">Le distinguer des annotations</h3>
<p>Quatre choses l'indiquent :</p>
<ul>
<li>son propre onglet et son propre calque ;</li>
<li>l'étiquette de Propriétés <b>Contenu de la page : modifie la page elle-même</b>, pour ses outils et pour ce
qu'ils ont dessiné ;</li>
<li>une sélection <b>orange</b> lorsque Modifier les objets ou le mode CAO le sélectionne (les autres lignes
et formes de la page apparaissent en bleu) ;</li>
<li>Propriétés indique aussi qu'il se trouve sur le calque KanzonasPDF drawing.</li>
</ul>
<h3 id="drawing-4">Le modifier ensuite</h3>
<p class="where">Modifier les objets (Maj+O), aussi dans l'onglet Dessin &gt; Édition</p>
<p>C'est le dessin propre de la page : <b>Modifier les objets</b> s'y applique donc comme à n'importe quelle ligne
de la page :</p>
<ul>
<li>le sélectionner, le déplacer, le redimensionner, le faire pivoter, le supprimer et le copier ;</li>
<li>modifier sa Couleur de ligne, sa Couleur de remplissage, son Épaisseur de ligne, son Style de ligne et ses pointes de flèche dans Propriétés ;</li>
<li>le mettre au Premier plan, l'Avancer, le Reculer ou le mettre à l'Arrière-plan ;</li>
<li>le Grouper avec les lignes propres du dessin (chacune conserve son calque dans le groupe) et le
Dissocier.</li>
</ul>
<p>Il ne figure pas dans la liste Annotations et ne peut pas être aplati : il fait déjà partie de la page.</p>
<h3 id="drawing-5">Convertir en dessin</h3>
<p class="where">Onglet Dessin &gt; Convertir ; Outils &gt; Dessin &gt; Convertir en dessin ; le menu contextuel
d'une annotation</p>
<ol>
<li>Sélectionnez des annotations de formes et de lignes (rectangles, ellipses, cercles, nuages, polygones, lignes, flèches,
polylignes, arcs et traits de stylo).</li>
<li>Choisissez <b>Convertir en dessin</b>.</li>
</ol>
<p>Elles deviennent du dessin de la page sur le calque KanzonasPDF drawing, avec exactement le même aspect, et ne sont
plus des annotations. Les mesures, notes, tampons, zones de texte, bulles d'appel et surlignages restent des
annotations.</p>
<h3 id="drawing-6">Annuler</h3>
<p>Chaque forme dessinée est une étape, de même que chaque Convertir en dessin. L'enregistrement les conserve, et le fichier
rouvert les présente sur leur calque.</p>


<h2 id="properties">Couleurs, bordures et styles</h2>
<p class="intro">Le panneau Propriétés définit la couleur, l'épaisseur, le remplissage, l'opacité et d'autres paramètres des
annotations : de celle qui est sélectionnée, ou des prochaines qu'un outil crée. Le Coffre à outils garde vos
styles favoris à portée d'un clic.</p>
<h3 id="properties-panel">Le panneau Propriétés</h3>
<p class="shortcut">F6</p>
<p class="where">Affichage &gt; Panneau Propriétés ; Outils &gt; Panneau Propriétés ; onglet Annoter, groupe Styles ;
onglet Affichage, groupe Panneaux</p>
<p>Ce qu'il modifie dépend de ce qui est sélectionné :</p>
<ul>
<li>Lorsqu'un outil est actif, il définit le <b>style par défaut</b> de cet outil, enregistré pour la prochaine fois. Le
titre du panneau indique <b>Rectangle : style par défaut</b> sur un bandeau ambre (les prochains que vous créez
avec l'outil).</li>
<li>Lorsqu'une annotation est sélectionnée, il modifie <b>cette annotation</b>. Le titre indique <b>Sélection :
Rectangle</b> sur un bandeau bleu (l'annotation sur la page).</li>
</ul>
<p>Il définit la couleur de ligne, le remplissage (ou <b>Sans remplissage</b>), <b>Sans bordure</b> pour les cadres et les formes,
la couleur du texte, l'épaisseur de ligne, la taille de police, les pointes de flèche, la bordure en nuage et l'opacité.</p>
<p>Le curseur <b>Opacité</b> s'applique lorsque vous le relâchez, cliquez sur sa piste ou appuyez sur les touches
de direction lorsqu'il a le focus. Les annotations image, y compris les captures collées dans la zone grise à côté d'une page, acceptent
aussi une opacité.</p>
<h3 id="properties-1">Ce que vous venez de dessiner est sélectionné</h3>
<p>Il reste sélectionné avec son outil toujours actif, pour que vous puissiez modifier sa couleur, son épaisseur ou son opacité
dans Propriétés sans attendre. Faites glisser de nouveau pour dessiner le suivant (c'est alors celui-ci qui est
sélectionné).</p>
<p>Cliquez sur un endroit vide ou appuyez sur Échap pour le désélectionner ; Propriétés définit alors de nouveau le style de
l'outil.</p>
<p class="tip">En mode CAO, comme dans AutoCAD, ce que vous dessinez n'est pas sélectionné.</p>
<h3 id="properties-2">Définir par défaut</h3>
<p class="where">Clic droit sur une annotation &gt; Définir par défaut</p>
<p>Le style de l'annotation devient le style par défaut de son outil, pour les prochaines que vous créez avec cet
outil (comme Set as Default dans Bluebeam).</p>
<h3 id="properties-4">Opacité du remplissage</h3>
<p class="where">Panneau Propriétés, pour les zones de texte, bulles d'appel, rectangles, ellipses, cercles,
polygones, nuages, Surface, Périmètre et Volume</p>
<p>L'opacité du remplissage, de 100 (opaque) à 0 (aucun). Le contour et le texte conservent
l'<b>Opacité</b>.</p>
<p>Le remplissage est dessiné avec les deux combinées : une opacité du remplissage de 50 sur une annotation d'opacité 50 est
opaque au quart. Il est dessiné dans l'annotation elle-même, si bien que les autres visionneuses PDF l'affichent aussi.</p>
<h3 id="properties-lines">Pointes de flèche et style de ligne</h3>
<p class="where">Panneau Propriétés, pour Ligne, Flèche, Polyligne, Arc et Courbe</p>
<ul>
<li><b>Pointe de flèche de début</b> et <b>Pointe de flèche de fin</b> : chacune de son propre type (ouverte, fermée, inversée,
cercle, carré, losange, barre ou aucune), pour qu'une ligne puisse pointer dans les deux sens.</li>
<li><b>Flèche centrale</b> (ouverte ou fermée) : à mi-longueur de la ligne, pointant dans le sens où elle a été
dessinée.</li>
<li><b>Style de ligne</b> : continu, tirets, pointillés ou trait-point, ses tirets aussi longs que la ligne est
épaisse.</li>
</ul>
<p>Lorsqu'une extrémité est fermée (pleine), un cercle, un carré ou un losange à l'autre extrémité est aussi rempli :
une ligne PDF n'a qu'une couleur de remplissage pour ses extrémités.</p>
<p class="tip">Le PDF ne prévoit pas de pointe de flèche centrale : la flèche centrale est donc dessinée dans l'annotation elle-même.
KanzonasPDF la conserve, mais un autre logiciel qui redessine l'annotation à partir de ses paramètres affiche
la ligne sans elle.</p>
<h3 id="properties-6">Taille de la pointe de flèche</h3>
<p class="where">Panneau Propriétés, pour les lignes, flèches, polylignes, arcs, courbes, bulles d'appel et
cotes</p>
<p>Dimensionne les pointes de flèche, les autres extrémités de ligne et la flèche centrale de 25 % à 500 % de la taille
que donne l'épaisseur de ligne (100 %), pour qu'une ligne fine puisse avoir de grandes pointes.</p>
<p>Les autres logiciels PDF connaissent ses extrémités ; un logiciel qui redessine l'annotation à partir de ses paramètres les dessine
à la taille habituelle.</p>
<h3 id="properties-7">Choisir une couleur</h3>
<p>Chaque bouton de couleur et chaque commande de couleur ouvre la même fenêtre de couleur : Propriétés, <b>Couleur de ligne...</b>,
<b>Couleur de remplissage...</b> et <b>Couleur du texte...</b> de Modifier les objets, le cadre de modification du texte,
<b>Couleur du signet...</b>, Filigrane, Arrière-plan et Traitement par lots.</p>
<p>Au-dessus du sélecteur de couleur habituel, elle comporte deux rangées d'échantillons :</p>
<ul>
<li><b>Récentes</b> : les 12 dernières couleurs que vous avez choisies n'importe où dans KanzonasPDF, la plus récente en premier (toujours
là après un redémarrage).</li>
<li><b>Dans ce document</b> : les couleurs qu'utilisent les annotations du document ouvert (leurs couleurs de ligne, de remplissage et
de texte), la plus utilisée en premier.</li>
</ul>
<p>Cliquez sur un échantillon pour choisir sa couleur ; pointez dessus pour voir sa valeur (#rrggbb). Toute couleur que vous choisissez,
depuis un échantillon ou depuis le sélecteur, passe en tête de Récentes. Une rangée n'apparaît que si elle contient
des couleurs (aucun document ouvert : pas de rangée Dans ce document).</p>
<h3 id="properties-9">Rétablir les valeurs par défaut</h3>
<p class="where">Panneau Propriétés, avec un outil sélectionné</p>
<p>Rétablit le style d'origine de l'outil.</p>
<h3 id="properties-10">Coffre à outils</h3>
<p class="shortcut">F8</p>
<p class="where">Affichage &gt; Coffre à outils ; onglet Annoter, groupe Styles ; onglet Affichage, groupe Panneaux</p>
<p>Vos styles d'annotation favoris, à portée d'un clic. F8 ou le bouton l'ouvre et, lorsqu'il est
affiché, le referme (s'il se trouve derrière l'onglet Propriétés, il est mis au premier plan).</p>
<ol>
<li>Cliquez sur une entrée.</li>
<li>Dessinez : vous obtenez cet outil avec cette couleur et cette taille. Les paramètres normaux de l'outil restent tels qu'ils
étaient.</li>
</ol>
<p>Il contient au départ quelques entrées toutes prêtes : nuage de révision rouge, surlignage jaune et vert, flèche
rouge, rectangle bleu, zone de texte de note rouge, bulle d'appel jaune, tampons APPROUVÉ et REJETÉ. Renommez-les ou
supprimez-les (clic droit).</p>
<ul>
<li>Pour enregistrer les vôtres : dessinez une annotation et donnez-lui un style, sélectionnez-la et cliquez sur <b>Ajouter</b> (si aucune annotation
n'est sélectionnée, Ajouter enregistre les paramètres de l'outil d'annotation sélectionné).</li>
<li><b>Plus</b> &gt; Ajouter les outils de départ rétablit les entrées toutes prêtes.</li>
<li><b>Plus</b> &gt; Exporter la boîte à outils... et Importer une boîte à outils... permettent de partager un coffre avec
d'autres personnes.</li>
</ul>


<h2 id="rotate">Faire pivoter les annotations</h2>
<p class="intro">Faites pivoter une forme par sa poignée ronde, ou saisissez un angle exact dans le panneau
Propriétés.</p>
<h3 id="rotate-handle">Avec la poignée ronde</h3>
<ol>
<li>Sélectionnez une forme.</li>
<li>Faites glisser la <b>poignée ronde</b> au-dessus d'elle. En mode CAO : cliquez dessus, déplacez, cliquez.</li>
</ol>
<p>Maintenez Maj enfoncée pour des pas de 15&deg;.</p>
<h3 id="rotate-angle">Selon un angle exact</h3>
<p class="where">Panneau Propriétés &gt; Rotation</p>
<p>Saisissez un angle dans <b>Rotation</b> (dans le sens inverse des aiguilles d'une montre).</p>
<p class="tip">Les zones de texte et les bulles d'appel pivotent par pas de 90&deg; (une limite des zones de texte
PDF).</p>


<h2 id="arrange">Aligner, répartir et ordonner</h2>
<p class="intro">Alignez des éléments, espacez-les régulièrement, placez-les devant ou derrière les uns les autres,
groupez-les et retournez-les. Il peut s'agir d'annotations ou des lignes, formes, images et texte propres à la
page.</p>
<h3 id="arrange-align">Aligner</h3>
<p class="where">Menu Organiser ; onglet Organiser, groupe Aligner ; onglet CAO, groupe Édition ; la barre d'outils Organiser,
avec les barres d'outils classiques</p>
<ol>
<li>Sélectionnez deux éléments ou plus.</li>
<li>Choisissez <b>Aligner à gauche</b>, <b>Aligner au centre (horizontalement)</b>, <b>Aligner à droite</b>, <b>Aligner
en haut</b>, <b>Aligner au milieu (verticalement)</b> ou <b>Aligner en bas</b>.</li>
</ol>
<p>Les éléments peuvent être de tout type et mélangés : des annotations, et les lignes, formes, images et
texte propres à la page sélectionnés avec Modifier les objets ou un rectangle de sélection en mode CAO. Le texte de la page est seulement déplacé (son cadre
conserve sa taille). Toute la modification s'annule d'un seul Ctrl+Z.</p>
<h3 id="arrange-1">Aligner par rapport à</h3>
<p class="where">Organiser &gt; Aligner par rapport à ; onglet Organiser, groupe Aligner sur ; la liste déroulante de la
barre d'outils Organiser</p>
<p>Ce sur quoi les éléments s'alignent :</p>
<ul>
<li><b>Aligner sur le premier élément sélectionné</b> (par défaut)</li>
<li><b>Aligner sur le dernier élément sélectionné</b></li>
<li><b>Aligner sur toute la sélection</b></li>
<li><b>Aligner sur la page</b></li>
</ul>
<p>Premier et dernier suivent l'ordre dans lequel vous avez sélectionné les éléments, annotations comme objets propres à la
page. L'annotation sélectionnée en premier a un contour plus épais.</p>
<h3 id="arrange-2">Répartir horizontalement</h3>
<p class="where">Menu Organiser ; onglet Organiser, groupe Répartir ; onglet CAO, groupe Édition</p>
<p><b>Répartir horizontalement</b> et <b>Répartir verticalement</b> s'appliquent à trois éléments ou plus :
ils rendent les intervalles égaux, et les deux éléments extérieurs restent en place.</p>
<h3 id="arrange-3">Mettre au premier plan</h3>
<p class="where">Menu Organiser ; onglet Organiser, groupe Ordre ; onglet Dessin, groupe Ordre ; onglet CAO, groupe
Édition</p>
<p>Quatre commandes modifient quel élément est dessiné par-dessus quel autre :</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Touches</th><th>Commande</th></tr>
<tr><td>Ctrl+Maj+]</td><td><b>Mettre au premier plan</b></td></tr>
<tr><td>Ctrl+]</td><td><b>Avancer</b></td></tr>
<tr><td>Ctrl+[</td><td><b>Reculer</b></td></tr>
<tr><td>Ctrl+Maj+[</td><td><b>Mettre en arrière-plan</b></td></tr>
</table>
<p>Lorsque des images ou des formes de la page elle-même sont sélectionnées (outil Modifier les objets), elles modifient plutôt leur
ordre dans la page (voir <a href="#editobjects-9">Ordre de superposition</a>).</p>
<h3 id="arrange-4">Grouper</h3>
<p class="shortcut">Ctrl+G</p>
<p class="where">Menu Organiser ; onglet Organiser, groupe Groupe ; le menu contextuel</p>
<p><b>Grouper</b> fait des annotations sélectionnées un seul groupe : un clic sur l'une d'elles les sélectionne toutes, si bien
qu'elles se déplacent, se copient, changent de style (Propriétés) et se suppriment ensemble. Les copies forment aussi un groupe.</p>
<ul>
<li><b>Dissocier</b> (Ctrl+Maj+G) les rend de nouveau indépendantes.</li>
<li>Grouper des groupes déjà formés parmi elles crée un groupe plus grand.</li>
<li>Aligner et Répartir déplacent un groupe comme un seul élément, si bien que ses annotations conservent leur place dans celui-ci.</li>
</ul>
<p>C'est le groupe de la norme PDF (une annotation « en réponse à » la première, de type Group) : Acrobat
les garde donc ensemble lui aussi ; dans les autres logiciels, elles restent des annotations séparées.</p>
<p class="tip">Des annotations et des objets propres à la page ne peuvent pas former un même groupe (un PDF sépare les deux) :
lorsque les deux sont sélectionnés, Grouper reste grisé, et son info-bulle explique pourquoi.</p>
<h3 id="arrange-drawing">Grouper le dessin propre à la page</h3>
<p class="where">Outil Modifier les objets ou mode CAO ; puis Organiser &gt; Grouper, le groupe Groupe de l'onglet
Dessin ou le menu contextuel</p>
<p>Lorsque des lignes, formes, images et texte du dessin propre à la page sont sélectionnés, <b>Grouper</b> en fait
un seul groupe de dessin, du type sous lequel les logiciels de CAO exportent les blocs. Un clic sur n'importe quelle partie, y compris son texte,
le sélectionne entièrement, et il se déplace, se copie et se supprime comme un seul objet. Dissocier le défait
de nouveau, ses éléments restant sélectionnés.</p>
<ul>
<li>Il est dessiné là où se trouvait le dernier d'entre eux : ce qui était dessiné entre eux se retrouve en dessous
de lui.</li>
<li>Son texte est réécrit à l'intérieur dans sa propre police, sa taille et sa couleur, comme lors du déplacement de texte ; il
reste possible de le rechercher et de le copier. Modifier le texte le modifie toujours, mais une ligne ainsi modifiée sort
du groupe (groupez-la de nouveau, ou Dissocier d'abord et Grouper ensuite).</li>
<li>Des objets situés sur des calques différents peuvent former un groupe : chacun conserve son propre calque à l'intérieur, si bien que masquer
un calque dans le panneau Calques masque toujours uniquement les objets de ce calque.</li>
<li>Des objets dessinés sous des détourages différents (découpés selon des zones différentes) ne peuvent pas former un groupe, pas plus que des parties
d'une page balisée qui appartiennent à des balises différentes.</li>
</ul>
<p>Un groupe sélectionné apparaît comme un seul cadre, et Propriétés le nomme avec ce qu'il contient, par exemple
<b>Sélection : Groupe (31 objets)</b> (les objets des groupes qu'il contient sont comptés aussi). Sur un grand
dessin, grouper et déplacer un groupe est rapide : ces opérations partent des objets tels qu'ils ont déjà été lus.</p>
<h3 id="arrange-5">Retourner horizontalement</h3>
<p class="where">Menu Organiser ; onglet Organiser, groupe Groupe ; le menu contextuel</p>
<p><b>Retourner horizontalement</b> et <b>Retourner verticalement</b> font une symétrie de la sélection de gauche à droite ou de haut
en bas par rapport à son milieu, telle que la page est affichée.</p>
<ul>
<li>Un groupe est retourné d'un bloc (chaque partie à sa place symétrique).</li>
<li>Les objets propres à la page sélectionnés avec Modifier les objets sont retournés aussi.</li>
<li>Le texte reste lisible dans le bon sens.</li>
</ul>
<p class="tip">La commande Miroir du mode CAO fait de même par rapport à n'importe quelle ligne sur laquelle vous cliquez.</p>


<h2 id="objects">Panneau Objets et verrouillage</h2>
<p class="intro">Listez les annotations d'une page, sélectionnez-en une recouverte par d'autres, modifiez leur
ordre, et verrouillez-les ou masquez-les une par une.</p>
<h3 id="objects-0">Panneau Objets</h3>
<p class="where">Affichage &gt; Panneau Objets ; onglet Affichage, sous la flèche du groupe Panneaux ; son icône dans
la bande des panneaux</p>
<p>Toutes les annotations de la page active, du premier plan (en haut de la liste) à l'arrière-plan.</p>
<ul>
<li>Cliquez sur une ligne pour sélectionner cette annotation, même si elle est entièrement recouverte par d'autres ;
Ctrl/Maj+clic en sélectionne plusieurs.</li>
<li><b>Premier plan</b>, <b>Monter</b>, <b>Descendre</b> et <b>Arrière-plan</b> modifient l'ordre d'empilement.</li>
</ul>
<p>La dernière ligne, <b>Contenu de la page</b>, est le PDF d'origine lui-même. Son texte et son dessin ne sont pas
des objets séparés que vous pouvez sélectionner (une feuille de CAO peut contenir plus de 100 000 segments de ligne).</p>
<p class="tip">Utilisez Modifier le texte pour le texte de la page et l'onglet Calques pour les calques de CAO.</p>
<h3 id="objects-1">Colonne Verrouiller</h3>
<p class="shortcut">Ctrl+L</p>
<p class="where">Organiser &gt; Verrouiller la sélection ; onglet Organiser, groupe Verrouiller ; la colonne Verrouiller du
panneau Objets</p>
<p>Une annotation verrouillée se comporte comme si elle faisait partie de la page. Elle ne peut être ni cliquée, ni déplacée, ni sélectionnée,
ni effacée, et un glissement sur elle démarre à la place un rectangle de sélection ou une nouvelle annotation.</p>
<p>Décochez Verrouiller (ou utilisez <b>Organiser &gt; Déverrouiller toutes les annotations</b>) pour la modifier de nouveau.</p>
<p class="tip">Le verrou est l'indicateur standard « verrouillé » du PDF : Acrobat et PDF-XChange le respectent
aussi.</p>
<h3 id="objects-2">Colonne Afficher</h3>
<p>Décochez Afficher pour masquer une seule annotation. Elle reste dans le fichier.</p>
<p class="tip">Décocher Afficher les annotations dans le menu Révision les masque toutes.</p>


<h2 id="stamps">Tampons</h2>
<p class="intro">Apposez sur une page un mot tel que APPROUVÉ, votre propre texte ou image, ou un tampon
que vous remplissez au moment de le placer.</p>
<h3 id="stamps-tool">Outil Tampon</h3>
<p class="shortcut">M</p>
<p class="where">Outils &gt; Annotations &gt; Tampon ; onglet Accueil, groupe Insérer ; onglet Annoter, groupe Bulle d'appel &amp;
tampons ; onglet CAO, groupe Annoter</p>
<ol>
<li>Sélectionnez <b>Tampon</b>.</li>
<li>Choisissez un tampon dans Propriétés (APPROUVÉ, BROUILLON, ...), ou saisissez votre propre texte.</li>
<li>Cliquez pour le placer.</li>
</ol>
<p><b>Alt+molette</b> avant le clic agrandit ou réduit le tampon, comme une signature.</p>
<p>Un tampon affiche au plus 200 caractères de son texte, et un tampon à remplir au plus 20 lignes.</p>
<h3 id="stamps-1">Ajouter mon nom</h3>
<p><b>Ajouter mon nom</b> et <b>Ajouter la date</b> sont des cases à cocher distinctes dans Propriétés. Les modifier
sur un tampon déjà placé le redessine (une date rajoutée affiche la date du jour).</p>
<h3 id="stamps-2">Ajouter un tampon image...</h3>
<p class="where">Propriétés, avec l'outil Tampon sélectionné</p>
<p>Ajoute votre propre image (PNG, JPG ou BMP) à la liste des tampons.</p>
<h3 id="stamps-3">Tampons à remplir</h3>
<ol>
<li>Choisissez <b>À remplir : N° de commande / Date de commande</b> ou <b>À remplir : N° de demande / Date de soumission</b> dans la
liste des tampons.</li>
<li>Cliquez pour le placer.</li>
<li>Saisissez le numéro et la date dans la boîte de dialogue qui les demande. La date est au départ celle du jour, au
format de date de Préférences &gt; Vous.</li>
</ol>
<p>Double-cliquez sur un tampon placé pour modifier son contenu ; il se redimensionne pour s'ajuster. Le texte de son commentaire (dans la
liste Annotations, son fichier CSV et les autres logiciels PDF) se lit par exemple « N° de commande PO-4471, Date de commande
10/26/2026 ».</p>


<h2 id="legends">Légendes</h2>
<p class="intro">Un cadre qui liste les types d'annotations d'une page ou du document, avec un échantillon
de chacun, leur nombre et leurs totaux mesurés. Elle se tient à jour d'elle-même.</p>
<h3 id="legends-0">Légende</h3>
<p class="where">Outils &gt; Annotations &gt; Légende ; onglet Annoter, groupe Bulle d'appel &amp; tampons ; onglet CAO,
sous la flèche de Tampon</p>
<ol>
<li>Sélectionnez <b>Légende</b>.</li>
<li>Cliquez à l'emplacement de son coin supérieur gauche, ou tracez un cadre pour définir sa largeur (son texte est dimensionné
en conséquence).</li>
</ol>
<p>Comme dans Bluebeam, elle place un cadre qui liste les types d'annotations utilisés. Chaque ligne comporte :</p>
<ul>
<li>un petit échantillon dessiné dans le style propre à cette annotation (couleur, épaisseur de ligne, remplissage, nuage,
pointe de flèche...) ;</li>
<li>son libellé : le nom de l'outil, ou l'objet de l'annotation lorsqu'elle en a un (comme c'est souvent le cas des annotations
issues de Bluebeam), le nom de groupe d'un comptage, ou le mot d'un tampon ;</li>
<li>leur nombre.</li>
</ul>
<p>Les annotations d'un même type dans des styles différents (nuages rouges et nuages bleus) ont chacune leur ligne.
Les mesures affichent aussi leur longueur, surface ou volume total, dans les unités de la page (<b>Mesure &gt;
Définir l'échelle...</b>).</p>
<h3 id="legends-1">Elle se met à jour d'elle-même</h3>
<p>Lorsque des annotations sont ajoutées, modifiées ou supprimées, la légende change dans la même modification :
Ctrl+Z annule ensemble l'annotation et la mise à jour de la légende, et Rétablir rétablit les deux.</p>
<p>Elle ne se compte jamais elle-même ni une autre légende, ni les annotations masquées, les marques de caviardage, les espaces réservés
aux signatures, ni les réponses et états de révision d'un fil de commentaires (ils font partie de l'annotation
à laquelle ils répondent).</p>
<p>L'application des caviardages la redessine à partir des annotations restantes (voir
<a href="#sign-7">Caviardage</a>).</p>
<h3 id="legends-2">Options</h3>
<p class="where">Panneau Propriétés : réglez-les avant de la placer, avec l'outil Légende sélectionné, ou sur une
légende sélectionnée</p>
<ul>
<li><b>Titre</b> : Légende au départ ; vide pour aucun.</li>
<li><b>Annotations de</b> : <b>Cette page</b> ou <b>Tout le document</b> (toutes les pages, les totaux dans
les unités de cette page).</li>
<li><b>Afficher le nombre</b> et <b>Afficher les totaux des mesures</b>.</li>
<li><b>Taille du texte</b>, <b>Bordure</b> et sa couleur, le remplissage et la couleur du texte.</li>
</ul>
<p>Elle se déplace, se redimensionne (son texte grandit ou rétrécit avec le cadre), se copie, se verrouille et s'annule comme toute
annotation. C'est une annotation tampon standard avec sa propre apparence : les autres logiciels PDF l'affichent et l'impriment
telle qu'elle apparaît ici, et <b>Révision &gt; Aplatir les commentaires...</b> l'intègre à la page.</p>


<h2 id="images">Images et fichiers joints</h2>
<p class="intro">Placez une image ou un dessin SVG dans la page, ou joignez n'importe quel fichier (une vidéo, une
feuille de calcul, une photo) pour qu'il voyage à l'intérieur du PDF.</p>
<h3 id="images-0">Outil Image</h3>
<p class="where">Outils &gt; Annotations &gt; Image ; onglet Accueil, groupe Insérer ; onglet CAO, sous la flèche de
Tampon</p>
<ol>
<li>Sélectionnez <b>Image</b>.</li>
<li>Tracez un cadre, ou cliquez pour placer l'image à sa taille naturelle.</li>
<li>Choisissez une image (PNG, JPEG, BMP, GIF, TIFF) ou un dessin SVG.</li>
</ol>
<p>Dans un cadre, elle est ajustée à l'intérieur en conservant ses proportions. L'image est incorporée au PDF dans
sa qualité et sa taille de fichier d'origine et fait partie de la page elle-même, comme Ajouter une image dans Acrobat :
les visionneuses PDF ne peuvent ni la déplacer ni la supprimer.</p>
<p>Un SVG est inséré sous forme de ses propres lignes, formes et texte, nets à tout niveau de zoom, comme un seul groupe dans <b>Modifier
les objets</b> (Dissocier le décompose en ses formes). Une image vers laquelle un SVG ne fait que pointer, dans un autre
fichier, est ignorée.</p>
<ul>
<li>Déplacez-la, redimensionnez-la, faites-la pivoter ou supprimez-la avec <b>Modifier les objets</b> (Maj+O), comme dans Acrobat et
PDF-XChange.</li>
<li>Pour une image qui reste une annotation déplaçable, utilisez <b>Ajouter un tampon image...</b> avec l'outil
Tampon.</li>
<li>Les signatures, initiales et dates placées font partie de la page de la même façon.</li>
</ul>
<h3 id="images-1">Outil Joindre un fichier</h3>
<p class="where">Outils &gt; Annotations &gt; Joindre un fichier ; onglet Accueil, groupe Insérer ; onglet Annoter, groupe Bulle d'appel
&amp; tampons</p>
<ol>
<li>Sélectionnez <b>Joindre un fichier</b>.</li>
<li>Cliquez à l'emplacement de l'icône de trombone.</li>
<li>Choisissez n'importe quel fichier, par exemple une vidéo, une feuille de calcul ou une photo.</li>
</ol>
<p>Le fichier est incorporé dans le PDF : il voyage donc avec lui. <b>Double-cliquez sur l'icône</b> pour
ouvrir le fichier dans le programme que votre ordinateur utilise pour ce type de fichier (les vidéos se lisent dans votre lecteur vidéo habituel).
Adobe Acrobat, Bluebeam et PDF-XChange peuvent aussi les ouvrir.</p>
<p>Les vidéos ne se lisent pas dans la page : cela ne fonctionne que dans quelques lecteurs PDF, joindre la vidéo est donc le
moyen fiable d'envoyer une vidéo avec un PDF.</p>
<p class="tip">Les fichiers volumineux augmentent d'autant la taille du PDF (un avertissement s'affiche au-delà de 50 MB).</p>
<h3 id="images-3">Pièces jointes</h3>
<p class="where">Document &gt; Pièces jointes... ; onglet Pages, sous la flèche du groupe Document</p>
<p>Tous les fichiers joints à ce PDF, y compris ceux ajoutés par d'autres logiciels. <b>Ouvrir</b>, <b>Enregistrer
sous...</b>, <b>Atteindre</b> sa page, ou <b>Supprimer</b>.</p>
<p>Pour votre sécurité, Ouvrir demande d'abord confirmation et n'ouvre que les documents, images, sons, vidéos et
dessins courants (PDF, texte, Word/Excel/PowerPoint sans macros, images, MP3/MP4, DWG/DXF...). Tout le
reste, y compris les programmes, scripts, pages web et fichiers Office avec macros, n'est pas ouvert.</p>
<p class="tip">Pour ouvrir un fichier qu'Ouvrir refuse, utilisez Enregistrer sous et ouvrez-le vous-même si vous lui faites confiance. Sous
Windows, les copies ouvertes sont marquées comme téléchargées depuis Internet : Windows et Office les traitent
donc avec la même prudence.</p>


<h2 id="editobjects">Modifier les objets propres au PDF</h2>
<p class="intro">Sélectionnez, déplacez, redimensionnez, faites pivoter, restylez, copiez et supprimez les images, les formes et
le texte qui font partie de la page elle-même, et non les annotations placées dessus.</p>
<h3 id="editobjects-tool">Outil Modifier les objets</h3>
<p class="shortcut">Maj+O</p>
<p class="where">Outils &gt; Modifier les objets ; onglet Accueil, groupe Outils ; onglet Dessin, groupe Édition ; onglet CAO,
groupe Sélection</p>
<ol>
<li>Choisissez <b>Modifier les objets</b>.</li>
<li>Pointez un objet pour voir son contour.</li>
<li>Cliquez pour le sélectionner.</li>
</ol>
<p>Comme la fonction Edit content de Bluebeam, il agit sur les images (logos, photos, numérisations) et les formes vectorielles
(lignes, rectangles, cercles, courbes, zones remplies, tracés de CAO) qui font partie de la page
elle-même, pas sur les annotations. En mode de souris CAO, il prend aussi les annotations dessinées sur le dessin (voir
<a href="#cad">Mode CAO</a>).</p>
<p>Les lignes sont saisies à quelques pixels près ; une forme remplie est saisie n'importe où à l'intérieur.</p>
<p class="tip">Hors du mode CAO, un clic sur le mauvais type d'élément indique dans la barre d'état quel outil
le sélectionne : <b>Sélection</b> sur les lignes ou les images propres à la page, <b>Modifier les objets</b> sur une
annotation.</p>
<h3 id="editobjects-1">Texte</h3>
<p>Le texte propre à la page (le texte que vous avez ajouté et celui du PDF) se sélectionne un paragraphe à la
fois : cliquez sur un mot pour sélectionner son paragraphe. Tout ce que vous avez ajouté en une fois est sélectionné ensemble.</p>
<ul>
<li>Un cadre de sélection ne prend du texte que s'il ne contient ni image ni forme : un cadre autour
d'un détail de dessin sélectionne ses tracés, pas ses étiquettes.</li>
<li>Ctrl+clic ajoute du texte à une sélection.</li>
<li>Appuyez sur <b>Suppr</b> (ou Retour arrière), ou faites un clic droit &gt; <b>Supprimer</b>, pour l'effacer.</li>
<li>Faites-le glisser pour le déplacer (les surlignages et autres annotations placés dessus suivent).</li>
<li>Dans la mesure du possible, il se déplace tel que le PDF l'a écrit, dans ses propres polices : une formule garde ses symboles.</li>
<li>Déplacé sur une trame ou un cadre rempli, il reste devant.</li>
<li>Copier, Couper, Coller et Dupliquer (Ctrl+C, Ctrl+X, Ctrl+V, Ctrl+D) le copient avec ses styles en tant que
texte de page, y compris vers une autre page ou un autre document (voir <a href="#clipboard">Copier, couper et
coller</a>).</li>
</ul>
<p>En mode de souris <b>CAO</b>, la sélection fonctionne plutôt comme dans AutoCAD : une fenêtre bleue (de gauche à
droite) prend les lignes, le texte, les images et les annotations entièrement à l'intérieur, un cadre de capture vert (de droite
à gauche) tout ce qu'il touche, texte et tracés ensemble. Les clics, cadres et lassos s'ajoutent à la
sélection, Maj en retire et Échap la vide, et les commandes de l'onglet CAO la modifient (voir
<a href="#cad">Mode CAO</a>).</p>
<p>Le texte n'est ni redimensionné, ni pivoté, ni réordonné ici : modifiez ses mots, sa police et sa taille avec Modifier le
texte. Les images et lignes situées dessous restent en place.</p>
<p class="tip">Si un autre texte le chevauche de si près que certaines de ses lettres disparaîtraient aussi,
KanzonasPDF vous demande d'abord confirmation.</p>
<p><b>Pages numérisées :</b> le texte reconnu sur une numérisation (OCR) est sélectionné ici, en mode CAO aussi, sous la forme
des mots visibles dans la numérisation.</p>
<ul>
<li>Le pointeur en trace le contour ; un clic, un cadre ou un lasso les prend.</li>
<li>Déplacés ou supprimés seuls, les mots de la numérisation sont déplacés ou effacés eux aussi, comme avec Modifier le texte (voir
<a href="#edittext-13">Pages numérisées</a>).</li>
<li>Pris avec l'image de la numérisation (un cadre autour de toute la feuille), ils se déplacent avec elle tels
quels.</li>
<li>Leur couleur, leur police et leur taille se modifient avec Modifier le texte, pas ici.</li>
</ul>
<p>Les autres textes invisibles, comme la copie consultable du texte d'un dessin de CAO, ne sont pas sélectionnés : un
clic à cet endroit prend les lignes dessinées.</p>
<h3 id="editobjects-2">Groupes</h3>
<p>Un groupe de dessin que la page place d'un seul tenant (les annotations et tampons aplatis deviennent de tels groupes, et
certains programmes exportent tout un dessin en un seul groupe) se sélectionne, se déplace, se redimensionne, pivote, se supprime et
se réordonne comme un seul objet, comme dans Acrobat et PDF-XChange. Un clic sur du texte à l'intérieur d'un groupe sélectionne
le groupe.</p>
<p>Un groupe qui remplit toute la page n'est pas sélectionné par un clic (sinon la feuille serait saisie à chaque clic
sur une zone vierge) : tracez un cadre de sélection autour de la page pour le sélectionner.</p>
<ul>
<li>Clic droit &gt; <b>Grouper</b> (Ctrl+G) réunit les lignes, formes, images, textes
et groupes sélectionnés en un seul groupe (voir <a href="#arrange-drawing">Grouper le dessin propre à la page</a>).</li>
<li>Clic droit sur un groupe &gt; <b>Dissocier</b> pour le décomposer : son aspect ne change pas, mais ses formes
et images deviennent des objets distincts que vous pouvez sélectionner un par un, et son texte peut être modifié avec
Modifier le texte.</li>
<li>Un groupe ne contenant qu'un autre groupe (comme beaucoup de programmes les écrivent) est décomposé en une seule fois ;
un groupe contenant des groupes les conserve après une seule commande Dissocier.</li>
</ul>
<h3 id="editobjects-3">Plusieurs à la fois</h3>
<ul>
<li>Ctrl+clic ajoute ou retire un objet.</li>
<li>Tracez un cadre à partir d'un espace vide pour sélectionner tout ce qui se trouve entièrement à l'intérieur (Ctrl+glisser ajoute à la
sélection). Dans les dessins de CAO, une « forme » est souvent composée de nombreuses lignes distinctes : un cadre est donc le moyen le plus rapide
de la saisir.</li>
</ul>
<p><b>Sur plusieurs pages :</b> ce qui est sélectionné sur une page le reste (contour en pointillés bleus) pendant
que vous ajoutez à la sélection sur une autre. Suppr supprime le tout en une seule étape (une seule annulation rétablit
tout), et les autres commandes (déplacement, touches fléchées, Copier, Propriétés...) agissent sur ce qui est
sélectionné sur la page où vous vous trouvez. Un simple clic recommence la sélection.</p>
<h3 id="editobjects-move">Déplacer, redimensionner et faire pivoter</h3>
<p><b>Déplacer :</b> faites glisser la sélection. Les formes suivent le pointeur (ce n'est pas un cadre vide), et
le texte se déplace tel quel, en laissant son ancien emplacement vide : il ne semble pas copié pendant le glissement. La
page elle-même ne change qu'au relâchement : un grand groupe reste donc rapide à faire glisser. Relâchez au-dessus
d'une autre page pour l'y déplacer (son contour montre où il arrive) ; les annotations déplacées avec Sélection font
de même.</p>
<p><b>Redimensionner :</b> faites glisser une poignée d'angle pour redimensionner en conservant les proportions (maintenez Maj pour
étirer librement), ou une poignée latérale pour élargir ou allonger. Redimensionner une forme met aussi à l'échelle
l'épaisseur de ses traits. En mode CAO, on clique sur une poignée, on la déplace puis on clique de nouveau (voir
<a href="#cad">Mode CAO</a>).</p>
<p><b>Faire pivoter :</b> faites glisser la <b>poignée ronde</b> située au-dessus. L'objet pivote autour de son centre, l'angle s'affiche
dans la barre d'état et Maj le fait pivoter par pas de 15&deg;. Pour le faire pivoter d'un angle exact, clic droit
&gt; <b>Faire pivoter selon un angle...</b> et saisissez les degrés (dans le sens antihoraire, comme la Rotation d'une annotation ;
-90 le fait pivoter d'un quart de tour dans le sens horaire).</p>
<p>Le panneau <b>Propriétés</b> affiche aussi l'angle :</p>
<ul>
<li>Une image ou un groupe seul affiche sa <b>Rotation</b> : saisissez un angle et l'objet pivote jusqu'à celui-ci.</li>
<li>Les lignes et les formes, ou plusieurs objets, n'ont pas d'angle propre : le panneau affiche donc <b>Faire pivoter
de</b>, de combien ils ont pivoté depuis leur sélection. Saisissez un nombre, ou modifiez-le avec les
flèches, par pas de 5&deg;, et ils pivotent de la différence ; une nouvelle sélection part de 0.</li>
</ul>
<p class="tip">Le texte se déplace mais ne pivote pas : une sélection contenant du texte n'a donc pas de poignée ronde
(la commande Faire pivoter du mode CAO laisse aussi le texte en place).</p>
<h3 id="editobjects-5">Épaisseur de ligne</h3>
<p class="where">Panneau Propriétés, avec des lignes ou des formes à contour sélectionnées (Modifier les
objets ou mode CAO)</p>
<p>Il affiche leur épaisseur telle qu'elle est dessinée sur la page, en points (vide si elles diffèrent). Saisissez une épaisseur et
appuyez sur Entrée, ou modifiez-la avec les flèches, et elles sont dessinées avec cette épaisseur. Chaque modification est une étape
qu'Annuler défait ; le reste de la page reste inchangé.</p>
<p>Il s'agit de l'épaisseur sur la page, quelle que soit l'échelle à laquelle une ligne est dessinée dans le dessin.</p>
<p class="tip">Pour voir temporairement toutes les lignes fines sans modifier le fichier, utilisez <b>Affichage &gt; Afficher
les épaisseurs de ligne</b>.</p>
<h3 id="editobjects-style">Couleurs, style de ligne et pointes de flèche</h3>
<p class="where">Panneau Propriétés, à côté d'Épaisseur de ligne, pour la même sélection</p>
<ul>
<li><b>Couleur de ligne</b> (lignes et contours) et <b>Couleur de remplissage</b> (formes remplies), telles que le dessin
les définit.</li>
<li><b>Style de ligne</b> : continu, tirets, pointillés, trait-point.</li>
<li>Pour les lignes (droites, polylignes et courbes, pas les formes fermées) : <b>Pointe de flèche de début</b>, <b>Pointe de flèche
de fin</b> et <b>Flèche centrale</b> : aucune, ouverte ou fermée (un triangle avec contour).</li>
<li><b>Taille de la pointe de flèche</b> : de 25% à 500% de la taille que donne l'épaisseur de la ligne (100%). Elle est conservée
quand l'épaisseur de la ligne, le Style de ligne ou les pointes de flèche changent.</li>
</ul>
<p>Les pointes de flèche font alors partie de la ligne : elles se déplacent, pivotent et changent de couleur avec elle, et elles ont
la même épaisseur que la ligne. Sur une ligne en tirets ou en pointillés, elles restent dessinées en trait continu.</p>
<p>Chaque modification est une étape qu'Annuler défait ; choisir aucune retire à nouveau les pointes de flèche. Les
outils Ligne, Flèche, Polyligne et Arc de l'onglet Dessin ont aussi Taille de la pointe de flèche.</p>
<h3 id="editobjects-menu">Supprimer et le menu contextuel</h3>
<p>Suppr (ou Retour arrière) supprime la sélection. Échap la désélectionne. Faites un clic droit sur la sélection
pour :</p>
<ul>
<li>Couper, Copier, Coller et Dupliquer ;</li>
<li>Grouper, et Dissocier (groupes) ;</li>
<li><b>Couleur de ligne...</b>, <b>Couleur de remplissage...</b> et <b>Couleur du texte...</b> ;</li>
<li>Faire pivoter dans le sens horaire, Faire pivoter dans le sens antihoraire et Faire pivoter selon un angle... (pas avec du texte
sélectionné) ;</li>
<li>les commandes d'ordre de superposition, Ajouter un lien... et Supprimer ;</li>
<li>pour une seule image, Copier l'image (Ctrl+V la colle comme annotation d'image) et Enregistrer l'image
sous....</li>
</ul>
<h3 id="editobjects-8">Dupliquer</h3>
<p class="shortcut">Ctrl+D</p>
<p>Place des copies du texte, des images et des formes sélectionnés légèrement en bas à droite sur la même
page, sélectionnées, pour que vous puissiez les faire glisser à leur place.</p>
<p><b>Copier</b> (Ctrl+C), <b>Couper</b> (Ctrl+X) et <b>Coller</b> (Ctrl+V) les transfèrent vers une autre page ou un autre
document (voir <a href="#clipboard">Copier, couper et coller</a>).</p>
<h3 id="editobjects-9">Ordre de superposition</h3>
<p class="where">Menu contextuel ; menu Organiser</p>
<p>Quand les objets propres à la page se recouvrent, sélectionnez-en un et utilisez <b>Mettre au premier plan</b>
(Ctrl+Maj+]), <b>Avancer</b> (Ctrl+]), <b>Reculer</b> (Ctrl+[) ou <b>Mettre en
arrière-plan</b> (Ctrl+Maj+[).</p>
<ul>
<li>Premier plan et arrière-plan signifient devant ou derrière tout ce qui se trouve sur la page, y compris le texte
de la page.</li>
<li>Avancer et Reculer le font passer au-delà de l'objet suivant qu'il chevauche.</li>
</ul>
<p>L'objet conserve ses couleurs, son style de ligne et sa transparence. S'il était découpé par un contour de détourage
à son ancien emplacement, il ne l'est plus à son nouvel emplacement.</p>
<h3 id="editobjects-notes">Bon à savoir</h3>
<ul>
<li>Seuls les objets sélectionnés changent : le déplacement, le redimensionnement et la rotation conservent leur place dans
l'ordre de dessin (un texte imprimé sur une image reste au-dessus), leurs couleurs et leurs styles de ligne, et
les images ne sont pas recompressées : la qualité ne baisse pas. Ctrl+Z annule chaque modification.</li>
<li>Une exception : un texte, une ligne ou un contour déplacé sur une zone tramée ou remplie dessinée après
passe devant, pour ne pas disparaître dessous. Une forme remplie ou une image garde sa place (elle couvrirait ce
sur quoi elle arrive) ; utilisez <b>Mettre au premier plan</b> pour la mettre au-dessus.</li>
<li>Les objets à l'intérieur d'un objet groupé (un XObject de formulaire ; utilisez d'abord Dissocier) et les contours de détourage
ne peuvent pas être sélectionnés avec cet outil.</li>
<li>Sur les très grands dessins, le premier clic sur une page prend un moment, le temps que la page soit
lue.</li>
</ul>


<h2 id="edittext">Modifier le texte propre au PDF</h2>
<p class="intro">Modifiez les mots propres à la page, ou ajoutez-en de nouveaux, avec un seul outil : <b>Modifier le texte</b>.
Ce que vous saisissez est écrit dans la page elle-même, et non ajouté comme annotation.</p>
<h3 id="edittext-0">Nouveau texte</h3>
<p class="shortcut">Ctrl+E</p>
<p class="where">Outils &gt; Modifier le texte ; onglet Accueil &gt; Outils ; onglet CAO &gt; Édition</p>
<ol>
<li>Choisissez <b>Outils &gt; Modifier le texte</b>.</li>
<li>Cliquez sur un emplacement vide et saisissez votre texte. Maj+Entrée commence une nouvelle ligne.</li>
<li>Appuyez sur Entrée, ou cliquez ailleurs, pour terminer.</li>
</ol>
<p>Un seul outil modifie le texte de la page et en ajoute : inutile de passer d'un outil à l'autre. Le
texte est écrit dans la page elle-même, comme avec Add Text d'Acrobat : les lecteurs PDF ne peuvent pas le modifier, et
Modifier le texte le modifie ensuite. Le nouveau texte est mémorisé comme un seul bloc : Modifier le texte le rouvre en entier
(voir <a href="#edittext-2">Modifier le texte que vous avez ajouté</a>). Seules les lettres utilisées sont enregistrées dans le
fichier.</p>
<p>Quand du texte est sélectionné, un clic sur un emplacement vide ne fait que vider la sélection ; cliquez de nouveau pour saisir
à cet endroit.</p>
<p>Avec Modifier le texte choisi et aucun texte ouvert, Propriétés affiche <b>Nouveau texte</b> : choisissez-y sa police
(toute police installée, plus Gras et Italique), sa taille et sa couleur.</p>
<ul>
<li>La <b>Taille de police</b> et la <b>Police</b> peuvent aussi être modifiées pendant la saisie : elles modifient les
mots sélectionnés dans la zone, ou tous les mots si aucun n'est sélectionné, et s'affichent aussitôt.</li>
<li>Votre texte suivant recommence dans la police et la taille de Nouveau texte.</li>
<li>Les boutons de style au-dessus de la zone mettent en forme des mots isolés, comme dans Modifier le texte (voir
<a href="#edittext-6">Gras, italique, souligné et couleur pour des mots isolés</a>).</li>
</ul>
<p class="tip">Modifier le texte a remplacé l'outil Ajouter du texte (Maj+T), qui était un outil
distinct.</p>
<h3 id="edittext-box">La zone de saisie</h3>
<p>Pour le nouveau texte et pour le texte en cours de modification :</p>
<ul>
<li>La zone a la largeur de ce que vous saisissez et s'agrandit ou se réduit avec. Faites glisser une poignée latérale de la
zone pour la rétrécir : les mots reviennent à la ligne selon sa largeur.</li>
<li>Elle est transparente : les lignes, le texte et les annotations de la page situés dessous restent visibles, pour que vous puissiez aligner les mots
sur eux. Pendant que vous modifiez un texte, ce texte est retiré de la page sous la zone.</li>
<li>Le texte saisi agrandi (voir <a href="#edittext-small">Petit texte en zoom arrière</a>) se trouve dans une
zone blanche, tout comme celui de Modifier le texte sur une feuille de dessin assez lourde pour mettre un moment à s'afficher. Dans ce cas,
le texte déplacé avec Modifier les objets se déplace sous forme de contour, et ne bouge pas avant que vous relâchiez.</li>
</ul>
<h3 id="edittext-small">Petit texte en zoom arrière</h3>
<p>Sur une feuille de dessin affichée en entier, le texte trop petit pour être lu à ce zoom, nouveau ou modifié,
se saisit agrandi dans une zone juste en dessous de son emplacement. Un aperçu à sa taille réelle, dans un fin contour
en pointillés, montre exactement où il se placera.</p>
<p>Faites glisser la zone pour déplacer le texte ; l'aperçu suit.</p>
<h3 id="edittext-1">Sélectionner, déplacer et copier du texte avec Modifier le texte</h3>
<p class="where">L'outil Modifier le texte ; clic droit sur le texte sélectionné</p>
<p>Le texte fonctionne comme les zones de texte de PowerPoint :</p>
<ul>
<li>Un <b>clic</b> sur du texte le sélectionne d'un seul tenant, son paragraphe ou tout ce que vous avez ajouté en une
fois, avec un contour autour. Propriétés affiche sa police, sa taille et son style ; modifiés là, ils
modifient le texte sélectionné.</li>
<li>Ctrl+clic ajoute du texte à la sélection, et un cadre tracé à partir d'un espace vide sélectionne le texte
qu'il contient.</li>
<li><b>Appuyez dessus et faites glisser</b> pour le déplacer : le texte lui-même suit le pointeur et son ancien emplacement
est vide.</li>
<li>Échap ou un clic sur un espace vide vide la sélection (quand rien n'est sélectionné, un clic à cet endroit
saisit un nouveau texte, voir <a href="#edittext-0">Nouveau texte</a>).</li>
<li>Un <b>double-clic</b> ouvre le texte pour y saisir (voir ci-dessous) ; clic droit &gt;
<b>Modifier le texte</b> fait de même.</li>
</ul>
<p>Ces commandes agissent sur lui comme avec Modifier les objets (voir <a href="#clipboard">Copier, couper et coller</a>), y compris
depuis le menu contextuel :</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Touches</th><th>Commande</th></tr>
<tr><td>Ctrl+C</td><td><b>Copier</b></td></tr>
<tr><td>Ctrl+X</td><td><b>Couper</b></td></tr>
<tr><td>Ctrl+V</td><td><b>Coller</b>, à l'emplacement de la souris</td></tr>
<tr><td>Ctrl+D</td><td><b>Dupliquer</b></td></tr>
<tr><td>Suppr</td><td><b>Supprimer</b></td></tr>
</table>
<h3 id="edittext-2">Modifier le texte que vous avez ajouté</h3>
<ol>
<li>Avec l'outil Modifier le texte, double-cliquez sur n'importe quelle ligne du texte que vous avez ajouté (ou collé avec Modifier
les objets). Tout le texte s'ouvre, avec le curseur sur le mot cliqué.</li>
<li>Saisissez vos modifications.</li>
<li>Appuyez sur Entrée.</li>
</ol>
<p>La zone a la largeur à laquelle ses mots reviennent à la ligne (la largeur de ses lignes s'ils ne revenaient pas à la ligne), avec ses
sauts de ligne (Maj+Entrée) et chaque mot dans son propre style. Entrée le réécrit comme un seul bloc à partir de
son point de départ, renvoyé à la ligne selon la même largeur : le modifier encore et encore, enregistrer et rouvrir le
fichier ne le déplacent pas.</p>
<ul>
<li>Faites glisser une poignée latérale pour changer la largeur, ou le contour pour le déplacer.</li>
<li>Alt+double-clic modifie toujours une seule ligne.</li>
<li>Déplacé avec Modifier les objets, il reste un seul bloc.</li>
<li>Un caviardage appliqué sur certains de ses mots fait du reste un texte ordinaire de la page.</li>
</ul>
<p class="tip">Le texte ajouté avec KanzonasPDF 1.9 ou une version antérieure, ou par d'autres programmes, se modifie comme
avant : par paragraphe ou par ligne.</p>
<h3 id="edittext-3">Changer la police ou la taille d'une ligne</h3>
<ol>
<li>Avec l'outil Modifier le texte, double-cliquez sur la ligne. Propriétés affiche le style du texte à l'emplacement du
curseur.</li>
<li>Modifiez-y la <b>Taille de police</b>, <b>Gras</b> ou <b>Italique</b>. La modification s'applique aux mots
sélectionnés dans la zone (ils restent sélectionnés), ou à tout son texte si rien n'est sélectionné.</li>
<li>Appuyez sur Entrée, que vous ayez modifié le texte ou non.</li>
</ol>
<p>Ou cliquez une fois sur la ligne, et Propriétés la modifie en entier. Une police choisie là s'applique à toute
la ligne.</p>
<p>Le choix ne s'applique qu'à cette ligne : la ligne suivante que vous ouvrez retrouve sa propre police et sa propre taille
(<b>Conserver la police de la ligne</b> / <b>Conserver la taille de la ligne</b>).</p>
<p class="tip">Choisie avant l'ouverture d'une ligne, une police ou une taille est celle de Nouveau texte, pour le texte que vous
ajoutez.</p>
<h3 id="edittext-4">Supprimer du texte</h3>
<p class="shortcut">Suppr</p>
<ol>
<li>Avec l'outil Modifier le texte, cliquez sur le texte.</li>
<li>Appuyez sur Suppr (ou faites un clic droit dessus &gt; <b>Supprimer</b>).</li>
</ol>
<p>Ou sélectionnez-le avec l'outil Modifier les objets et appuyez sur Suppr (voir
<a href="#editobjects">Modifier les objets propres au PDF</a>).</p>
<p>Tout le paragraphe est supprimé, toutes les lignes ajoutées en une fois ; les images et lignes situées dessous restent.
Ctrl+Z le rétablit.</p>
<h3 id="edittext-5">Modifier un paragraphe</h3>
<ol>
<li>Choisissez l'outil Modifier le texte (Ctrl+E). Le contour en pointillés sous le pointeur montre ce qu'un
double-clic modifie : un paragraphe entier ou une seule ligne (maintenez Alt pour une seule ligne).</li>
<li>Double-cliquez n'importe où dans un paragraphe. Le paragraphe entier s'ouvre dans une zone de sa largeur, avec
le curseur sur le mot cliqué.</li>
<li>Saisissez votre texte. Les mots reviennent à la ligne au fil de la saisie, comme dans Word ; Maj+Entrée commence un nouveau paragraphe.</li>
<li>Appuyez sur Entrée.</li>
</ol>
<p>Le paragraphe est réécrit dans sa police, sa taille, sa couleur et son interligne. Il conserve :</p>
<ul>
<li>son alignement : à gauche, à droite, centré ou justifié ;</li>
<li>une première ligne en retrait (un alinéa) ou en saillie (le retrait négatif d'un paragraphe numéroté) ;</li>
<li>le numéro ou la puce d'un élément de liste, à sa place (son texte est réécrit) ;</li>
<li>le style propre de chaque mot, pendant la modification et le renvoi à la ligne : sa police, sa taille, le gras, l'italique,
la couleur, le soulignement et le barré. La zone les affiche comme sur la page.</li>
</ul>
<p>Un mot coupé par un trait d'union en fin de ligne est recollé quand le dictionnaire connaît le mot
entier (spé-/cification) ; un mot composé (auto-/plaçant) conserve son trait d'union.</p>
<p>Faites glisser une poignée latérale pour l'élargir ou le rétrécir, ou le contour pour le déplacer. Les liens qu'il porte
suivent ; les surlignages et soulignements dessinés dans la page restent où ils étaient, car les mots se sont
déplacés à l'intérieur.</p>
<p class="tip">Un paragraphe qui s'allonge grandit vers le bas ; il ne repousse pas ce qui se trouve en dessous.
S'il empiète alors sur un autre texte ou dépasse le bas de la page, la barre d'état l'indique (Ctrl+Z
l'annule).</p>
<h3 id="edittext-6">Gras, italique, souligné et couleur pour des mots isolés</h3>
<p class="where">Les boutons au-dessus de la zone, pendant la modification ; Propriétés</p>
<ol>
<li>Pendant la modification (d'un paragraphe, d'une ligne ou d'un nouveau texte), sélectionnez des mots.</li>
<li>Cliquez sur un bouton au-dessus de la zone. Cliquez de nouveau dessus pour retirer le style.</li>
</ol>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Touches</th><th>Commande</th></tr>
<tr><td>Ctrl+B</td><td><b>Gras</b></td></tr>
<tr><td>Ctrl+I</td><td><b>Italique</b></td></tr>
<tr><td>Ctrl+U</td><td><b>Souligné</b></td></tr>
<tr><td>Ctrl+]</td><td><b>Texte plus grand</b>, un point à la fois</td></tr>
<tr><td>Ctrl+[</td><td><b>Texte plus petit</b>, un point à la fois</td></tr>
</table>
<p>Les autres boutons :</p>
<ul>
<li><b>Barré</b>.</li>
<li><b>Couleur du texte</b>.</li>
<li><b>Arrière-plan du texte</b> (ab) : les mots surlignés dans la page elle-même (voir
<a href="#kinds">Annotation ou contenu de la page</a>).</li>
</ul>
<p>Une ligne contenant des mots plus grands descend autant que nécessaire, pour qu'ils n'empiètent pas sur la ligne du dessus.
Un style que possèdent tous les mots sélectionnés s'affiche enfoncé. Quand rien n'est sélectionné, un bouton définit le style
de ce que vous saisissez ensuite. Le texte saisi à côté d'un mot prend le style de ce mot ; le texte saisi dans une zone
vide prend le style principal du paragraphe.</p>
<p>Propriétés fait de même pendant que la zone est ouverte : ses options <b>Gras</b>, <b>Italique</b>,
<b>Souligner</b>, <b>Barré</b>, <b>Taille de police</b>, <b>Couleur du texte</b> et <b>Arrière-plan du
texte</b> (et, pour un nouveau texte, <b>Police</b>) modifient les mots sélectionnés, qui restent sélectionnés, ou
tout le texte de la zone si rien n'est sélectionné. Propriétés affiche le style des mots
sélectionnés. Elles ne modifient pas les réglages de l'outil pour le texte suivant.</p>
<h3 id="edittext-bold">Polices grasses et italiques</h3>
<p>Le gras et l'italique conservent la police de la ligne :</p>
<ul>
<li>Le vrai gras ou italique de la même famille est utilisé s'il est incorporé dans le PDF ou installé sur
cet ordinateur (Arial Bold pour Arial, Times New Roman Italic pour Times New Roman...).</li>
<li>Si ni l'un ni l'autre ne l'a, la même police est dessinée plus épaisse (gras) ou inclinée (italique), comme le fait Word
pour une police sans gras ni italique.</li>
<li>Seuls les caractères que la police ne peut pas écrire du tout passent à une autre police, un mot à la fois.</li>
</ul>
<p class="tip">Retirer le gras d'un mot écrit dans une police grasse nécessite le style normal de cette police
(incorporé ou installé) ; sans lui, le mot reste en gras.</p>
<h3 id="edittext-underline">Traits de soulignement et de barré</h3>
<p>Les soulignements et les traits de barré sont dessinés dans la page, dans la couleur des mots, un trait par
ligne de texte. Ils se déplacent et reviennent à la ligne avec leurs mots quand le paragraphe est de nouveau modifié.</p>
<p>Un trait fin dessiné juste sous (ou à travers) une suite de mots et aussi long qu'eux, comme l'export PDF de Word
écrit les soulignements, est lu comme leur soulignement. Un trait plus long, une bordure de tableau ou le filet d'un
cartouche reste où il est.</p>
<h3 id="edittext-7">Ce qui compte comme un paragraphe</h3>
<p>Des lignes d'une même taille, les unes sous les autres avec un interligne régulier, alignées d'un côté (ou
centrées), qui reviennent à la ligne comme du texte courant.</p>
<ul>
<li>Un paragraphe se termine à sa dernière ligne courte : les étapes numérotées et les paragraphes sans espace
entre eux sont donc chacun un paragraphe distinct.</li>
<li>Une ligne commençant par un numéro ou une puce (« 2. », « (b) », « 1.Tourner », une puce symbole) commence un
nouveau paragraphe.</li>
</ul>
<p>Tout le reste se modifie une ligne à la fois :</p>
<ul>
<li>les lignes isolées ;</li>
<li>les étiquettes de dessin, les cartouches et le texte des cotes ;</li>
<li>les cellules de tableaux et de nomenclatures ;</li>
<li>une colonne à côté d'une autre colonne ;</li>
<li>un titre (sa taille diffère de celle du texte en dessous) ;</li>
<li>les éléments de liste, chacun séparément (y compris une liste d'éléments d'une ligne dont les puces sont dessinées, où
chaque ligne est une phrase à part entière) ;</li>
<li>le texte numérisé et le texte orienté de côté, et les pages pivotées.</li>
</ul>
<h3 id="edittext-8">Modifier une seule ligne</h3>
<ol>
<li><b>Alt+double-clic</b> sur une ligne pour ne modifier que cette ligne, même à l'intérieur d'un paragraphe. Le curseur
se place à l'endroit du clic, et la ligne reçoit un contour en pointillés avec des poignées, comme un objet
sélectionné.</li>
<li>Saisissez la modification. Maj+Entrée commence une nouvelle ligne.</li>
<li>Appuyez sur Entrée (ou cliquez ailleurs) pour terminer, ou sur Échap pour annuler.</li>
</ol>
<ul>
<li>Faites glisser le contour pour déplacer le texte ; faites glisser une poignée pour changer la largeur de renvoi à la ligne (les
lettres gardent leur taille).</li>
<li>L'enregistrement, la fermeture du document, Annuler ou un changement de page terminent aussi une modification en cours : le texte
saisi n'est jamais perdu.</li>
<li>Le texte orienté de côté (pivoté sur la page, ou sur une page pivotée) s'ouvre dans une zone droite au-dessus du
milieu de la ligne pour faciliter la saisie, avec le curseur à l'endroit cliqué le long de la ligne ; le
texte reste pivoté sur la page quand vous terminez.</li>
<li>Les surlignages, soulignements, barrés, commentaires et notes autocollantes de cette ligne se déplacent avec elle.</li>
<li>Les mots que la page dessine de façon invisible (les mots d'une couche OCR dans une ligne, un mot masqué) restent invisibles
quand leur ligne ou leur paragraphe est modifié, déplacé, changé par <b>Édition &gt; Remplacer le texte...</b> ou
déplacé avec un dessin ; la zone les affiche en pâle. Les mots transparents conservent leur opacité.</li>
</ul>
<p><b>Appuyez sur du texte et faites glisser</b> pour le déplacer sans l'ouvrir : son paragraphe se déplace, tel qu'un clic
le sélectionne, et son texte et sa police restent inchangés, ainsi que le style et le soulignement de chaque mot.</p>
<p class="tip">Une ligne d'une page qui comporte encore des marques de caviardage non appliquées ne peut pas être modifiée tant que vous
ne les avez pas appliquées ou supprimées.</p>
<h3 id="edittext-characters">Quelle police est utilisée</h3>
<p>Pour le texte que vous saisissez ou modifiez :</p>
<ul>
<li>La police d'origine est utilisée si elle est incorporée ou installée et contient tous les caractères que vous avez
saisis.</li>
<li>Sinon, la police standard la plus proche ou, pour les caractères qu'elles ne peuvent pas écrire (grec tel que
&Omega; &Delta;, symboles, chinois et autres écritures), une police Unicode intégrée.</li>
<li>Si aucune police ne contient un symbole que vous avez saisi ou qui provient du PDF (signe moins, signe diamètre, espace
étroite invisible...), une police installée plus complète comme Segoe UI est essayée, puis un caractère ressemblant
est utilisé (- pour le signe moins, &Oslash; pour le signe diamètre, une espace normale pour une espace
invisible).</li>
<li>Les cases à cocher et les puces Wingdings d'un document Word restent ce qu'elles sont : écrites en Wingdings
si cette police est installée, sinon sous la forme du même symbole dans une autre police (&#10065; pour sa case), jamais sous la forme de la
lettre sous laquelle Word les enregistre (un « q »).</li>
<li>Les caractères qui ne peuvent pas être écrits du tout, comme les emoji, sont signalés dans un message, et rien n'est
modifié.</li>
</ul>
<p>Seules les lettres utilisées sont enregistrées : les fichiers restent légers. La barre d'état indique quelle police a été
utilisée.</p>
<h3 id="edittext-12">Arabe, persan, ourdou et hébreu</h3>
<p>Le texte écrit de droite à gauche se modifie, se déplace et s'ajoute comme n'importe quel autre texte : les lettres sont
liées comme la langue les lie, et chaque paragraphe prend son sens d'écriture de sa première lettre
qui en a un.</p>
<ul>
<li>Un paragraphe en persan se lit de droite à gauche et s'aligne à droite. Pendant la saisie, la zone
s'agrandit vers la gauche : l'extrémité droite de la ligne reste en place, comme elle le sera sur la page.</li>
<li>Un paragraphe en anglais contenant quelques mots arabes se lit de gauche à droite, les mots arabes dans leur
propre ordre.</li>
</ul>
<p>Pour inverser le sens d'un paragraphe, faites un clic droit dedans pendant la modification et cochez ou décochez
<b>De droite à gauche</b> (le menu ne l'affiche que pour du texte contenant de telles lettres).</p>
<p>Ce texte se copie et est trouvé par Rechercher tel que vous l'avez saisi.</p>
<h3 id="edittext-13">Pages numérisées</h3>
<p>Une page numérisée est une image du papier recouverte du texte reconnu, issu de l'OCR de votre scanner
ou de <b>Outils &gt; Reconnaître le texte (OCR)...</b>. Modifier le texte, Rechercher et remplacer et le déplacement d'une ligne modifient
aussi l'image :</p>
<ul>
<li>Les anciens mots sont recouverts de la couleur du papier.</li>
<li>Le nouveau texte est écrit de façon à correspondre à la numérisation. KanzonasPDF dessine les anciens mots dans chaque police
standard et dans les polices installées courantes (Arial, Calibri, Times New Roman, Courier New et d'autres),
en normal, gras et italique, les compare aux lettres numérisées et utilise la plus proche, à la
taille et sur la ligne de base qui conviennent, dans la couleur d'encre de la numérisation (gris, bleu...).</li>
<li>Les lettres étroites ou larges, comme les capitales condensées d'un tampon dateur, sont écrites dans la police
à leur propre hauteur, rétrécies ou élargies pour que la nouvelle ligne soit aussi longue que l'ancienne. L'éditeur affiche
lui aussi le texte rétréci, et la barre d'état indique la largeur (« Adapté à la numérisation : Helvetica Bold,
19 pt, largeur 66%... »).</li>
<li>L'éditeur s'ouvre dans cette police et cette taille, et la barre d'état indique ce qui a été reconnu (« Adapté à la
numérisation : Helvetica Bold, 11 pt »). Une police ou une taille choisie dans Propriétés reste prioritaire.</li>
<li>Les lignes de formulaire sous le texte et le texte des lignes au-dessus et en dessous restent inchangés. Une
case à cocher par laquelle commence le texte de la numérisation reste dans l'image tant que le nouveau texte commence toujours
par elle.</li>
</ul>
<p>La nouvelle ligne est du vrai texte : la recherche, la copie et Modifier le texte fonctionnent dessus, et la modifier de nouveau conserve
sa police.</p>
<p class="tip">La police numérisée ne peut pas être identifiée à partir d'une image : le résultat est donc la police disponible
la plus proche. Si le texte reconnu ne correspond pas aux lettres (l'OCR les a mal lues),
Helvetica est utilisée à la taille des lettres, et la barre d'état l'indique.</p>


<h2 id="measure">Mesure</h2>
<p class="intro">Mesurez des longueurs, des surfaces, des angles et des volumes à l'échelle du dessin, comptez des symboles,
nommez des espaces et totalisez le métré dans un récapitulatif ou un classeur Excel.</p>
<h3 id="measure-scale">Définir l'échelle</h3>
<p class="where">Mesure &gt; Définir l'échelle... ; Mesure &gt; Étalonner le mètre ruban ; cliquez sur l'échelle dans
onglet Mesure &gt; Échelle de la page, ou dans la barre d'état</p>
<p>Définissez d'abord l'échelle du dessin, de l'une de ces deux façons :</p>
<ul>
<li><b>Mesure &gt; Définir l'échelle...</b> : choisissez une échelle prédéfinie, comme 1/4" = 1'-0" ou 1:100.</li>
<li><b>Mesure &gt; Étalonner le mètre ruban</b> (Étalonner sur le ruban) : faites glisser le long d'une
dimension connue et saisissez sa longueur réelle.</li>
</ul>
<p>KanzonasPDF lit les indications d'échelle écrites sur la feuille (SCALE: 1/4" = 1'-0", 1" = 20', 1:50,
NTS, dans le cartouche ou sous les titres de détail). Définir l'échelle les propose sous <b>Échelle indiquée sur la
feuille</b>, sélectionnée pour vous lorsque le cartouche en indique une, et la barre d'état signale ce que la feuille
indique tant qu'aucune échelle n'est définie.</p>
<p>L'échelle d'une page la suit : les copies faites avec Dupliquer les pages, Copier les pages et Coller, Extraire des
pages, Insérer des pages depuis un fichier et Combiner des fichiers la conservent.</p>
<h3 id="measure-page-scale">L'échelle de la page</h3>
<p class="where">onglet Mesure &gt; Échelle de la page ; à droite de la barre d'état</p>
<p>L'échelle de la page en cours est toujours visible : en grands caractères sous « Définir l'échelle » dans le groupe
<b>Échelle de la page</b> de l'onglet Mesure (1/4" = 1'-0", 1:100...), et en gras à droite de la barre
d'état. Cliquez sur l'une ou l'autre pour ouvrir Définir l'échelle. Toutes deux suivent la page où vous vous trouvez et changent dès qu'une
échelle est définie, étalonnée ou annulée.</p>
<p>Une page sans échelle y affiche en rouge <b>Échelle non définie</b>, et ses mesures sont en dimensions
papier (pouces sur la feuille). La première mesure sur une telle page (une fois par page) affiche aussi un
bandeau au-dessus de la page qui le signale, avec un bouton <b>Définir l'échelle...</b> ; il disparaît lorsque la page
reçoit une échelle, ou avec son bouton de fermeture.</p>
<p class="tip">Comptage et Angle ne dépendent pas de l'échelle et n'affichent pas le bandeau.</p>
<h3 id="measure-2">Afficher la barre d'échelle</h3>
<p class="where">Affichage &gt; Afficher la barre d'échelle ; Mesure &gt; Afficher la barre d'échelle ; la petite icône à côté de « Définir
l'échelle » dans onglet Mesure &gt; Échelle de la page ; Préférences &gt; Pages et affichage</p>
<p>Dessine une échelle graphique en bas à gauche de chaque page qui a une échelle : des segments alternativement noirs
et blancs avec des valeurs rondes dans les unités du dessin (0 5' 10' 15' 20' pour les pieds et pouces,
0 1 2 3 4 m pour les mètres ; les millimètres passent en mètres pour les grandes longueurs).</p>
<ul>
<li>Elle choisit une longueur adaptée au zoom, et garde donc une taille utile quand vous zoomez ou dézoomez.</li>
<li>Elle repose sur son propre fond, et reste donc lisible sur les dessins clairs comme sombres (sombre en mode
nuit).</li>
<li>Elle n'apparaît qu'à l'écran : elle n'est jamais imprimée, exportée ni enregistrée dans le fichier.</li>
</ul>
<p>Votre choix est mémorisé.</p>
<h3 id="measure-3">Lire les échelles des cartouches</h3>
<p class="where">Mesure &gt; Lire les échelles des cartouches ; onglet Mesure &gt; Échelle &amp; accrochage</p>
<p>Pour tout un jeu de plans d'un coup : chaque page reçoit l'échelle qu'indique son propre cartouche. Les pages marquées
hors échelle ou sans indication restent telles quelles et sont listées.</p>
<p class="tip">Faites confiance, mais vérifiez : une feuille imprimée en taille réduite (un 24x36 sur du papier 11x17) indique
toujours son échelle d'origine, et rien sur la page ne le révèle. Mesurez une cote connue après avoir lu
les échelles, et utilisez Étalonner le mètre ruban si elle est fausse.</p>
<h3 id="measure-4">Longueur</h3>
<p class="shortcut">Maj+M</p>
<p class="where">menu Mesure ; onglet Mesure &gt; Mesure ; Outils &gt; Mesure</p>
<p>Les principaux outils de mesure :</p>
<ul>
<li><b>Mesure &gt; Longueur</b> (Maj+M) : faites glisser d'un point à l'autre.</li>
<li><b>Mesure &gt; Polylongueur</b> : cliquez sur des points le long d'un tracé, puis double-cliquez ou appuyez sur
Entrée.</li>
<li><b>Mesure &gt; Surface</b> (Maj+A), avec son périmètre : cliquez sur les angles, puis double-cliquez
ou appuyez sur Entrée.</li>
<li><b>Mesure &gt; Comptage</b> (Maj+C) : cliquez sur chaque élément, par groupes nommés (voir
<a href="#measure-7">Comptage</a>).</li>
</ul>
<p>Les valeurs se mettent à jour lorsque vous modifiez l'annotation ou changez l'échelle.</p>
<h3 id="measure-5">Surface de mur à partir d'une longueur</h3>
<p class="where">Propriétés &gt; Hauteur, pour une Longueur ou une Polylongueur</p>
<ol>
<li>Choisissez Longueur ou Polylongueur (pour les longueurs suivantes), ou sélectionnez une longueur.</li>
<li>Définissez sa <b>Hauteur</b> dans Propriétés, dans l'unité d'échelle de la page (en pieds lorsque l'échelle est en pieds
et pouces). Elle vaut « aucun » au départ.</li>
</ol>
<p>Avec une hauteur, la mesure affiche aussi la surface de mur (longueur &times; hauteur : « Surface de mur
120.00 sq ft »), pour les plaques de plâtre, la peinture, l'isolation ou la maçonnerie. Le Récapitulatif des mesures et le métré
Excel l'indiquent comme une <b>Surface de mur</b> distincte à côté de la longueur.</p>
<h3 id="measure-6">Descentes et montées sur les parcours</h3>
<p class="where">Clic droit sur une Polylongueur sélectionnée près de l'un de ses points</p>
<p>Pour les conduits, les câbles et les tuyaux, une Polylongueur peut compter les parcours verticaux que le plan ne montre pas.</p>
<ol>
<li>Sélectionnez la Polylongueur.</li>
<li>Cliquez avec le bouton droit près de l'un de ses points et choisissez <b>Ajouter une descente ou une montée...</b>.</li>
<li>Saisissez la longueur verticale (12'-6", ou un nombre dans l'unité de la page).</li>
</ol>
<p>Chacune est indiquée à son point (« Descente 10.00 ft »), et la mesure affiche son total avec elles
(« 27.00 ft, dont 2 descentes, 12.00 ft »). Le Récapitulatif des mesures, le métré Excel et les légendes
comptent le total.</p>
<ul>
<li>Cliquez de nouveau avec le bouton droit près du point pour <b>Modifier cette descente...</b> ou <b>Supprimer cette
descente</b>.</li>
<li>Elles restent à leurs points lorsque le parcours est déplacé, copié ou pivoté.</li>
<li>Définir par défaut ne les transmet pas aux Polylongueurs suivantes.</li>
</ul>
<h3 id="measure-7">Comptage</h3>
<p class="shortcut">Maj+C</p>
<p class="where">Mesure &gt; Comptage ; onglet Mesure &gt; Mesure ; Outils &gt; Mesure</p>
<ol>
<li>Choisissez <b>Mesure &gt; Comptage</b>.</li>
<li>Configurez-le dans Propriétés (ci-dessous).</li>
<li>Cliquez sur chaque élément. Chaque clic place un marqueur portant le numéro suivant de son groupe.</li>
</ol>
<p>Lorsque l'outil Comptage est choisi, Propriétés contient :</p>
<ul>
<li><b>Groupe</b> : choisissez l'un des groupes du document ou saisissez un nom, comme Détecteurs de fumée. Les
marqueurs d'un groupe sont numérotés ensemble et totalisés ensemble dans le Récapitulatif des mesures et les
légendes.</li>
<li><b>Nouveau comptage</b> : le groupe suivant, Comptage 2 et au-delà, dont le premier marqueur porte le numéro 1, dans une couleur qu'aucun groupe
du document n'a encore ; modifiez-la si vous le souhaitez.</li>
<li><b>Garder les numéros dans l'ordre</b>, activé sauf si vous le désactivez : supprimer un marqueur, ou le déplacer
vers un autre groupe, renumérote le reste de son groupe 1, 2, 3..., sur toutes les pages, en une seule étape d'annulation.
Désactivé, le trou reste et le marqueur suivant prend le numéro qui suit le plus élevé.</li>
<li><b>Calque</b> : le calque où vont les marqueurs : Selon l'onglet Calques, Aucun calque, l'un des
calques du document, ou Nouveau calque...</li>
</ul>
<p>Choisir un groupe que le document possède déjà donne aux marqueurs suivants le calque, la couleur, la taille du texte et
l'opacité de ses marqueurs, de sorte qu'une liste que vous reprenez garde le même aspect. Les marqueurs que vous placez ne sont pas
sélectionnés, si bien que Propriétés continue d'afficher tout cela pendant que vous cliquez.</p>
<h3 id="measure-renumber">Modifier et renuméroter les marqueurs de comptage</h3>
<p>Propriétés affiche aussi le groupe et le numéro du marqueur suivant. Lorsque les numéros du groupe ont des trous ou
des doublons (un marqueur supprimé avec Garder les numéros dans l'ordre désactivé ou dans une autre visionneuse PDF, un numéro
saisi deux fois, un fichier antérieur à 1.15.9), il indique lesquels (« Numéros de Comptage 1 manquants : 4, 9 ; utilisés
plusieurs fois : 3 »), avec <b>Renuméroter</b> à côté pour renuméroter le groupe 1, 2, 3... (Ctrl+Z
annule).</p>
<p>Pour modifier un marqueur, cliquez dessus avec l'outil Sélection. Modifiez ensuite :</p>
<ul>
<li>son Groupe (il prend le numéro suivant du nouveau groupe) ;</li>
<li>son <b>Numéro</b> (avec Garder les numéros dans l'ordre activé, les autres marqueurs de son groupe montent ou descendent
pour lui faire de la place) ;</li>
<li>son Calque, sa couleur et sa taille.</li>
</ul>
<p>Clic droit sur un marqueur &gt; <b>Renuméroter le groupe</b> renumérote son groupe 1, 2, 3... sans
trous.</p>
<p>Un marqueur de comptage copié avec Dupliquer (Ctrl+D) ou par copier-coller prend le numéro suivant de son
groupe, de même que les marqueurs des pages copiées avec Dupliquer les pages, ou avec Copier les pages et Coller les pages
après la sélection. Les pages coupées avec Couper les pages puis recollées gardent leurs numéros, de même que les pages
d'un autre document dont celui-ci n'a pas les groupes.</p>
<p>Un marqueur sélectionné affiche un cadre en tirets autour de lui et de son numéro (tirets bleus sur fond blanc, pour qu'il
soit visible aussi sur un marqueur bleu).</p>
<h3 id="measure-8">Trouver similaires</h3>
<p class="where">Mesure &gt; Trouver similaires ; onglet Mesure &gt; Plus</p>
<p>Compte un symbole à votre place, comme VisualSearch de Bluebeam.</p>
<ol>
<li>Choisissez <b>Mesure &gt; Trouver similaires</b>.</li>
<li>Tracez un cadre au plus près d'un symbole (un luminaire, une prise, une tête de sprinkler).</li>
<li>Choisissez où chercher (<b>Cette page</b>, ou toutes les pages : <b>Les 12 pages</b> dans un document de 12
pages), le groupe de comptage pour <b>Compter comme</b> (un nouveau est proposé, ou choisissez-en un du document),
la <b>Sensibilité</b> (de 50 à 99 %, 80 % au départ ; plus basse, elle trouve davantage, y compris des symboles différents)
et s'il faut le trouver <b>Également tourné d'un quart, d'un demi ou de trois quarts de tour</b>.</li>
<li>Cliquez sur <b>Rechercher</b>.</li>
</ol>
<p>KanzonasPDF examine chaque page telle qu'elle est dessinée, sans ses annotations, une page à la fois. Une fenêtre indique
où il en est, et <b>Arrêter</b> l'interrompt : rien n'est alors placé. Il place un marqueur de comptage sur chaque
correspondance, numéroté à la suite du numéro le plus élevé du groupe, en une seule étape.</p>
<ul>
<li>Un symbole qui porte déjà un marqueur du groupe n'est pas compté deux fois ; vous pouvez donc relancer la recherche avec
une autre sensibilité.</li>
<li>Cela fonctionne aussi sur les dessins numérisés ; un cadre vide ne trouve rien.</li>
<li>La recherche compare des images : un symbole dessiné à une autre taille n'est donc pas trouvé.</li>
</ul>
<p class="tip"><b>Vérifiez-les avant de les garder</b> : supprimez ceux qui ne sont pas le symbole, ou appuyez sur
Ctrl+Z pour tous les retirer.</p>
<h3 id="measure-9">Cote</h3>
<p class="shortcut">Maj+D</p>
<p class="where">Mesure &gt; Cote ; onglet Mesure &gt; Plus ; onglet CAO &gt; Mesure</p>
<p>Comme la cote de Bluebeam et la cote alignée d'AutoCAD.</p>
<ol>
<li>Choisissez <b>Mesure &gt; Cote</b>.</li>
<li>Cliquez sur les deux points à mesurer.</li>
<li>Déplacez le pointeur et cliquez à l'endroit où va la ligne de cote.</li>
</ol>
<p>En mode de souris Standard, vous pouvez aussi faire glisser du premier point au second, puis cliquer.
Échap annule.</p>
<p>Elle dessine deux lignes d'attache depuis les points, une ligne de cote avec des pointes de flèche entre elles et
la longueur au-dessus de la ligne, à l'échelle et dans l'unité de la page, comme les mesure Longueur. Le texte se lit
à l'endroit sur les pages pivotées aussi.</p>
<ul>
<li>Faites glisser ses poignées pour la modifier : les deux points mesurés (mesurés à nouveau) ou la poignée au milieu
de la ligne de cote (plus près ou plus loin des points).</li>
<li>La couleur et l'épaisseur du trait, la <b>Pointe de flèche</b> (fermée, ouverte, barre oblique, point ou aucun) et la taille du texte se trouvent dans
Propriétés.</li>
</ul>
<p>C'est une ligne de cote PDF standard : les autres visionneuses PDF l'affichent donc aussi.</p>
<h3 id="measure-more">Angle, Rayon, Périmètre et Volume</h3>
<p class="where">menu Mesure ; onglet Mesure &gt; Plus ; Outils &gt; Mesure</p>
<ul>
<li><b>Mesure &gt; Angle</b> : cliquez sur une extrémité, le sommet, puis l'autre extrémité ; il affiche l'angle
en degrés.</li>
<li><b>Mesure &gt; Rayon</b> : faites glisser du centre d'un cercle vers son bord ; il dessine le cercle
et affiche le rayon (R) et le diamètre (&Oslash;).</li>
<li><b>Mesure &gt; Périmètre</b> : cliquez sur les angles, puis double-cliquez ou appuyez sur Entrée ; il affiche
la longueur du contour.</li>
<li><b>Mesure &gt; Volume</b> : cliquez sur les angles de la surface, puis double-cliquez ou appuyez sur Entrée ; il
affiche surface &times; profondeur. Définissez la <b>Profondeur</b> dans le panneau Propriétés, dans l'unité d'échelle de la page
(en pieds lorsque l'échelle est en pieds et pouces) ; la modifier met à jour la mesure sélectionnée.</li>
</ul>
<h3 id="measure-11">Découpe</h3>
<p class="where">Mesure &gt; Découpe ; onglet Mesure &gt; Plus ; clic droit sur une Surface ou un Volume sélectionné
&gt; Ajouter une découpe</p>
<p>Retire une ouverture d'une Surface ou d'un Volume, comme une cage d'escalier d'un plancher, des fenêtres et des portes
d'un mur, ou un poteau d'une dalle.</p>
<ol>
<li>Sélectionnez la Surface ou le Volume.</li>
<li>Choisissez <b>Mesure &gt; Découpe</b>, ou clic droit sur la mesure &gt; <b>Ajouter une découpe</b>.</li>
<li>Cliquez sur les angles de l'ouverture, puis double-cliquez ou appuyez sur Entrée. Dessinez-en autant qu'il le faut ; chacune
s'ajoute à cette mesure.</li>
</ol>
<p>Si rien n'est sélectionné, une découpe s'ajoute à la Surface ou au Volume dans lequel elle est dessinée.</p>
<p>La mesure affiche alors sa surface <b>nette</b> (ou son volume net), avec une ligne indiquant ce qui a été
retiré de quoi (« 2 découpes sur 1,200 sq ft »), et le Récapitulatif des mesures et les légendes totalisent
les valeurs nettes.</p>
<ul>
<li>Les découpes qui se chevauchent ou qui dépassent le bord de la mesure ne sont retirées qu'une fois, et
uniquement là où elles la recouvrent.</li>
<li>Un contour qui se croise lui-même (un angle glissé par-dessus un autre côté) mesure tout ce qu'il
remplit.</li>
<li>Une découpe fait partie de sa mesure : elle se déplace, se copie, se retourne, s'annule et s'enregistre avec elle, et
le remplissage de la mesure la laisse vide.</li>
<li>Pour en rétablir une, clic droit à l'intérieur &gt; <b>Supprimer cette découpe</b>, ou <b>Supprimer toutes les
découpes</b>.</li>
</ul>
<p>Les autres visionneuses PDF affichent la mesure avec ses ouvertures et sa valeur nette dans son commentaire (une visionneuse
qui redessine entièrement les annotations l'affiche sans elles).</p>
<h3 id="measure-12">Récapitulatif des mesures</h3>
<p class="where">Mesure &gt; Récapitulatif des mesures... ; onglet Mesure &gt; Échelle &amp; accrochage</p>
<p>Totalise tout : chaque type de mesure et chaque groupe de comptage, avec les pages où ils figurent, leur
nombre et le total (surfaces et volumes nets de leurs découpes).</p>
<ul>
<li><b>Exporter en CSV...</b> enregistre ce tableau.</li>
<li><b>Exporter vers Excel...</b> enregistre tout le métré dans un classeur Excel (.xlsx), point de départ d'un
devis quantitatif.</li>
</ul>
<p>Le classeur comporte quatre feuilles de calcul :</p>
<ul>
<li><b>Résumé</b> : le même tableau.</li>
<li><b>Par feuille</b> : chaque page, nommée par son étiquette de page lorsqu'elle en a une, avec ses mesures par
type et par groupe de comptage, leurs quantités et unités, et un sous-total par unité.</li>
<li><b>Par espace</b> : la même chose pour chaque Espace, sur l'ensemble des feuilles, et ce qui n'est dans aucun espace.</li>
<li><b>Éléments</b> : chaque mesure sur sa propre ligne (feuille, espace, type, groupe, objet, quantité
et unité), avec les filtres activés, pour un tableau croisé dynamique ou votre propre devis quantitatif.</li>
</ul>
<p>Les sous-totaux sont des formules : une quantité que vous modifiez dans Excel les modifie donc. Les noms issus du PDF
(espaces, groupes, objets) sont écrits en texte brut, jamais sous forme de formules.</p>
<h3 id="measure-13">Une quantité par unité comptée, et les pertes</h3>
<p class="where">Propriétés &gt; Quantités et pertes..., avec l'outil Comptage choisi ou un marqueur
sélectionné</p>
<ol>
<li>Choisissez l'outil Comptage, ou sélectionnez un marqueur.</li>
<li>Cliquez sur <b>Quantités et pertes...</b> dans Propriétés.</li>
<li>Indiquez ce que représente chaque élément compté de son groupe : chaque article avec sa quantité par unité comptée et
son unité (chaque luminaire = 2 Boîte u + 1 Câble u).</li>
<li>Définissez un pourcentage de <b>Pertes / supplément</b> pour le groupe.</li>
</ol>
<p>Les Longueurs, Polylongueurs, Surfaces, Périmètres et Volumes ont leur propre <b>Pertes / supplément</b> dans
Propriétés.</p>
<p>Le Récapitulatif des mesures et le métré Excel affichent alors les comptages, une ligne par article avec sa
quantité résultante (8 Boîte u pour 4 luminaires), et une colonne <b>Avec pertes</b> où les pertes sont ajoutées.
La configuration d'un groupe est conservée dans le PDF, et Ctrl+Z annule une modification de celle-ci.</p>
<h3 id="measure-14">Pente pour les surfaces de toiture</h3>
<p class="where">Propriétés &gt; Pente, pour une Surface</p>
<ol>
<li>Sélectionnez la Surface.</li>
<li>Dans Propriétés, saisissez la pente du toit dans <b>Pente</b>, en hauteur sur longueur (6:12, 6/12) ou en
degrés (30&deg;), et appuyez sur Entrée.</li>
</ol>
<p>La surface qu'elle affiche, additionne et exporte est alors la surface inclinée, calculée à partir de sa surface en plan (nette
de ses découpes). L'étiquette indique les deux (« Surface inclinée 1,341.64 sq ft », « En plan 1,200.00 sq ft à
6:12 »).</p>
<p>Videz le champ pour une surface plane.</p>
<h3 id="measure-15">Espace</h3>
<p class="where">Mesure &gt; Espace ; onglet Mesure &gt; Plus ; onglet CAO &gt; Mesure</p>
<p>Une zone nommée d'une feuille (une pièce, une zone, un niveau), comme les Spaces de Bluebeam.</p>
<ol>
<li>Choisissez <b>Mesure &gt; Espace</b>.</li>
<li>Cliquez sur chaque angle, puis double-cliquez ou appuyez sur Entrée.</li>
<li>Saisissez son nom (Espace 1, Espace 2... est proposé).</li>
</ol>
<p>C'est un polygone bleu transparent dont le nom est écrit à l'intérieur à l'écran. La couleur, le contour et
la transparence se trouvent dans Propriétés, et ses poignées déplacent ses angles comme celles d'un polygone.</p>
<ul>
<li>Cliquez sur son contour pour le sélectionner : un clic à l'intérieur dessine ou sélectionne ce qui se trouve dans la pièce.</li>
<li>Pour le renommer, clic droit dessus &gt; <b>Renommer l'espace...</b>.</li>
<li>Toute annotation dont le milieu se trouve dans un espace fait partie de cet espace (du plus petit là où des espaces
se chevauchent). Déplacez une annotation vers l'intérieur ou l'extérieur et son espace suit.</li>
<li>La liste des annotations l'indique dans sa colonne <b>Espace</b> et, lorsque le document a des espaces, propose une
liste pour afficher les annotations d'un espace (avec Type réglé sur Comptage, son comptage s'affiche en haut, sous la forme « 12 sur
40 »).</li>
</ul>
<p>Les autres logiciels PDF affichent un espace comme un polygone avec son nom pour commentaire.</p>
<h2 id="pages">Pages</h2>
<p class="intro">Faites pivoter, rognez, agrandissez, déplacez, ajoutez, remplacez et supprimez des
pages, combinez des fichiers en un seul PDF, et travaillez avec les calques et les liens entre
feuilles.</p>
<h3 id="pages-0">Faire pivoter la page vers la gauche / Faire pivoter la page vers la droite</h3>
<p class="shortcut">Ctrl+Maj+Moins / Ctrl+Maj+Plus</p>
<p class="where">Menu Pages ; onglet Pages &gt; Faire pivoter</p>
<p><b>Pages &gt; Faire pivoter la page vers la gauche</b> fait pivoter la page active d'un quart de
tour dans le sens antihoraire, et
<b>Pages &gt; Faire pivoter la page vers la droite</b> d'un quart de tour dans le sens horaire.</p>
<h3 id="pages-1">Rogner les pages</h3>
<p class="where">Pages &gt; Rogner les pages ; onglet Pages &gt; Rogner ; onglet Imprimer &gt; Rogner ; Outils &gt; Outils de
page &gt; Rogner les pages</p>
<ol>
<li>Choisissez <b>Pages &gt; Rogner les pages</b>.</li>
<li>Tracez un cadre autour de ce qu'il faut conserver. Il s'accroche comme les formes : avec <b>Accrocher à la page</b> activé, aux
coins et aux bords de la page.</li>
<li>Choisissez <b>Cette page</b> ou <b>Toutes les pages</b>. Sur les autres pages, le même cadre est mesuré depuis leur
coin supérieur gauche.</li>
</ol>
<p>Seule la zone visible change ; rien n'est supprimé. Les annotations restent où elles sont sur la page, même
lorsqu'elles sont modifiées ensuite.</p>
<p><b>Pages &gt; Supprimer le rognage...</b> (également dans les onglets Pages et Imprimer) réaffiche la page entière,
sur cette page ou sur toutes les pages. Ctrl+Z annule l'une ou l'autre opération.</p>
<h3 id="pages-2">Ajouter de l'espace autour de la page...</h3>
<p class="where">Pages &gt; Ajouter de l'espace autour de la page... ; onglet Pages &gt; Rogner &gt; Agrandir</p>
<ol>
<li>Choisissez <b>Pages &gt; Ajouter de l'espace autour de la page...</b>.</li>
<li>Saisissez l'espace à ajouter à <b>Gauche</b>, en <b>Haut</b>, à <b>Droite</b> et en <b>Bas</b>, en
pouces, en millimètres ou en points. Les côtés sont ceux de la page telle qu'elle est affichée.</li>
<li>Choisissez les pages : la page active, toutes, ou une liste comme 1-3, 5.</li>
</ol>
<p>La page s'agrandit sur les côtés choisis. Le dessin, les annotations, les liens et les champs de formulaire restent
exactement où ils sont sur la page ; le nouvel espace est de la page blanche.</p>
<p>C'est une vraie partie de la page : ce que vous y placez (des commentaires, ou d'autres feuilles collées avec Capturer une zone pour
former un plan combiné) s'affiche dans tous les logiciels PDF et s'imprime.</p>
<p>Ctrl+Z l'annule ; <b>Rogner les pages</b> retire à nouveau l'espace. Une page peut mesurer au plus 200 pouces
de côté (la limite du format PDF).</p>
<h3 id="page-size">Format de page...</h3>
<p class="where">Pages &gt; Format de page... ; onglet Pages &gt; Rogner &gt; Format</p>
<ol>
<li>Choisissez <b>Pages &gt; Format de page...</b>.</li>
<li>Choisissez un format de papier et une orientation, ou saisissez la <b>Largeur</b> et la <b>Hauteur</b> (en pouces,
en millimètres ou en points). Les valeurs de départ sont celles de la page active.</li>
<li>Dans <b>Ancrer le dessin</b>, choisissez où le dessin reste : <b>Centre</b>, un coin ou un
côté.</li>
<li>Choisissez les pages : la page active, toutes, ou une liste comme 1-3, 5.</li>
</ol>
<p>Rien n'est mis à l'échelle : le dessin, le texte, les images et les annotations gardent leur taille et restent ensemble.
Une page plus grande reçoit de l'espace vide autour d'eux, comme avec Ajouter de l'espace autour de la page ; une page plus petite masque
ce qui dépasse, comme Rogner les pages (<b>Pages &gt; Supprimer le rognage...</b> le réaffiche).
Ce qui est masqué reste dans le fichier : pour le supprimer définitivement, utilisez <b>Caviarder</b> et <b>Appliquer
les caviardages</b>.</p>
<p class="tip">Pour donner un autre format à une nouvelle page, insérez-la avec <b>Insérer une page vierge après
la page actuelle</b> (elle prend le format de la page active), puis utilisez Format de page sur celle-ci. Ctrl+Z annule un
changement de format.</p>
<h3 id="pages-3">Taille de la liste des pages</h3>
<p>Faites glisser le bord du panneau Pages pour l'élargir ou le rétrécir. Les miniatures grandissent et rétrécissent avec
lui, redessinées nettement à leur nouvelle taille : jusqu'à 600 pixels de large, et aussi étroites que vous le souhaitez, quand le bouton
de verrouillage indique Verrouillé / Déverrouillé.</p>
<p>Les onglets qui ne tiennent pas défilent horizontalement.</p>
<h3 id="pages-4">Verrouillage de l'ordre des pages</h3>
<p class="where">Le bouton de verrouillage au-dessus des miniatures ; Préférences &gt; Pages et affichage &gt; Verrouiller
l'ordre des pages</p>
<p>Le verrou est activé par défaut et protège l'ordre des pages. Tant qu'il est verrouillé, rien ne déplace, n'ajoute
ni ne supprime de pages, que ce soit par glisser-déposer, le menu Pages, le ruban ou un raccourci :</p>
<ul>
<li>Déplacer la page vers le haut et Déplacer la page vers le bas ;</li>
<li>Supprimer des pages, Insérer des pages et Insérer une page vierge ;</li>
<li>Couper, Coller et Dupliquer les pages.</li>
</ul>
<p>L'utilisation de l'une de ces commandes demande s'il faut d'abord déverrouiller. Copier des pages, les faire pivoter et les extraire fonctionne
même lorsque l'ordre est verrouillé.</p>
<h3 id="pages-5">Réorganiser</h3>
<p class="shortcut">Ctrl+Maj+Haut / Ctrl+Maj+Bas</p>
<p class="where">Glisser dans le panneau Pages ; Pages &gt; Déplacer la page vers le haut et Déplacer la page vers le bas ; onglet Pages,
sous la flèche du groupe Organiser</p>
<ol>
<li>Déverrouillez la liste des pages.</li>
<li>Faites glisser les miniatures. Plusieurs pages sélectionnées se déplacent ensemble.</li>
</ol>
<p>Ctrl+Z annule tout le glissement. Pour amener une page à un endroit qui n'est pas visible, maintenez-la près du haut ou du
bas de la liste, ou juste au-dessus ou au-dessous : la liste défile, d'autant plus vite que vous allez loin.</p>
<p><b>Pages &gt; Déplacer la page vers le haut</b> et <b>Pages &gt; Déplacer la page vers le bas</b> (les touches ci-dessus) déplacent la
page active d'une position.</p>
<p class="tip">Pour copier, couper, coller ou dupliquer des pages (<b>Copier les pages</b>, <b>Couper les pages</b>,
<b>Coller les pages après la sélection</b>, <b>Dupliquer les pages</b>), voir
<a href="#clipboard-8">Copier, couper et coller : Pages</a>.</p>
<h3 id="pages-6">Combiner des fichiers</h3>
<p class="where">Fichier &gt; Combiner des fichiers... ; onglet Pages &gt; Créer &gt; Combiner</p>
<ol>
<li>Choisissez <b>Fichier &gt; Combiner des fichiers...</b>. Le document ouvert figure déjà dans la liste.</li>
<li>Ajoutez les PDF avec <b>Ajouter des fichiers...</b>, ou déposez-les sur la liste depuis l'Explorateur.</li>
<li>Définissez l'ordre, de haut en bas : faites-les glisser, ou utilisez <b>Monter</b>, <b>Descendre</b> et <b>Trier
par nom</b>.</li>
<li>Cliquez sur <b>Combiner...</b> et choisissez un nom. Le PDF combiné s'ouvre.</li>
</ol>
<p>Avec <b>Ajouter un signet pour chaque fichier</b> coché, chaque fichier reçoit un signet portant son nom et
conserve ses propres signets en dessous (chacun renvoyant toujours à son emplacement sur la page, dans son propre
style).</p>
<p>Les fichiers protégés par mot de passe demandent leur mot de passe. Les fichiers d'origine ne sont pas modifiés, et le nouveau
PDF ne peut pas remplacer l'un d'eux.</p>
<p>Combiner des fichiers accepte aussi les images (JPG, PNG, TIFF, BMP, GIF, WebP) : chacune devient une page, comme dans
Créer un PDF à partir d'images (ci-dessous).</p>
<h3 id="pages-images">Créer un PDF à partir d'images...</h3>
<p class="where">Fichier &gt; Créer un PDF à partir d'images... ; onglet Pages &gt; Créer &gt; Depuis images</p>
<ol>
<li>Choisissez <b>Fichier &gt; Créer un PDF à partir d'images...</b>.</li>
<li>Choisissez les images et mettez-les dans l'ordre.</li>
<li>Cliquez sur <b>Créer...</b>.</li>
</ol>
<ul>
<li>Avec <b>Placer chaque image sur une page Lettre US</b> coché (par défaut), chaque image est ajustée sur
une page Lettre US orientée selon l'image (paysage pour les images larges) ; décochez-le pour que chaque page ait la
taille de l'image.</li>
<li>Les photos prises au téléphone sont redressées, et les photos JPEG ne sont pas recompressées (aucune perte de qualité).</li>
<li>Chaque page d'une numérisation TIFF multipage devient une page.</li>
</ul>
<p>Cochez <b>Rendre les images interrogeables (reconnaître le texte, OCR)</b>, ici et dans Combiner des fichiers, pour
des images de texte, comme des numérisations et des photos de documents prises au téléphone. À l'ouverture du PDF, le texte des
pages créées à partir d'images est reconnu, comme avec Reconnaître le texte (OCR), et le PDF est enregistré avec ce texte,
de sorte que ses mots peuvent être recherchés et sélectionnés. Les pages PDF ajoutées restent telles quelles. Le choix est
mémorisé.</p>
<h3 id="pages-8">Insérer des pages depuis un fichier</h3>
<p class="where">Pages &gt; Insérer des pages depuis un fichier... ; onglet Pages &gt; Organiser &gt; Insérer fichier</p>
<ol>
<li>Choisissez <b>Pages &gt; Insérer des pages depuis un fichier...</b>.</li>
<li>Choisissez des PDF et des images (JPG, PNG, TIFF, BMP, GIF, WebP) ; vous pouvez en sélectionner plusieurs à la fois.</li>
<li>Choisissez où ils vont : après la page active, à la fin ou au début.</li>
</ol>
<p>Ils sont insérés dans l'ordre choisi, en une seule étape d'annulation. Chaque image devient une page de la taille de la
page qui la précède, orientée selon l'image. Si rien n'est ouvert, un nouveau PDF non enregistré est créé à partir
d'eux.</p>
<h3 id="pages-9">Remplacer des pages</h3>
<p class="where">Pages &gt; Remplacer des pages... ; onglet Pages, sous la flèche à côté d'Extraire</p>
<p>Met une nouvelle révision des feuilles à la place des anciennes et conserve tout ce qui y a été ajouté, comme
Remplacer des pages d'Acrobat et le « slip sheeting » de Bluebeam.</p>
<ol>
<li>Choisissez <b>Pages &gt; Remplacer des pages...</b> et choisissez le PDF de la nouvelle révision.</li>
<li>Associez les pages <b>Par numéros de page</b> (les pages 3-5 d'ici remplacées par les pages 1-3 du nouveau fichier,
associées dans l'ordre), ou choisissez <b>Associer les feuilles par numéro de feuille</b> : les numéros de feuille sont lus dans
les cartouches des deux fichiers (comme le fait Lier les renvois aux feuilles), et chaque page d'ici est associée
à la page du nouveau fichier qui porte le même numéro.</li>
<li>Vérifiez la liste. Corrigez une association en saisissant la page du nouveau fichier sous <b>Remplacée par la
page</b>, ou videz-la pour laisser cette page telle quelle.</li>
<li>Cliquez sur <b>Remplacer</b>.</li>
</ol>
<p>Les pages d'ici sans correspondance restent inchangées, et les feuilles du nouveau fichier qui ne correspondent à aucune page sont
indiquées sous la liste, pour que vous le sachiez.</p>
<p>Seul le dessin de la page change (son contenu, ses zones de page et sa rotation). La page elle-même reste,
donc ses annotations, ses liens, ses champs de formulaire, son échelle et ses signets restent, et les signets et les liens des autres
pages y renvoient toujours.</p>
<p>Lorsqu'une nouvelle page a un autre format, choisissez ce qu'il advient des annotations :</p>
<ul>
<li><b>Les mettre à l'échelle de la nouvelle page</b> : leur texte et leurs épaisseurs de trait suivent ; étirées si ses
proportions diffèrent. Une mise à l'échelle uniforme ajuste aussi l'échelle de mesure de la page et son nom :
1/4" = 1'-0" devient 1/2" = 1'-0" sur une feuille deux fois plus grande.</li>
<li><b>Les garder au même endroit</b>, mesuré depuis le coin supérieur gauche.</li>
</ul>
<p>Les mesures sont recalculées lorsque ce qu'elles mesurent a changé (la nouvelle page apporte sa propre
échelle, ou les annotations ont été étirées ou mises à l'échelle sur une page sans échelle). Un signet vers un emplacement de
la page renvoie au même emplacement du nouveau dessin, de la même façon que les annotations sont placées.</p>
<ul>
<li>Les soulignements et le texte des liens créés avec KanzonasPDF sont redessinés sur le nouveau dessin. Un
lien placé sur des mots qui ne sont pas au même endroit sur le nouveau dessin (un renvoi de feuille qui a été déplacé)
reste où il était et est signalé, pour que vous puissiez le vérifier.</li>
<li>Les en-têtes, pieds de page, filigranes, arrière-plans et modifications de texte inscrits dans l'ancien dessin partent avec
lui.</li>
<li>Les calques des nouveaux dessins rejoignent les calques du document (panneau Calques), activés ou désactivés comme dans le nouveau
fichier.</li>
<li>Une page de table des matières remplacée devient dès lors une page ordinaire.</li>
<li>Les annotations des pages du nouveau fichier ne sont pas reprises, et le nouveau fichier n'est pas modifié.</li>
</ul>
<p>Ctrl+Z annule tout le remplacement en une seule étape. Un document protégé contre les modifications le
refuse.</p>
<h3 id="pages-delete">Pages vierges, extraction et suppression</h3>
<p class="where">Menu Pages ; onglet Pages &gt; Organiser</p>
<ul>
<li><b>Pages &gt; Insérer une page vierge après la page actuelle</b> ajoute une page du même format que la page
active.</li>
<li><b>Pages &gt; Extraire des pages vers un nouveau fichier...</b> enregistre les pages indiquées (par exemple 3-7) dans un nouveau
fichier ; il ne peut pas écraser le document lui-même.</li>
<li><b>Pages &gt; Supprimer des pages</b> supprime les pages sélectionnées dans la liste des pages, ou la page
active. Une confirmation est demandée, et Ctrl+Z les rétablit.</li>
</ul>
<p>Un signet vers une page supprimée renvoie alors à la page suivante (ou à la dernière page).</p>
<h3 id="pages-11">Panneau Calques</h3>
<p class="where">Affichage &gt; Panneau Calques ; onglet Affichage, sous la flèche du groupe Panneaux</p>
<p>Affiche ou masque les calques CAO / de contenu facultatif.</p>
<p><b>Annotations sur des calques</b>, comme dans Bluebeam :</p>
<ul>
<li><b>Nouveau calque...</b> ajoute un calque au document.</li>
<li><b>Nouvelles annotations sur</b> choisit le calque où vont les annotations que vous dessinez (Aucun calque : aucun).</li>
<li>Pour placer sur un calque des annotations déjà dessinées, sélectionnez-les et faites un clic droit &gt; <b>Calque</b> &gt; un
calque, Aucun calque ou Nouveau calque....</li>
</ul>
<p>Une annotation sur un calque masqué n'est pas dessinée et ne peut pas être cliquée ; elle reste dans le fichier. Les annotations
dont le style est modifié, déplacées ou copiées restent sur leur calque.</p>
<p>Les calques sont ceux du PDF lui-même : Acrobat et les autres logiciels gérant les calques affichent et masquent donc aussi les
annotations avec eux. La Liste des annotations comporte une colonne Calque et, lorsque le document a des calques, une
liste permettant d'afficher les annotations d'un seul calque.</p>
<h3 id="pages-12">Panneau Signets</h3>
<p class="shortcut">F9</p>
<p class="where">Affichage &gt; Signets ; Document &gt; Signets ; onglet Pages &gt; Document</p>
<p>Ajoutez, renommez, réorganisez et indentez des signets, créez-les à partir des titres, et insérez une table des
matières : voir <a href="#bookmarks">Signets et table des matières</a>.</p>
<h3 id="pages-13">Lier les renvois aux feuilles</h3>
<p class="where">Pages &gt; Lier les renvois de feuilles... ; onglet Pages, sous la flèche du groupe
Document</p>
<p>Pour un jeu de plans imprimé sans liens hypertexte.</p>
<ol>
<li>Choisissez <b>Pages &gt; Lier les renvois de feuilles...</b>. KanzonasPDF lit le numéro et le titre de feuille de chaque page
dans son cartouche : la valeur qui suit une légende SHEET, SHEET NO ou DWG NO, ou le plus grand
numéro ressemblant à un numéro de feuille dans la zone du cartouche.</li>
<li>Corrigez les numéros et les titres affichés, si nécessaire.</li>
<li>Choisissez les options et continuez.</li>
</ol>
<p>Chaque bulle de renvoi, note ou ligne d'index qui nomme l'une de ces feuilles devient un lien vers cette
page (3/A-501, SEE A-201 ; A101 et A-101 comptent comme identiques). Un numéro qui ne correspond à aucune page d'ici mais
figure dans le nom d'un PDF du même dossier (A-501 Details.pdf) renvoie vers ce fichier.</p>
<p>Les mots qui ont déjà un lien restent inchangés : les liens hypertexte propres d'AutoCAD sont conservés, et une deuxième
exécution n'ajoute rien.</p>
<p>Les options :</p>
<ul>
<li>un fin cadre bleu autour des liens (désactivé par défaut, pour garder les dessins propres) ;</li>
<li>des signets nommés d'après le numéro et le titre de la feuille.</li>
</ul>
<p>Ctrl+Z annule le tout.</p>


<h2 id="sets">Jeux : plusieurs PDF comme un seul</h2>
<p class="intro">Comme les Sets de Bluebeam : un jeu de plans conservé sous forme d'un PDF par feuille (ou les
plans et le cahier des charges d'un projet) parcouru comme un seul document, sans combiner les fichiers. Chaque PDF reste
tel quel, et les annotations sont enregistrées dans le fichier sur lequel elles sont dessinées.</p>
<h3 id="sets-0">Nouveau jeu...</h3>
<p class="where">Fichier &gt; Nouveau jeu... ; onglet Pages, sous la flèche du groupe Créer ; le bouton Jeu du
panneau Jeux</p>
<ol>
<li>Choisissez <b>Fichier &gt; Nouveau jeu...</b>.</li>
<li>Choisissez les PDF.</li>
<li>Choisissez où enregistrer le jeu.</li>
</ol>
<p>Un jeu est un petit fichier à part (.kzset) qui répertorie les PDF. Ceux qui se trouvent dans son dossier ou en dessous sont
retrouvés par leur position par rapport à lui : le dossier peut donc être déplacé ou partagé avec le jeu qu'il contient.</p>
<p><b>Fichier &gt; Ouvrir un jeu...</b> en ouvre un ; faire glisser un fichier .kzset sur la fenêtre aussi.</p>
<h3 id="sets-panel">Le panneau Jeux</h3>
<p class="where">Affichage &gt; Panneau Jeux ; onglet Affichage, sous la flèche du groupe Panneaux ; son icône sur la
barre des panneaux</p>
<p>Il répertorie chaque fichier avec ses pages en dessous.</p>
<ul>
<li>Sur les pages au format plan (11x17 et plus), le numéro et le titre de feuille sont lus dans le
cartouche (SHEET NO, SHEET TITLE) : A-101 FLOOR PLAN apparaît ainsi dans la liste ; les autres pages, par leur étiquette ou leur
numéro de page.</li>
<li>Un fichier introuvable apparaît grisé.</li>
<li>Saisissez du texte dans <b>Filtrer les feuilles</b> pour trouver une feuille par son numéro ou son titre.</li>
</ul>
<h3 id="sets-browse">Parcourir un jeu</h3>
<p>Cliquez sur une feuille pour ouvrir son fichier à cette page.</p>
<p><b>&#9654;</b> (Feuille suivante) et <b>&#9664;</b> (Feuille précédente) avancent page par page à travers les
fichiers : après la dernière page d'un fichier vient la première du suivant.</p>
<p class="tip">Un fichier ouvert par le jeu est refermé lorsque vous passez à un autre fichier, sauf si vous
l'avez modifié : parcourir un jeu de 60 feuilles ne laisse donc pas 60 onglets.</p>
<h3 id="sets-manage">Modifier un jeu</h3>
<ul>
<li>Faites un clic droit sur un fichier du panneau pour <b>Monter</b>, <b>Descendre</b> ou <b>Retirer du
jeu</b>.</li>
<li>Le bouton Jeu propose <b>Ajouter des fichiers...</b>, <b>Renommer le jeu...</b>, <b>Fermer le jeu</b> et <b>Combiner
en un seul PDF...</b> (Combiner des fichiers avec les fichiers du jeu, dans l'ordre du jeu).</li>
</ul>
<p>Toute modification du jeu est enregistrée immédiatement dans son fichier.</p>


<h2 id="bookmarks">Signets et table des matières</h2>
<p class="intro">Les signets (le plan du PDF) vous amènent à des endroits du document. Ajoutez-les
manuellement ou laissez KanzonasPDF les trouver, puis répertoriez-les sur une page de table des matières.</p>
<h3 id="bookmarks-panel">Le panneau Signets</h3>
<p class="shortcut">F9</p>
<p class="where">Affichage &gt; Signets ; Document &gt; Signets ; onglet Pages &gt; Document</p>
<p>Le panneau <b>Signets</b> répertorie les signets ; F9 l'ouvre et le ferme. Cliquez sur un signet pour aller à son
emplacement.</p>
<p>Les boutons au-dessus de la liste :</p>
<ul>
<li><b>+</b> ajoute un signet pour la page active ;</li>
<li><b>Renommer</b> renomme le signet sélectionné, et <b>✕</b> le supprime ;</li>
<li><b>↑</b> et <b>↓</b> le montent et le descendent ;</li>
<li><b>→</b> l'indente (en fait un enfant de celui du dessus), et <b>←</b> réduit son retrait.</li>
</ul>
<p>Le bouton <b>⋯</b>, un clic droit dans la liste et <b>Document &gt; Outils de signets</b> proposent
le reste. Chaque modification est une étape d'annulation (Ctrl+Z), et la modification d'un signet conserve l'emplacement,
le zoom et le style des autres.</p>
<h3 id="bookmarks-0">Ajouter un signet à la vue actuelle</h3>
<p class="shortcut">Ctrl+B</p>
<p class="where">Document &gt; Outils de signets &gt; Ajouter un signet à la vue actuelle</p>
<p>Ajoute un signet vers l'endroit affiché dans la fenêtre, après le signet sélectionné. Si du texte est sélectionné,
le signet renvoie à ce texte et porte son nom.</p>
<p class="tip">Ctrl+B n'ajoute un signet que si vous n'êtes pas en train de modifier du texte : pendant la modification de texte, il
met les mots sélectionnés en gras.</p>
<h3 id="bookmarks-1">Définir la destination du signet sur la vue actuelle</h3>
<p class="where">Document &gt; Outils de signets &gt; Définir la destination du signet sur la vue actuelle</p>
<p>Le signet sélectionné renvoie désormais à l'endroit affiché dans la fenêtre. Son nom et son style sont conservés.</p>
<h3 id="bookmarks-2">Trier les signets par page</h3>
<p class="where">Document &gt; Outils de signets</p>
<ul>
<li><b>Trier les signets par page</b> : dans l'ordre des pages, puis du haut vers le bas de la page.</li>
<li><b>Trier les signets par nom</b> : les nombres dans l'ordre numérique (A-2 avant A-10).</li>
</ul>
<p>Les enfants de chaque signet se déplacent avec lui et sont triés eux aussi.</p>
<h3 id="bookmarks-3">Développer tous les signets</h3>
<p class="where">Document &gt; Outils de signets</p>
<p><b>Développer tous les signets</b> et <b>Réduire tous les signets</b> déplient ou replient toute la liste. Seul
le panneau change ; le document, non.</p>
<h3 id="bookmarks-4">Signet en gras (oui/non)</h3>
<p class="where">Document &gt; Outils de signets</p>
<p><b>Signet en gras (oui/non)</b>, <b>Signet en italique (oui/non)</b> et <b>Couleur du signet...</b>
mettent en forme le signet sélectionné. Ces styles sont enregistrés dans le PDF : Acrobat et les autres lecteurs les affichent donc
aussi.</p>
<h3 id="bookmarks-make">Créer des signets à partir du document</h3>
<p class="where">Document &gt; Outils de signets ; le bouton ⋯ du panneau Signets</p>
<ol>
<li>Choisissez l'une des trois commandes ci-dessous. Elle lit les pages avec une barre de progression (Annuler l'arrête).</li>
<li>Vérifiez ce qu'elle a trouvé, présenté sous forme d'arborescence. Rien n'a encore changé.</li>
<li>Cliquez sur <b>Créer des signets</b>. Elle les crée tous en une seule étape d'annulation.</li>
</ol>
<p>Dans l'arborescence :</p>
<ul>
<li>décochez ce qui ne doit pas devenir un signet ;</li>
<li>double-cliquez sur un nom pour le modifier ;</li>
<li>sélectionnez des signets et cliquez sur <b>Niveau supérieur</b> ou <b>Niveau inférieur</b> ;</li>
<li>choisissez combien de <b>Niveaux</b> conserver (1 à 3) ;</li>
<li>cochez <b>Noms en majuscules : initiale de chaque mot en majuscule</b> pour écrire FIRST FLOOR PLAN sous la forme First Floor
Plan.</li>
</ul>
<p>Cliquer sur un signet dans l'arborescence affiche son emplacement sur la page. Si le document a déjà des
signets, choisissez si les nouveaux les remplacent ou viennent après eux.</p>
<h3 id="bookmarks-5">Créer des signets à partir des titres...</h3>
<p class="where">Document &gt; Outils de signets &gt; Créer des signets à partir des titres...</p>
<p>Trouve les titres d'après leur apparence :</p>
<ul>
<li>du texte nettement plus grand que le corps du texte ;</li>
<li>des lignes en gras seules sur leur ligne ;</li>
<li>des titres numérotés (1.2 Scope, SECTION 08 71 00, PART 2 - PRODUCTS, Chapter 3).</li>
</ul>
<p>Les niveaux sont les mêmes dans tout le document : le texte plus grand est un niveau supérieur, puis le gras,
puis la numérotation (SECTION au-dessus de PART, au-dessus de 1.1, au-dessus de 1.1.1). La fenêtre indique quelle apparence est devenue
quel niveau.</p>
<p>Les en-têtes, pieds de page et numéros de page répétés de page en page sont ignorés, de même que les
lignes d'une page de table des matières. Une ligne unique plus grande que tout le reste au début (le
titre du document) est listée décochée.</p>
<p>C'est rapide même sur les longs documents : une seconde ou deux pour 500 pages.</p>
<h3 id="bookmarks-6">Signets depuis la structure balisée...</h3>
<p class="where">Document &gt; Outils de signets &gt; Signets depuis la structure balisée...</p>
<p>Pour les PDF balisés (la plupart des PDF enregistrés depuis Word, et les PDF accessibles) : leurs titres sont marqués de H1
à H6, les signets correspondent donc exactement aux titres et aux niveaux du document. Sur un PDF sans balises, la commande
l'indique.</p>
<h3 id="bookmarks-7">Signets depuis les numéros de feuille...</h3>
<p class="where">Document &gt; Outils de signets &gt; Signets depuis les numéros de feuille...</p>
<p>Pour les jeux de plans : un signet par feuille, nommé d'après son numéro et son titre de feuille (A-101  FIRST
FLOOR PLAN), lus dans les cartouches comme le fait Lier les renvois aux feuilles.</p>
<p>Cochez <b>Regrouper les feuilles par discipline</b> pour les placer sous G - Général, A - Architecture,
S - Structure, M - Génie climatique, etc. (les lettres du National CAD Standard américain).</p>
<h3 id="bookmarks-toc">Insérer une table des matières...</h3>
<p class="where">Document &gt; Insérer une table des matières... ; Pages &gt; Insérer une table des
matières... ; le bouton ⋯ du panneau Signets</p>
<ol>
<li>Choisissez <b>Document &gt; Insérer une table des matières...</b>.</li>
<li>Choisissez le titre, le nombre de niveaux à répertorier, l'emplacement (au début du document, ou
avant la page active) et le format de page (le format de la page qu'elle précède, Lettre US ou
A4).</li>
<li>Cliquez sur <b>Insérer</b>.</li>
</ol>
<p>Elle ajoute des pages qui répertorient les signets : un titre, chaque signet avec des points de conduite et son numéro de
page, les niveaux en retrait et en caractères plus petits, et chaque ligne étant un lien vers sa page. Les numéros de page
sont ceux des pages après l'insertion des nouvelles pages.</p>
<p>Le texte est écrit avec des polices incorporées dans les pages : la table a donc le même aspect dans tous les lecteurs
et passe la vérification d'Enregistrer en PDF/A. Chaque titre est un seul bloc de texte que <b>Modifier le texte</b> ouvre
en entier (avec les retours à la ligne d'origine).</p>
<p>Relancez la commande après avoir modifié les signets et choisissez <b>À la place de la table des matières créée
précédemment</b> : les anciennes pages sont remplacées par de nouvelles, au lieu d'ajouter une autre table.</p>
<ul>
<li>Les signets qui renvoient à une page web ou à un autre fichier ne sont pas répertoriés.</li>
<li>Les titres des pages de la table elle-même ne deviennent jamais des signets.</li>
<li>Le lien de chaque ligne est décrit pour les lecteurs d'écran (« Résultats, page 4 ») et les points de conduite
sont marqués comme décoratifs. Dans un document balisé, la table est balisée comme un tout : une table des matières
contenant un élément par ligne, chacun étant un lien avec les mots de la ligne et son numéro de page.</li>
</ul>
<p>C'est une seule étape d'annulation, et la commande demande de déverrouiller l'ordre des pages si la liste des pages est verrouillée.</p>


<h2 id="scan">Numérisation</h2>
<p class="intro">Numérisez des pages depuis un scanner, ou une imprimante qui numérise, dans un PDF. KanzonasPDF communique
avec la plupart des imprimantes réseau sans installer leurs pilotes.</p>
<h3 id="scan-start">Numériser des pages</h3>
<p class="where">Fichier &gt; Numériser... ; onglet Pages &gt; Créer &gt; Numériser ; la palette de commandes</p>
<ol>
<li>Choisissez <b>Fichier &gt; Numériser...</b>.</li>
<li>Choisissez un scanner dans la liste. Le dernier scanner utilisé est répertorié et sélectionné pour vous.</li>
<li>Choisissez la <b>Source</b>, la <b>Couleur</b>, la <b>Résolution</b> et le <b>Format de page</b>.</li>
<li>Cliquez sur <b>Numériser</b>. Depuis le chargeur de documents, toutes les pages qu'il contient sont numérisées.</li>
<li>Cliquez sur <b>Numériser d'autres pages</b> pour en ajouter (placez la page suivante sur la vitre, ou la pile suivante dans
le chargeur), puis sur <b>Terminé</b> pour les mettre toutes dans un PDF.</li>
</ol>
<p>La fenêtre répertorie une seule fois chaque imprimante et chaque scanner trouvé, avec son adresse. <b>Actualiser</b> relance
la recherche.</p>
<ul>
<li>À côté d'un appareil trouvé de plusieurs façons, une liste déroulante indique les moyens de l'atteindre : Réseau : AirScan
(eSCL), Réseau : Windows (WSD), Pilote Windows (WIA), Pilote Linux (SANE). Une imprimante trouvée d'une seule façon
affiche plutôt ce moyen.</li>
<li><b>(recommandé)</b> marque le meilleur : celui par lequel sa dernière numérisation est passée, sinon AirScan, puis
WSD, puis le pilote.</li>
<li>Si un moyen ne fonctionne pas, choisissez-en un autre dans cette liste (un message d'erreur l'indique aussi).</li>
</ul>
<p>Les paramètres sont mémorisés pour la fois suivante :</p>
<ul>
<li><b>Source</b> : À plat (vitre), Chargeur de documents, ou Chargeur de documents, recto verso, si le
scanner en dispose.</li>
<li><b>Couleur</b> : Couleur, Niveaux de gris, Noir et blanc.</li>
<li><b>Résolution</b> : celles proposées par le scanner ; 300 dpi convient aux documents et à l'OCR.</li>
<li><b>Format de page</b> : Lettre US, Légal US, A4, ou le plus grand format permis par le scanner.</li>
</ul>
<p>Pendant la numérisation, la fenêtre affiche sa progression (après quelques secondes sur une page, également la durée
écoulée : une page à 600 dpi en couleur peut prendre quelques minutes), et <b>Annuler</b> l'arrête.</p>
<p>Elle atteint les scanners par l'un des moyens ci-dessous. Sur macOS, eSCL et WSD pour l'instant (les scanners USB
n'y sont pas encore pris en charge). La première numérisation sur un Mac demande d'autoriser KanzonasPDF à rechercher des appareils sur votre
réseau local : choisissez <b>Autoriser</b> (pour le modifier plus tard : Réglages Système &gt; Confidentialité et
sécurité &gt; Réseau local).</p>
<p class="tip">En cas d'échec, la fenêtre en indique la raison en termes simples, et ce qu'il faut essayer. Les
dernières rubriques de ce chapitre traitent des cas courants.</p>
<h3 id="scan-0">eSCL (AirScan)</h3>
<p>La numérisation sans pilote des imprimantes Mopria et Apple AirPrint (la plupart des imprimantes fabriquées au cours des
dix dernières années). Trouvée automatiquement sur le réseau.</p>
<h3 id="scan-1">WSD</h3>
<p>Web Services on Devices : la numérisation réseau de Microsoft, proposée par de nombreuses imprimantes (Dell, Brother,
Canon, Epson, HP, Kyocera, Xerox...). Trouvée automatiquement.</p>
<p class="tip">Sur de nombreuses imprimantes, WSD doit d'abord être activé dans la page web de l'imprimante (WSD réglé sur
Enable).</p>
<h3 id="scan-2">WIA</h3>
<p>Sous Windows : les scanners que Windows connaît lui-même, y compris les scanners USB et ceux dont le pilote du
fabricant est installé.</p>
<h3 id="scan-3">SANE</h3>
<p>Sous Linux : les scanners que connaît la commande scanimage. Installez le paquet sane-utils ;
sane-airscan y ajoute les scanners réseau sans pilote.</p>
<h3 id="scan-6">Ajouter par adresse...</h3>
<p class="where">La fenêtre Numériser</p>
<p>Si votre imprimante n'est pas trouvée (le Wi-Fi invité, certains routeurs et des sous-réseaux différents bloquent la
détection), cliquez sur <b>Ajouter par adresse...</b> et saisissez son adresse IP, affichée sur son panneau de commande ou dans son
rapport de configuration réseau (par exemple 192.168.1.20).</p>
<p>KanzonasPDF essaie d'abord eSCL, puis WSD.</p>
<h3 id="scan-9">Lancer la numérisation sur l'imprimante</h3>
<p>Tant que la fenêtre affiche une imprimante WSD, KanzonasPDF lui demande d'inscrire cet ordinateur comme destination de
numérisation (« KanzonasPDF - » suivi du nom de l'ordinateur).</p>
<ol>
<li>Dans la fenêtre Numériser, choisissez l'imprimante WSD et les paramètres (la source d'abord).</li>
<li>Sur le panneau de commande de l'imprimante, choisissez Numériser, puis Numériser vers l'ordinateur (WSD).</li>
<li>Choisissez le nom de cet ordinateur et appuyez sur Démarrer.</li>
</ol>
<p>Les pages arrivent dans la fenêtre, avec les paramètres de la fenêtre. L'imprimante oublie cet ordinateur
lorsque la fenêtre se ferme.</p>
<p class="tip">Windows demande une fois s'il faut autoriser KanzonasPDF sur les réseaux privés : autorisez-le, sinon
l'imprimante ne peut pas atteindre la fenêtre.</p>
<h3 id="scan-10">Placer les pages</h3>
<ul>
<li><b>Un nouveau document</b> : un onglet non enregistré ; Enregistrer demande où l'enregistrer.</li>
<li><b>Ce document, après la page active</b> : Ctrl+Z les retire toutes en une seule
étape.</li>
</ul>
<p>Cochez <b>Rendre les pages consultables</b> pour exécuter Reconnaître le texte (OCR) sur les nouvelles pages.</p>
<h3 id="scan-11">Surveiller un dossier...</h3>
<p>Pour une imprimante qui ne peut numériser que vers un dossier réseau (Numériser vers un dossier réseau, SMB) ou un serveur FTP.</p>
<ol>
<li>Dans la fenêtre Numériser, cliquez sur <b>Surveiller un dossier...</b> et choisissez le dossier dans lequel l'imprimante
numérise.</li>
<li>Numérisez depuis l'imprimante. Chaque nouveau PDF ou image (JPEG, PNG, TIFF) qui y arrive pendant que la
fenêtre est ouverte est ajouté comme pages numérisées.</li>
<li>Cliquez sur <b>Terminé</b> quand tout est arrivé.</li>
</ol>
<ul>
<li>Un fichier est ajouté dès qu'il a cessé de grossir et semble terminé ; un fichier qui reste inachevé
pendant une minute est signalé comme incomplet.</li>
<li>Les liens vers des fichiers situés ailleurs sont ignorés.</li>
<li>Un PDF (provenant du dossier ou du scanner) n'apporte que le dessin et le texte de ses pages, sans liens,
champs de formulaire ni commentaires.</li>
</ul>
<h3 id="scan-12">Aucun scanner trouvé</h3>
<p>L'ordinateur et l'imprimante doivent être sur le même réseau (pas sur un Wi-Fi invité) ; essayez Ajouter par
adresse avec l'adresse IP de l'imprimante.</p>
<p>Si Windows demande s'il faut autoriser KanzonasPDF à utiliser les réseaux privés, autorisez-le : c'est ainsi que les
réponses des imprimantes reviennent.</p>
<h3 id="scan-13">La numérisation WSD est désactivée</h3>
<ol>
<li>Ouvrez la page web de l'imprimante : saisissez http:// suivi de son adresse IP dans un navigateur web.</li>
<li>Recherchez WSD (souvent sous Réseau, Protocoles ou Services) et réglez-le sur Activer (Enable).</li>
<li>Enregistrez, puis cliquez sur <b>Actualiser</b> dans la fenêtre Numériser.</li>
</ol>
<h3 id="scan-14">Le scanner n'accepte pas de numérisation lancée depuis l'ordinateur</h3>
<p>Certaines imprimantes ne numérisent que si la numérisation est lancée sur leur propre panneau de commande : gardez la fenêtre Numériser ouverte
avec l'imprimante sélectionnée, puis sur l'imprimante choisissez Numériser vers l'ordinateur (WSD) et le nom de cet
ordinateur.</p>
<h3 id="scan-15">Une Dell E525w, ou une imprimante similaire</h3>
<ol>
<li>Activez WSD dans sa page web (voir ci-dessus).</li>
<li>Cliquez sur Numériser dans KanzonasPDF (lancement depuis l'ordinateur).</li>
<li>Si l'imprimante ne l'accepte pas, lancez la numérisation sur le panneau de commande de l'imprimante avec Numériser vers l'ordinateur
(WSD) et le nom de cet ordinateur (lancement depuis l'imprimante).</li>
</ol>
<p>Si aucune des deux méthodes ne fonctionne, utilisez Copier les détails.</p>
<h3 id="scan-16">Copier les détails</h3>
<p>Copie ce qui a été trouvé et les réponses du scanner lui-même (rien de personnel ; les numéros de série sont
exclus). Si votre scanner ne fonctionne toujours pas, collez-les dans un ticket (issue) sur la page GitHub de KanzonasPDF pour
qu'il puisse être pris en charge.</p>
<h3 id="scan-safety">Sécurité</h3>
<p>KanzonasPDF ne communique qu'avec le scanner que vous choisissez (ou l'adresse que vous saisissez), lit ses réponses avec
des limites strictes de taille et de durée, et n'envoie rien ailleurs. Les scanners réseau utilisent leurs propres
certificats auto-signés pour HTTPS ; un certificat n'est accepté que pour son scanner.</p>
<p>Un fichier numérisé (un TIFF multipage, par exemple) peut contenir au plus 6 000 mégapixels au total, bien plus que 100
pages Lettre US en couleur à 600 dpi : numérisez moins de pages à la fois, ou à une résolution plus faible.</p>


<h2 id="printprod">Production d'impression (onglet Imprimer)</h2>
<p class="intro">Ce dont une feuille a besoin avant de partir vers un traceur ou un imprimeur. L'onglet <b>Imprimer</b>
propose ces commandes à côté d'Imprimer et de Rogner ; elles se trouvent aussi dans <b>Pages &gt; Production
d'impression</b>.</p>
<h3 id="printprod-0">Définir les zones de page</h3>
<p class="where">Pages &gt; Production d'impression &gt; Définir les zones de page...; onglet Imprimer &gt; Préparer &gt;
Zones de page</p>
<ol>
<li>Choisissez <b>Pages &gt; Production d'impression &gt; Définir les zones de page...</b>.</li>
<li>Pour chaque zone, choisissez <b>Laisser tel quel</b>, <b>Définir</b> ou <b>Retirer</b>.</li>
<li>Définissez une zone par ses marges vers l'intérieur à partir de la page telle qu'elle est affichée (les marges positives vont vers l'intérieur), en points,
en pouces ou en millimètres.</li>
<li>Choisissez les pages : toutes les pages, la page actuelle ou une liste de pages.</li>
</ol>
<p>Outre la zone de recadrage (ce qui est affiché), une page PDF peut avoir :</p>
<ul>
<li>une <b>zone de rognage</b> : le format fini, là où la feuille est coupée ;</li>
<li>une <b>zone de fond perdu</b> : jusqu'où le dessin déborde au-delà du rognage, pour qu'aucun bord blanc n'apparaisse après la
coupe ;</li>
<li>une <b>zone graphique</b> : le contenu significatif.</li>
</ul>
<p>Une zone doit rester dans la feuille entière de la page (sa zone de média), et la zone de fond perdu doit contenir
la zone de rognage : sinon, un message l'indique et rien n'est modifié. Ctrl+Z annule l'opération.</p>
<h3 id="printprod-1">Afficher les zones de page</h3>
<p class="where">Pages &gt; Production d'impression &gt; Afficher les zones de page; Affichage &gt; Afficher les zones de page;
onglet Imprimer &gt; Afficher</p>
<p>Trace le contour des zones d'une page, chacune nommée dans un coin (Zone de rognage, Zone de fond perdu, Zone graphique), à l'écran
uniquement :</p>
<ul>
<li>la zone de rognage en vert ;</li>
<li>la zone de fond perdu en rouge ;</li>
<li>la zone graphique en bleu.</li>
</ul>
<h3 id="printprod-2">Corriger les filets fins</h3>
<p class="where">Pages &gt; Production d'impression &gt; Corriger les filets fins...; onglet Imprimer &gt; Préparer</p>
<ol>
<li>Choisissez <b>Pages &gt; Production d'impression &gt; Corriger les filets fins...</b>.</li>
<li>Réglez <b>Lignes plus fines que</b> et <b>Les dessiner à</b> (0.25 pt par défaut).</li>
<li>Choisissez les pages : toutes les pages, la page actuelle ou une liste de pages.</li>
</ol>
<p>Les lignes plus fines que l'épaisseur choisie sont dessinées à l'épaisseur choisie. Une épaisseur de 0 est
incluse : elle signifie « la plus fine que le périphérique peut tracer », souvent trop pâle sur un traceur.</p>
<p>La commande agit sur le dessin propre de la page et sur les groupes de dessin qu'elle place (un groupe que d'autres pages
placent aussi voit ses lignes élargies là aussi) ; tout le reste de chaque ligne reste identique.
Les annotations gardent leur propre épaisseur. Ctrl+Z annule l'opération.</p>
<h3 id="printprod-3">Vérifier pour l'impression</h3>
<p class="where">Pages &gt; Production d'impression &gt; Vérifier pour l'impression...; onglet Imprimer &gt;
Préparer</p>
<p>Liste, par type, ce qui pose souvent problème chez l'imprimeur, chaque élément avec sa page. Double-cliquez sur une ligne pour
y aller.</p>
<ul>
<li>Les polices non incorporées (l'imprimante en met une autre).</li>
<li>Les images de moins de 150 pixels par pouce à leur taille imprimée.</li>
<li>Les images en couleurs RVB (une presse en quadrichromie les convertit).</li>
<li>Les formats de feuille mélangés.</li>
<li>Les pages sans zone de rognage, ou sans fond perdu au-delà.</li>
<li>Les lignes plus fines que 0.25 pt, avec un bouton pour Corriger les filets fins.</li>
</ul>
<p class="tip">C'est une vérification rapide des problèmes courants, pas un contrôle en amont selon une norme d'impression
comme PDF/X.</p>
<h3 id="printprod-4">Traits de coupe</h3>
<p class="where">Fichier &gt; Imprimer..., Traits de coupe</p>
<p>Des repères aux coins de la zone de rognage de chaque page, à l'extérieur de celle-ci, et le dessin imprimé jusqu'à la
zone de fond perdu. Une page sans zone de rognage est marquée à ses bords.</p>
<p>Ils figurent uniquement sur le papier : le fichier n'est pas modifié. La zone de rognage, avec la place pour les repères, est
imprimée à la taille réglée (Ajuster au papier, Taille réelle ou Échelle personnalisée).</p>


<h2 id="forms">Formulaires</h2>
<p class="intro">Remplissez des formulaires et créez les vôtres : champs, calculs, formats et vérifications que
Acrobat et les autres lecteurs appliquent aussi.</p>
<h3 id="forms-0">Remplir</h3>
<ol>
<li>Choisissez Sélection ou Main.</li>
<li>Cliquez sur un champ et remplissez-le.</li>
</ol>
<ul>
<li>Les cases d'option portant le même nom de groupe s'excluent mutuellement : en choisir une désélectionne les autres de son
groupe.</li>
<li>La longueur maximale d'un champ est respectée.</li>
<li>Une liste déroulante qui le permet accepte aussi une valeur saisie (<b>Saisissez une valeur...</b>).</li>
</ul>
<p>KanzonasPDF n'exécute jamais le JavaScript d'un formulaire. Il reconnaît les calculs, formats
et vérifications standard qu'écrit Acrobat et les effectue lui-même (voir ci-dessous). Tout autre script reste dans le fichier
mais n'est pas exécuté, si bien que ce qu'il calculerait n'est pas mis à jour : vérifiez-le, ou remplissez un tel formulaire dans Acrobat
Reader.</p>
<h3 id="forms-1">Champ de formulaire suivant</h3>
<p class="shortcut">Tab / Maj+Tab</p>
<p class="where">Formulaires &gt; Champ de formulaire suivant; Formulaires &gt; Champ de formulaire précédent</p>
<p><b>Formulaires &gt; Champ de formulaire suivant</b> (Tab) et <b>Formulaires &gt; Champ de formulaire précédent</b> (Maj+Tab)
parcourent les champs dans l'ordre de tabulation de la page. Sauf s'il a été défini autrement avec Définir l'ordre de tabulation...,
il va page par page, de haut en bas, de gauche à droite tel que la page est affichée, y compris sur une page
pivotée.</p>
<ul>
<li>Le champ actuel reçoit un contour orange. Échap efface le contour.</li>
<li>Un champ de texte s'ouvre pour la saisie : Tab passe au suivant, Maj+Tab revient en arrière.</li>
<li>Pour une case à cocher, une case d'option, une liste déroulante, un champ de signature ou d'initiales, appuyez sur <b>Espace</b> ou
<b>Entrée</b> pour le remplir.</li>
</ul>
<p>Tab parcourt les champs avec Sélection ou Main, même après un clic sur un bouton de la barre d'outils ou du
ruban.</p>
<h3 id="forms-2">Mettre en évidence les champs de formulaire</h3>
<p class="where">Affichage &gt; Mettre en évidence les champs de formulaire; Formulaires &gt; Mettre en évidence les champs de formulaire; onglet Formulaires &gt;
Afficher; Préférences &gt; Pages et affichage</p>
<p>Activé par défaut. Chaque champ remplissable est ombré en bleu avec un contour bleu ; les champs obligatoires reçoivent un
contour rouge. L'ombrage n'apparaît qu'à l'écran.</p>
<h3 id="forms-3">Créer</h3>
<p class="where">Menu Formulaires; onglet Formulaires &gt; Ajouter des champs; Outils &gt; Champs de formulaire</p>
<ol>
<li>Choisissez un outil de champ : <b>Formulaires &gt; Champ de texte</b>, <b>Case à cocher</b>, <b>Case d'option</b>,
<b>Liste déroulante</b>, <b>Champ de signature</b> ou <b>Champ d'initiales</b>.</li>
<li><b>Cliquez</b> sur ce que le formulaire a imprimé pour la réponse : le champ en prend la taille. Ou
<b>faites glisser</b> pour en créer un exactement de la taille tracée.</li>
</ol>
<p>Pendant que vous pointez, un cadre vert en pointillés montre ce qu'un clic créerait. Un clic ajuste :</p>
<ul>
<li>une case à cocher ou une case d'option sur un carré ou un caractère de case imprimé (y compris les cases à cocher de
Word) ;</li>
<li>un champ de texte, une liste déroulante, un champ de signature ou d'initiales sur une ligne vierge, tracée ou tapée avec des traits de soulignement
(le champ s'y pose, sur toute sa longueur, pas plus haut que l'espace au-dessus), ou dans une case vide ou une
cellule de tableau.</li>
</ul>
<p>Là où rien n'est imprimé, un clic crée un champ de taille habituelle. Double-cliquez sur un champ (avec un
outil de formulaire), ou cliquez dessus avec le bouton droit, pour ouvrir ses Propriétés du champ.</p>
<p class="tip">Dans l'onglet Formulaires du ruban, le groupe <b>Formulaires intelligents</b> contient Détecter les champs, Propriétés du
champ, Ordre de tabulation et Champs obligatoires (les commandes ci-dessous).</p>
<h3 id="forms-sign">Champs de signature et d'initiales</h3>
<p>Un <b>champ d'initiales</b> fonctionne comme un champ de signature : la personne qui remplit le formulaire clique dessus pour
y placer ses initiales enregistrées.</p>
<ul>
<li>Avec l'outil Sélection, un clic sélectionne un champ de signature ou d'initiales (Suppr le supprime) et
un double-clic le signe.</li>
<li>La Main le signe d'un clic.</li>
</ul>
<p>Un champ n'est signé qu'une fois : le signer à nouveau demande s'il faut remplacer la signature (ou les initiales) qu'il
contient. Oui retire l'ancienne et place la nouvelle (une seule annulation ramène l'ancienne) ; Non le laisse
tel quel.</p>
<h3 id="forms-select">Sélectionner et supprimer des champs</h3>
<p class="shortcut">Suppr</p>
<ul>
<li>Un champ qui vient d'être placé est sélectionné : <b>Suppr</b> le supprime aussitôt.</li>
<li>Modifier les objets et le mode souris CAO sélectionnent aussi un champ d'un clic, avant le texte ou le
dessin de la page situé dessous : le champ est au-dessus.</li>
<li>Un cadre de sélection (Sélection, Modifier les objets, ou une fenêtre, un cadre de capture ou un lasso CAO) prend les
champs qu'il contient avec le reste. Un cadre ou un lasso CAO les met en surbrillance pendant son tracé, comme il le fait pour le reste
de ce qu'il prend. Suppr les supprime tous.</li>
<li><b>Ctrl+clic</b> sur un autre champ (avec un outil de formulaire, Modifier les objets ou le mode souris CAO) le sélectionne
aussi, ou le retire de la sélection.</li>
</ul>
<p>Pour <b>supprimer un champ</b>, cliquez dessus avec le bouton droit &gt; <b>Supprimer le champ</b> (avec n'importe quel outil, un champ de
signature aussi), ou sélectionnez-le avec un outil de formulaire et appuyez sur Suppr.</p>
<h3 id="forms-arrange">Aligner, copier et coller des champs</h3>
<p class="where">Onglet Organiser &gt; Aligner et Répartir; menu Édition</p>
<p>Lorsque plusieurs champs sont sélectionnés, <b>Aligner</b> et <b>Répartir</b> (Organiser) les alignent.</p>
<p><b>Copier</b> (Ctrl+C) et <b>Coller</b> (Ctrl+V) créent de nouveaux champs des mêmes types et réglages
à l'emplacement de la souris, chacun avec son propre nom (une case d'option collée rejoint son groupe).
<b>Couper</b> (Ctrl+X) supprime les champs.</p>
<h3 id="forms-4">Détecter les champs de formulaire...</h3>
<p class="where">Formulaires &gt; Détecter les champs de formulaire...; clic droit sur la page avec un outil de formulaire; onglet
Formulaires &gt; Formulaires intelligents &gt; Détecter les champs</p>
<p>Trouve où placer des champs sur un formulaire plat : un PDF sans champs, ou un PDF numérisé après
Reconnaître le texte (OCR).</p>
<ol>
<li>Choisissez <b>Formulaires &gt; Détecter les champs de formulaire...</b>.</li>
<li>Vérifiez la liste de ce qui a été trouvé ; chaque élément est aussi affiché sur la page par un cadre orange en pointillés.
Décochez ce que vous ne voulez pas (<b>Tout sélectionner</b> / <b>Ne rien sélectionner</b>), et modifiez un nom ou un
type.</li>
<li>Cliquez sur <b>Créer les champs</b>. Ils sont créés en une seule étape (Ctrl+Z annule l'opération).</li>
</ol>
<p>La détection recherche :</p>
<ul>
<li>les lignes vierges après une étiquette (« Nom : ____ », tracées ou tapées avec des traits de soulignement) ou avec leur étiquette
en dessous ;</li>
<li>les cases vides et cellules de tableau à côté d'une étiquette ou sous un en-tête de colonne (Qté 1, Qté 2,
...) ;</li>
<li>les cases contenant une petite étiquette ;</li>
<li>les petits carrés avec une étiquette à côté : des cases à cocher, y compris les cases d'un formulaire créé dans Word,
qui sont des lettres de la police Wingdings ;</li>
<li>les lignes sans étiquette propre situées juste sous une ligne qui a reçu un champ (la deuxième ligne d'une adresse,
les lignes sous « Veuillez décrire... »), qui sont nommées d'après elle.</li>
</ul>
<p>Chaque champ est nommé d'après son étiquette. Une étiquette « Signature » ou « Initials » crée un champ de signature ou
d'initiales, et une étiquette « Date » un champ de date.</p>
<p class="tip">Elle se veut prudente plutôt qu'empressée : une ligne ou une case sans étiquette à proximité, un texte souligné
(un titre aussi), les filets entre les paragraphes et la bordure de la page sont ignorés ; ajoutez donc tout
champ manqué avec les outils ci-dessus.</p>
<h3 id="forms-5">Propriétés du champ...</h3>
<p class="where">Formulaires &gt; Propriétés du champ...; clic droit sur un champ; onglet Formulaires &gt; Formulaires
intelligents</p>
<p>Sélectionnez d'abord le champ avec un outil de formulaire, ou atteignez-le avec Tab. Chaque modification est une étape d'annulation. Les
onglets :</p>
<ul>
<li><b>Général</b> : nom, info-bulle (affichée quand le pointeur s'arrête sur le champ), Obligatoire,
Lecture seule, les choix d'une liste déroulante et sa Position dans l'ordre de tabulation.</li>
<li><b>Format</b> (champs de texte) : Nombre, Pourcentage, Date ou Spécial (ci-dessous). La valeur est conservée brute
(1234.5) et affichée formatée ($1,234.50).</li>
<li><b>Validation</b> : une plage dans laquelle la valeur doit se trouver (De / À ; pour un champ de pourcentage, de la
fraction conservée : 0 à 1 pour 0% à 100%, comme dans Acrobat).</li>
<li><b>Calcul</b> : la valeur du champ est la Somme, le Produit, la Moyenne, le Minimum ou le Maximum des
champs que vous cochez, ou une Formule (ci-dessous).</li>
</ul>
<p>Les formats :</p>
<ul>
<li><b>Nombre</b> : nombre de décimales, style de séparateur comme 1,234.56 ou 1.234,56, un symbole
monétaire avant ou après le nombre, nombres négatifs avec un signe moins ou entre parenthèses.</li>
<li><b>Pourcentage</b> : un nombre saisi est un pourcentage, donc 25 ou 25% s'affiche 25.00%, et 0.5 s'affiche 0.50%.
La valeur est conservée sous forme de fraction, 0.25, pour que les calculs de pourcentage d'Acrobat fonctionnent toujours ; Acrobat
lui-même afficherait un 25 seul comme 2500.00%.</li>
<li><b>Date</b> : un format comme mm/dd/yyyy : d jour, m mois, mmm Jan, mmmm January, yy ou yyyy
année.</li>
<li><b>Spécial</b> : code postal (ZIP), code ZIP+4, numéro de téléphone, numéro de sécurité sociale.</li>
</ul>
<p>Une formule, comme <b>Prix * Qté + Livraison</b>, se compose de noms de champs, de nombres, de + - * / et de
parenthèses.</p>
<ul>
<li>Un nom contenant des espaces prend une barre oblique inverse devant chaque espace : Article\\ 1.</li>
<li>Jusqu'à 50 parenthèses ou signes imbriqués et 250 termes à la suite. Une formule plus longue dans un
formulaire venu d'ailleurs est affichée comme Calcul personnalisé (non exécuté).</li>
</ul>
<h3 id="forms-6">Champs calculés</h3>
<p>Ils sont calculés dès qu'un champ qu'ils utilisent est rempli (Entrée, Tab ou un clic ailleurs),
chacun après les champs qu'il utilise, si bien qu'un sous-total alimente un total.</p>
<ul>
<li>Un champ vide compte pour 0, et une division par zéro laisse le résultat vide.</li>
<li>Lorsqu'un champ (ou la page qui le contient) est supprimé, les champs qui l'utilisaient sont recalculés
sans lui.</li>
<li>On ne saisit rien dans un champ calculé.</li>
</ul>
<p>KanzonasPDF les calcule avec son propre petit lecteur de formules, et les enregistre comme le fait Acrobat
(son AFSimple_Calculate standard et la notation simplifiée des champs, avec l'ordre de calcul du
formulaire), si bien qu'Acrobat et les autres lecteurs les calculent aussi. Un formulaire créé dans Acrobat avec ces
calculs est calculé ici de la même façon. Tout autre script de calcul est affiché dans Propriétés du champ
comme Calcul personnalisé (non exécuté).</p>
<h3 id="forms-7">Vérification de la saisie</h3>
<p>Un champ de nombre, de pourcentage, de téléphone, de code postal ou de numéro de sécurité sociale n'accepte que les caractères qui conviennent pendant
la saisie. Une valeur qui ne correspond pas au format du champ (une date qui n'existe pas, un numéro de téléphone
avec trop peu de chiffres) ou à sa plage est refusée : un message en indique la raison, le champ garde son ancienne valeur
et se rouvre avec ce que vous avez saisi, pour le corriger.</p>
<p>Les formats et vérifications sont enregistrés comme ceux, standard, d'Acrobat (AFNumber_Format, AFDate_FormatEx,
AFRange_Validate et autres), si bien que les autres lecteurs les appliquent aussi.</p>
<h3 id="forms-8">Champs obligatoires</h3>
<p class="where">Formulaires &gt; Vérifier les champs obligatoires; onglet Formulaires &gt; Formulaires intelligents &gt; Champs
obligatoires</p>
<p>À l'enregistrement et à l'impression, les champs obligatoires encore vides sont signalés en rouge et nommés dans un
avis en haut du document (<b>Aller au premier</b> vous y amène). Le fichier est tout de même enregistré ou
imprimé.</p>
<p><b>Formulaires &gt; Vérifier les champs obligatoires</b> fait de même à tout moment. Remplir un champ signalé
retire son signalement.</p>
<h3 id="forms-9">Définir l'ordre de tabulation...</h3>
<p class="where">Formulaires &gt; Définir l'ordre de tabulation...; clic droit avec un outil de formulaire; onglet Formulaires &gt; Formulaires
intelligents &gt; Ordre de tabulation</p>
<p>L'ordre dans lequel Tab parcourt les champs d'une page :</p>
<ul>
<li><b>Par lignes</b> ou <b>Par colonnes</b>, pour cette page ou pour toutes les pages ;</li>
<li><b>Manuel</b> : faites glisser les champs dans la liste, ou utilisez Monter et Descendre.</li>
</ul>
<p>Il est enregistré dans la page, si bien que les autres lecteurs le suivent aussi. <b>Position dans l'ordre de tabulation</b> dans Propriétés
du champ déplace un seul champ.</p>


<h2 id="sign">Signatures, mots de passe, caviardage</h2>
<p class="intro">Signez à la main ou avec un certificat, datez, masquez en noir ce qui ne doit pas être vu, et définissez des
mots de passe. Tout ceci se trouve dans le menu <b>Protéger</b> et dans l'onglet Protéger.</p>
<h3 id="sign-0">Signature manuscrite / initiales</h3>
<p class="shortcut">G / I</p>
<p class="where">Protéger &gt; Signer; Protéger &gt; Initiales; onglet Protéger &gt; Signer; onglet Accueil &gt;
Signer (Initiales sous sa flèche)</p>
<ol>
<li>Choisissez <b>Signer</b> (G) ou <b>Initiales</b> (I).</li>
<li>La première fois, configurez-la : dessinez-la ou chargez-en une image, avec un code PIN facultatif.</li>
<li>Cliquez à l'endroit voulu, ou <b>tracez un cadre</b> pour en choisir la taille : elle est placée aussi large que le cadre tracé
(la hauteur suit ses proportions).</li>
</ol>
<p>Ensuite, l'outil propre au mode souris (Main, Sélection, ou Modifier les objets en mode CAO) redevient
actif, pour que vous n'en placiez pas une deuxième par erreur.</p>
<ul>
<li><b>Alt+molette</b> sur la page avant le clic agrandit ou réduit la signature ou les initiales semi-transparentes, de 10 % par cran
(d'un quart à quatre fois la taille habituelle), et la barre du bas indique leur taille. Chacune garde sa propre taille,
dans tous les documents, jusqu'à la fermeture de KanzonasPDF.</li>
<li>Pour remplacer votre signature ou vos initiales plus tard, utilisez Fichier &gt; Préférences &gt; Vous &gt; Configurer ma signature... ou Configurer
mes initiales....</li>
<li>La taille utilisée pour un clic se règle dans Fichier &gt; Préférences &gt; Vous (2 in pour une signature et
0.75 in pour les initiales au départ).</li>
<li>Comme toute image de la page, une signature placée peut être déplacée ou supprimée avec Modifier les objets
(ou par Ctrl+Z juste après l'avoir placée).</li>
</ul>
<p>La première signature d'un document demande s'il faut aussi le protéger :</p>
<ul>
<li><b>Signer seulement</b> (Entrée) le laisse tel quel, ce dont la plupart des documents
signés ont besoin.</li>
<li><b>Protéger par mot de passe...</b> définit un mot de passe d'autorisations à
l'enregistrement, comme le fait à tout moment Protéger &gt; Propriétés de sécurité (mots de
passe et autorisations)....</li>
<li><b>Ne plus demander</b>, coché, supprime la question pour de bon ; Propriétés de sécurité
protège toujours un document quand vous le souhaitez.</li>
</ul>
<p><b>Ce qu'un mot de passe ne prouve pas :</b> un mot de passe d'autorisations demande aux
programmes PDF de ne pas autoriser de modifications, mais ne prouve pas que rien n'a changé.
Une signature faite avec Protéger &gt; Signer numériquement avec un certificat... le prouve.</p>
<h3 id="sign-1">Date</h3>
<p class="shortcut">Ctrl+;</p>
<p class="where">Protéger &gt; Date; onglet Protéger &gt; Signer</p>
<ol>
<li>Choisissez <b>Date</b>.</li>
<li>Cliquez à l'endroit où va la date du jour, par exemple à côté d'une signature ou dans le champ de date propre au
document.</li>
</ol>
<p>Avant le clic, la date du jour apparaît en transparence sous le pointeur, exactement là où le
clic l'écrit : le pointeur indique où commencent ses lettres, sur la ligne où elles reposent.</p>
<p>Elle est distincte de la signature, si bien qu'un formulaire qui imprime déjà une date n'en reçoit pas deux. Le format
(comme 10/08/2026 ou October 08, 2026) se règle dans Fichier &gt; Préférences &gt; Vous.</p>
<p>Dater un champ de formulaire (et signer un champ de signature ou d'initiales) fonctionne sur un formulaire protégé qui
autorise le remplissage des champs de formulaire et la signature.</p>
<h3 id="sign-2">Signature ou initiales à plusieurs endroits</h3>
<p class="where">Protéger &gt; Signature ou initiales à plusieurs endroits...; onglet Protéger &gt; Signer</p>
<p>Place vos initiales (ou votre signature) sur de nombreuses pages en une seule étape :</p>
<ul>
<li>sur toutes les pages, toutes sauf la première ou la dernière, ou les pages que vous indiquez ;</li>
<li>au même endroit que la dernière que vous avez placée, ou dans un coin (ou en bas au centre).</li>
</ul>
<h3 id="sign-3">Signer en tant que</h3>
<p class="where">Protéger &gt; Signer en tant que; onglet Protéger &gt; Signer (le bouton affiche le nom de la
personne qui signe)</p>
<p>Lorsque plusieurs personnes signent sur cet ordinateur (par exemple, vous et votre conjoint), chacune garde sa
propre signature, ses initiales et son code PIN.</p>
<ul>
<li>Signer en tant que liste tout le monde : choisissez qui signe maintenant. Signer, Initiales, les champs de signature, la signature à plusieurs endroits
et les espaces réservés utilisent ceux de cette personne.</li>
<li><b>Ajouter une personne...</b> demande un nom et signe en son nom ; sa signature et ses initiales sont configurées
la première fois qu'elle signe.</li>
<li><b>Personnes et leurs signatures...</b> ouvre Fichier &gt; Préférences &gt; Vous.</li>
</ul>
<p>Le code PIN de chaque personne est demandé une fois à chaque démarrage de l'application.</p>
<h3 id="sign-4">Ajouter un espace réservé de signature</h3>
<p class="where">Protéger &gt; Ajouter un espace réservé de signature; onglet Protéger &gt; Espaces réservés</p>
<ol>
<li>Choisissez <b>Ajouter un espace réservé de signature</b>.</li>
<li>Tracez des cadres là où doivent aller les signatures ou les initiales (choisissez lesquelles dans Propriétés).</li>
<li>Choisissez <b>Protéger &gt; Appliquer tous les espaces réservés de signature</b> : chacun est rempli avec votre signature
ou vos initiales enregistrées et la date.</li>
</ol>
<h3 id="sign-5">Signer numériquement avec un certificat</h3>
<p class="where">Protéger &gt; Signer numériquement avec un certificat...; onglet Protéger &gt; Signatures
numériques</p>
<p>Signe le document avec un certificat, avec un verrou facultatif contre les modifications (certifier). La
copie signée est enregistrée comme nouveau fichier et ouverte. Choisissez la provenance du certificat :</p>
<ul>
<li><b>Certificat stocké dans Windows</b> (Windows uniquement ; non proposé sous Linux ni macOS) : la liste
affiche les certificats de signature de votre magasin Personnel de Windows, les mêmes qu'utilisent Adobe Acrobat et
PDF-XChange Editor (ouvrez certmgr.msc &gt; Personnel &gt; Certificats pour les voir). Windows
effectue la signature, si bien que les certificats dont la clé ne peut pas être copiée, les cartes à puce et les jetons USB fonctionnent
aussi ; Windows demande le code PIN lorsque la clé en exige un. Pour y ajouter un fichier .pfx/.p12, double-cliquez dessus.
KanzonasPDF mémorise le dernier certificat utilisé.</li>
<li><b>Mon certificat personnel</b> : un certificat que KanzonasPDF crée pour vous la première fois. Il ne sert qu'à signer
des documents. Ce n'est pas une autorité de certification et il ne peut pas émettre d'autres certificats.</li>
<li><b>Fichier de certificat</b> : un fichier .pfx/.p12 fourni par une autorité de certification ou votre entreprise, avec
son mot de passe.</li>
</ul>
<p>Les fichiers signés s'ouvrent en lecture seule pour que la signature reste valide (un fichier dont les champs de signature sont
tous vides n'est pas signé et s'ouvre normalement).</p>
<ul>
<li><b>Protéger &gt; Détails de la signature numérique...</b> indique qui a signé et si la signature est toujours
valide.</li>
<li><b>Protéger &gt; Effacer toutes les signatures numériques...</b> les supprime (les champs vides restent).</li>
</ul>
<h3 id="sign-6">Horodater le document</h3>
<p class="where">Protéger &gt; Horodater le document...; onglet Protéger &gt; Signatures numériques</p>
<ol>
<li>Enregistrez d'abord vos modifications.</li>
<li>Choisissez <b>Protéger &gt; Horodater le document...</b> et choisissez un serveur d'horodatage (gratuit ; il nécessite
Internet).</li>
<li>Choisissez où enregistrer la copie horodatée.</li>
</ol>
<p>Obtient un horodatage de confiance auprès d'un serveur d'horodatage gratuit sur Internet, prouvant que le fichier existait, inchangé,
à ce moment-là. Il est enregistré comme nouvelle copie, qui s'ouvre ensuite.</p>
<h3 id="sign-7">Caviardage</h3>
<p class="shortcut">Maj+R</p>
<p class="where">Protéger &gt; Caviardage (aussi Document &gt; Caviardage); onglet Protéger &gt;
Caviarder</p>
<ol>
<li>Marquez des zones avec l'outil <b>Caviarder (marquer du texte ou une zone)</b>, ou trouvez du texte avec <b>Rechercher et
caviarder...</b>.</li>
<li>Sélectionnez, déplacez et redimensionnez les marques de caviardage selon les besoins.</li>
<li>Appliquez-les : <b>Appliquer les caviardages sélectionnés</b> n'applique que celles qui sont sélectionnées, <b>Appliquer les
caviardages...</b> les applique toutes.</li>
</ol>
<p><b>L'application supprime, elle ne se contente pas de recouvrir :</b></p>
<ul>
<li>le texte, les images et les dessins vectoriels sous une marque ;</li>
<li>tout <b>champ de formulaire ou annotation</b> qu'une marque chevauche (ils gardent leur propre copie du texte). Un champ
supprimé ne laisse rien de lui dans le fichier, et un champ calculé qui l'utilisait est recalculé
sans lui (compté comme vide), si bien qu'un total ne trahit pas un prix caviardé ; un champ calculé
caviardé n'est pas recalculé à partir des champs restants ;</li>
<li>un tracé vectoriel qui touche une marque, au-delà du cadre, y compris sa partie à l'extérieur ;</li>
<li>la vignette d'une page caviardée et la copie privée de la page que certains programmes (Illustrator) conservent
dans le fichier ;</li>
<li>dans un passage balisé (les mots conservés une seconde fois comme ActualText, pour la lecture et la copie) qu'une marque
recouvre même en partie, cette copie de ses mots.</li>
</ul>
<p>L'application nettoie aussi les métadonnées, les pièces jointes, le texte masqué, les scripts et les données privées de ces programmes,
sauf si vous désactivez cette option dans la confirmation (la case est cochée au départ).</p>
<p><b>Rechercher et caviarder</b> marque le texte sur les pages, y compris là où un calque masqué le contient
ou là où la page est rognée. La commande le trouve aussi là où aucun cadre ne peut aller :</p>
<ul>
<li>les champs de formulaire (valeurs, options de liste, info-bulles et noms, y compris ceux de champs sans page) ;</li>
<li>les liens (adresses web et e-mail) et les notes de liens ;</li>
<li>les notes des annotations (y compris leur texte mis en forme) ;</li>
<li>les titres et adresses web des signets ;</li>
<li>les propriétés du document (y compris celles propres à un programme) ;</li>
<li>le texte de remplacement des PDF balisés, les étiquettes de page, les noms de calques, les noms de destinations et le titre qu'une
table des matières mémorise.</li>
</ul>
<p>À l'application, les champs, liens, tampons et fichiers joints qui le contiennent sont supprimés (ainsi qu'un formulaire
XFA qui le contient : ses champs ordinaires restent). Dans les notes et commentaires (qui restent), les signets et
les propriétés (et ces autres emplacements), il est remplacé par [redacted].</p>
<p>Si le texte ne figure qu'à ces endroits, Rechercher et caviarder indique où il l'a trouvé (les champs,
notes, liens, signets et propriétés, et combien d'autres emplacements du fichier, comme les noms de calques,
adresses web, données de formulaire et texte de remplacement) et propose de le supprimer immédiatement.</p>
<p>Une <b>légende</b> est redessinée à partir des annotations restantes, dans la même étape : ses lignes ne montrent plus
ce qui a été caviardé, et le texte de son titre est remplacé par [redacted] (un cadre tracé sur une légende
la supprime).</p>
<p class="tip">Vérifiez le résultat avant de partager ; l'annulation fonctionne jusqu'à la fermeture du fichier.</p>
<h3 id="sign-8">Nettoyer le document</h3>
<p class="where">Protéger &gt; Nettoyer le document...; onglet Protéger &gt; Sécurité</p>
<p>Supprime les données masquées que vous choisissez :</p>
<ul>
<li>les informations du document (avec les données privées que certains programmes, comme Illustrator, conservent dans le
fichier) ;</li>
<li>les scripts, y compris ceux d'autres actions (multimédia), les liens javascript: et les scripts d'un formulaire
XFA (les champs de formulaire ordinaires restent) ;</li>
<li>les fichiers joints, le texte masqué, les liens et les commentaires ;</li>
<li><b>les commentaires et annotations hors de la page</b> (conservés dans l'espace de travail : seul KanzonasPDF
les affiche, ils sont donc cochés pour être supprimés) ;</li>
<li>les données de formulaire (avec un formulaire XFA, qui conserve les données une seconde fois ; ses champs ordinaires restent) ;</li>
<li>les vignettes.</li>
</ul>
<h3 id="sign-9">Propriétés de sécurité (mots de passe et autorisations)</h3>
<p class="where">Protéger &gt; Propriétés de sécurité (mots de passe et autorisations)...; onglet Protéger
&gt; Sécurité</p>
<p>Protège le document par un chiffrement AES-256. Les modifications prennent effet à l'enregistrement. Cliquer sur OK
sans qu'aucune des deux cases soit cochée sur un document protégé demande confirmation avant d'en retirer la protection.</p>
<ul>
<li><i>Mot de passe d'ouverture :</i> personne ne peut lire le fichier sans lui. Une vraie protection ; si vous l'oubliez,
le fichier ne peut pas être récupéré.</li>
<li><i>Mot de passe des autorisations :</i> choisissez ce que les autres peuvent faire (imprimer, copier, commenter, remplir des formulaires,
modifier le contenu, modifier les pages). Acrobat, PDF-XChange, Bluebeam et cette application le respectent, mais certains
outils gratuits l'ignorent : ne vous y fiez donc pas pour des secrets.</li>
<li><i>Formulaires remplis :</i> lorsque <b>Remplissage des champs de formulaire et signature</b> n'est pas autorisé, les
champs du formulaire passent aussi immédiatement en lecture seule (Ctrl+Z annule l'opération), ce que tous les lecteurs PDF
respectent, navigateurs web compris, si bien que les réponses ne peuvent pas être modifiées. Sur un formulaire déjà rempli, ou
lorsque vous protégez un document que vous venez de signer, cette case est décochée au départ ; cochez-la pour distribuer un formulaire
que d'autres rempliront. Autoriser à nouveau le remplissage des formulaires, ou Supprimer la sécurité, déverrouille les champs verrouillés
de cette façon (les champs qui étaient déjà en lecture seule le restent). KanzonasPDF ne remplit pas non plus les champs en lecture
seule.</li>
<li><i>Stratégies :</i> enregistrez vos réglages habituels sous forme de stratégie nommée (les mots de passe ne sont jamais enregistrés).</li>
</ul>
<p><b>Protéger &gt; Supprimer la sécurité</b> retire la protection (il faut le mot de passe des autorisations).
<b>Protéger &gt; Déverrouiller avec un mot de passe...</b> vous permet de modifier un fichier restreint, et accepte le
mot de passe des autorisations d'un fichier qui permet déjà la modification, pour que sa protection puisse être changée.
Propriétés de sécurité et Supprimer la sécurité demandent d'abord ce mot de passe lorsque le fichier en a un.</p>
<p>Un fichier protégé contre les modifications s'ouvre sans message (le titre de la fenêtre indique [protégé]
et la barre d'état en donne la raison) ; une tentative de modification l'explique et renvoie à Déverrouiller avec un
mot de passe.</p>
<p class="tip">Les signatures numériques et les horodatages ne peuvent pas encore être ajoutés à un PDF protégé par mot de passe :
retirez la sécurité, signez la version finale, et n'ajoutez pas de mot de passe ensuite (cela
invaliderait la signature).</p>
<h3 id="sign-10">L'enregistrement conserve la protection</h3>
<p>Un fichier protégé par mot de passe reste protégé lorsque vous enregistrez vos modifications, exactement comme il l'était : le
même chiffrement, le même mot de passe d'ouverture, le même mot de passe des autorisations et les mêmes restrictions, même si vous ne connaissez pas le
mot de passe des autorisations. (Ce n'est que dans le cas rare où la protection ne peut pas être reportée que
KanzonasPDF demande les mots de passe d'origine.)</p>
<p>Utilisez Propriétés de sécurité (une nouvelle protection utilise AES-256) ou Supprimer la sécurité pour modifier la protection
volontairement.</p>
<h3 id="sign-11">L'enregistrement conserve les signatures</h3>
<p>Un fichier signé numériquement que vous n'avez pas modifié est enregistré comme une copie exacte (Enregistrer ou Enregistrer sous), si bien que ses
signatures restent valides. Ce n'est qu'après « Modifier quand même » que l'enregistrement le modifie, et la signature ne se
valide alors plus.</p>


<h2 id="audit-fixes">Protection et modification sûre</h2>
<p class="intro">Comment le caviardage, l'enregistrement, l'impression et les autorisations d'un document gardent privé ce qui doit
l'être.</p>
<h3 id="audit-fixes-redaction">Caviardage et Rechercher et caviarder</h3>
<p class="where">Protéger &gt; Caviardage; Document &gt; Caviardage</p>
<p>Appliquer les caviardages supprime tout tracé vectoriel touchant une marque, même la partie de ce tracé située hors
du cadre. L'application nettoie aussi les métadonnées, les pièces jointes, le texte masqué et les scripts, sauf si vous désactivez
cette option.</p>
<p>Rechercher et caviarder remplace le texte par [redacted] dans les notes et commentaires (ils sont réécrits
entièrement, si bien qu'aucune copie du texte ne reste dans leur apparence ni dans leurs données privées) et supprime complètement les tampons,
images et fichiers joints qui le contiennent, y compris les données privées et les
apparences des tampons.</p>
<p>Rechercher et caviarder n'examine que le texte des annotations que l'on voit (commentaires, libellés de tampons, noms
et dates), pas leurs couleurs ni leurs formes, si bien que caviarder un mot comme « fill » ne supprime pas
d'annotations sans rapport.</p>
<p class="tip">Vérifiez le résultat avant de partager.</p>
<h3 id="audit-fixes-saving">Enregistrer un PDF protégé</h3>
<p>L'enregistrement de modifications dans un PDF déjà protégé conserve sa propre protection exactement comme elle était : le même
mot de passe d'ouverture, le même mot de passe des autorisations et les mêmes autorisations, sans qu'aucun mot de passe soit nécessaire. Ainsi, un formulaire verrouillé
par un mot de passe des autorisations que vous ne connaissez pas peut tout de même être rempli et enregistré, et reste verrouillé.
(Ce n'est que dans le cas rare où la protection ne peut pas être reportée que KanzonasPDF demande les mots de passe
d'origine ; une demande échouée ou annulée laisse le fichier existant intact.)</p>
<ul>
<li>Les documents nouvellement protégés sont exclus des sauvegardes automatiques, et une copie de récupération existante
est supprimée lorsque la protection est ajoutée.</li>
<li>Chaque copie de récupération a sa propre identité unique, même pour des fichiers portant le même nom.</li>
</ul>
<h3 id="audit-fixes-print">Imprimer</h3>
<p class="shortcut">Ctrl+P</p>
<p class="where">Fichier &gt; Imprimer...; onglet Imprimer; la barre d'outils (les icônes à gauche des onglets
du ruban)</p>
<p><b>Imprimer</b> ouvre la fenêtre d'impression de KanzonasPDF avec un aperçu de chaque feuille telle qu'elle sera imprimée. Utilisez
les flèches sous l'aperçu pour voir chaque feuille. Dans cette fenêtre, choisissez :</p>
<ul>
<li>l'imprimante et le nombre de copies ;</li>
<li>les pages : Toutes, Page actuelle, ou une liste comme 1-3, 5 ;</li>
<li>l'orientation : Automatique fait pivoter chaque feuille pour l'adapter à sa page ;</li>
<li>la taille : Ajuster au papier, Taille réelle (qui ne réduit que les pages trop grandes) ou
Échelle personnalisée ;</li>
<li><b>Échelle personnalisée</b> : la page s'imprime exactement au pourcentage saisi à côté de la
taille, comme 100 % (sa taille réelle), 99,5 % ou 101 %, centrée et jamais ajustée, pour qu'un
plan ou un gabarit garde son échelle. Ce qui ne tient pas sur le papier est coupé, comme le montre
l'aperçu ;</li>
<li><b>Papier</b> : les formats de papier de l'imprimante (sans imprimante, les formats de bureau et les formats de dessin ANSI et
Architect) ; <b>Mise en page...</b> règle les marges ;</li>
<li>si les annotations et les champs de formulaire s'impriment ;</li>
<li><b>Lignes fines foncées</b> (activé sauf si vous le désactivez) : chaque ligne s'imprime avec une épaisseur d'au moins 0.15 pt et
en trait plein, pour que les filets fins des dessins ne sortent ni pâles ni interrompus ; désactivé, les lignes s'impriment exactement aussi
fines qu'elles le sont ;</li>
<li><b>Traits de coupe</b> (voir <a href="#printprod">Production d'impression</a>) ;</li>
<li><b>Annotations hors des pages</b> (proposé uniquement lorsqu'une page a des annotations à côté d'elle, dans le gris) :
<b>Les omettre</b> (seule la page s'imprime, comme dans tous les programmes PDF), <b>Sur la même feuille</b>
(la feuille englobe la page et ce qui est à côté, si bien que la page s'imprime plus petite ; en Échelle personnalisée, elle garde son échelle et ce qui ne tient pas est coupé), ou <b>Sur une feuille
supplémentaire après la page</b> (la page s'imprime à sa taille, si bien qu'un dessin reste à l'échelle, et la feuille suivante
la montre en pâle avec ce qui est à côté à sa place).</li>
</ul>
<p>Chaque document mémorise les réglages de sa dernière impression (imprimante, papier, copies, pages et le
reste) et ouvre la fenêtre Imprimer avec ceux-ci.</p>
<p class="tip"><b>Une imprimante qui imprime un peu trop petit ou trop grand</b> : imprimez une règle
ou une longueur connue en Échelle personnalisée à 100 %, mesurez-la et changez l'échelle pour
compenser l'écart (1 % trop court : imprimez à 101 %).</p>
<p>Les pages s'impriment à la résolution de l'imprimante jusqu'à 600 ppp, rendues une bande à la fois, si bien que même les grands
dessins s'impriment nets sans utiliser beaucoup de mémoire. Les annotations et les champs de formulaire suivent leur propre réglage
d'impression, comme dans Acrobat : un élément conçu pour s'afficher uniquement à l'écran ne s'imprime pas, et un élément conçu pour s'imprimer sans
s'afficher à l'écran s'imprime.</p>
<p>Pendant l'impression, une petite fenêtre indique la page en cours ; <b>Annuler</b> dans cette fenêtre arrête la
tâche.</p>
<h3 id="audit-fixes-permissions">Ce que permettent les autorisations</h3>
<ul>
<li>Copier, extraire et exporter nécessitent l'autorisation de copie, tout comme Combiner des fichiers et
Insérer des pages depuis un fichier pour chaque PDF dont ils prennent des pages : un PDF qui n'autorise pas la copie est
refusé, sauf si vous saisissez son mot de passe des autorisations (propriétaire) lorsqu'il est demandé.</li>
<li>Imprimer nécessite l'autorisation d'impression et utilise au plus 150 ppp lorsque l'impression haute qualité est
interdite.</li>
<li>Le remplissage des formulaires et l'ajout d'annotations respectent leurs autorisations distinctes : signer ou dater un champ de
formulaire ne nécessite que <b>Remplissage des champs de formulaire et signature</b>, tandis que placer une signature ou la date
ailleurs sur la page modifie la page.</li>
<li>Un formulaire qui n'a que des champs de signature vides n'est pas signé ; il s'ouvre donc pour être rempli même lorsqu'il
est protégé.</li>
</ul>
<h3 id="audit-fixes-other">Aplatir, export Excel et OCR</h3>
<ul>
<li>L'aplatissement des pages sélectionnées préserve les étiquettes de page, les liens sortants (et ce qui relie un lien à son
soulignement et à ses mots) et l'étalonnage des dessins.</li>
<li>Aplatir laisse sous forme de marques les marques de caviardage qui ne sont pas encore appliquées.</li>
<li>L'export Excel écrit le texte du PDF comme texte littéral de cellule, y compris le texte commençant par un signe
égal.</li>
<li>L'OCR désactive la télémétrie d'ONNX Runtime avant de créer les sessions de reconnaissance.</li>
</ul>


<h2 id="document">Outils de document</h2>
<p class="intro">Reconnaître le texte des numérisations, ajouter des en-têtes, des filigranes et des
arrière-plans aux pages, enregistrer des copies plus petites ou d'archivage, comparer des révisions
et exporter.</p>
<h3 id="document-0">Reconnaître le texte (OCR)</h3>
<p class="where">Outils &gt; Reconnaître le texte (OCR)...; onglet Pages &gt; Convertir</p>
<ol>
<li>Choisissez les <b>pages</b> : toutes, la page active ou une liste telle que 1-3, 7.</li>
<li>Choisissez s'il faut <b>ignorer les pages qui contiennent déjà du texte</b> (activé par défaut,
pour que le texte ne soit pas dupliqué).</li>
<li>Choisissez la <b>précision</b> (ci-dessous).</li>
</ol>
<p>Rend les pages numérisées interrogeables et sélectionnables. Chaque lettre lue est inscrite dans la page, si bien que Rechercher la trouve.</p>
<p>Les niveaux de précision :</p>
<ul>
<li><b>Rapide</b> (150 ppp) : numérisations propres avec un texte de taille normale.</li>
<li><b>Normale</b> (300 ppp).</li>
<li><b>Élevée</b> (400 ppp, et toutes les orientations sont vérifiées) : petits caractères,
numérisations de mauvaise qualité et pages couchées ou à l'envers ; la plus lente.</li>
<li><b>Automatique</b> (la valeur par défaut) : lit chaque page rapidement et ne la refait en
résolution Élevée que si le texte obtenu est petit ou peu net.</li>
</ul>
<p>Une précision plus haute prend plus de temps, et la reconnaissance ne rend jamais une
numérisation plus nette qu'elle n'a été numérisée (cela ne ferait qu'ajouter du flou) : sur une
numérisation à 200 ppp, Normale et Élevée lisent donc à 200 ppp. Votre choix est mémorisé.</p>
<p><b>Langues :</b> la reconnaissance lit les langues écrites en lettres latines, avec leurs accents (anglais, espagnol, français, allemand, italien, portugais, néerlandais, langues nordiques, polonais, tchèque, hongrois...), le chinois et les kana japonais ; le grec et le turc en partie seulement, et ni le cyrillique, ni le coréen, ni l'arabe.</p>
<p>Une page est lue une mosaïque à la fois, chacune n'étant dessinée qu'au moment où elle est lue :
même une feuille de 42 x 30 pouces en Élevée demande donc à peu près autant de mémoire qu'une page
au format Letter. La mémoire utilisée par l'OCR est rendue au système une fois le travail terminé,
et celle du moteur OCR lui-même (environ 65 Mo) deux minutes après la dernière page lue.</p>
<p>Quelle que soit la précision, une page numérisée à l'envers est détectée et lue remise à
l'endroit, et les lignes à l'envers ou verticales sur la page reçoivent leur texte à
l'emplacement de leurs lettres, afin que Rechercher et Rechercher et caviarder portent sur les bons
mots.</p>
<p>Les mots que le moteur colle les uns aux autres (il lit souvent une ligne de majuscules comme
GENERALNOTES) retrouvent leurs espaces d'après les écarts qui les séparent sur la numérisation,
afin que Rechercher, la copie et l'exportation vers Word voient des mots distincts. Les espaces que
le moteur a bien lus sont toujours conservés.</p>
<p class="tip">Modifier le texte change ensuite les mots de la numérisation dans une police
correspondante (voir <a href="#edittext">Modifier le texte propre au PDF</a>), et l'exportation
vers Word en fait des paragraphes et des tableaux (voir <a href="#document-8">Exporter</a>).</p>
<h3 id="document-1">Caviardage</h3>
<p class="shortcut">Maj+R</p>
<p class="where">Document &gt; Caviardage; Protéger &gt; Caviardage</p>
<p>L'outil Caviarder (marquer du texte ou une zone) ou Rechercher et caviarder marque des zones ;
Appliquer les caviardages supprime définitivement ce qui se trouve dessous. Un tracé vectoriel qui
touche une marque est supprimé au-delà du cadre. L'application nettoie les métadonnées, les pièces
jointes, le texte masqué et les scripts, sauf si vous désactivez cette option. Les détails se
trouvent dans <a href="#sign-7">Caviardage</a>.</p>
<p class="tip">Vérifiez le résultat avant de partager le document.</p>
<h3 id="document-2">En-tête et pied de page, numéros de page, Bates</h3>
<p class="where">Document &gt; En-tête et pied de page, numéros de page, Bates...; Document &gt;
Filigrane...; onglet Pages &gt; Document (Filigrane sous la flèche d'En-tête et pied de page)</p>
<p>Un en-tête, un pied de page ou un <b>Filigrane</b> peut être dans n'importe quelle langue :
arabe, persan ou hébreu (écrits de droite à gauche, lettres liées), chinois, grec, russe... Ses
polices sont incorporées au PDF, et son texte se copie et se recherche tel qu'il a été saisi.</p>
<p>Il en va de même pour les noms et les notes que Comparer des documents écrit sur ses pages et
dans son récapitulatif.</p>
<h3 id="document-compress">Compresser (enregistrer une copie plus petite)</h3>
<p class="where">Document &gt; Compresser (enregistrer une copie plus petite)...; onglet Pages &gt; Document</p>
<p><b>Compresser (enregistrer une copie plus petite)</b> demande la qualité des images :</p>
<ul>
<li><b>Même qualité (images non réduites)</b> conserve les pixels de chaque image tels
quels.</li>
<li>Les trois autres choix (150, 100 et 72 ppp) ramènent à cette résolution les images plus nettes
que cela.</li>
</ul>
<p>Chaque choix réduit une image à la partie qui en est visible : une image affichée seulement en
partie (une feuille numérisée collée dans un cadre, comme pouvaient l'être les captures collées
par les versions antérieures de KanzonasPDF) ne garde que les pixels situés dans le cadre, copiés à
l'identique, si bien que la copie est plus petite et s'affiche plus vite. Une image également
utilisée par une annotation ou un motif est laissée entière.</p>
<p>La copie plus petite conserve la protection par mot de passe du document (mot de passe
d'ouverture, autorisations), ou la protection définie dans Propriétés de sécurité et pas encore
enregistrée.</p>
<p>Une fois l'opération terminée, le message indique les tailles avant et après et ce qui occupe
les octets de la copie : les images (les plus volumineuses, avec leur taille en pixels et leur
résolution), les polices, le dessin et le texte des pages, les pièces jointes et tout le reste,
puis demande s'il faut ouvrir la copie plus petite tout de suite.</p>
<h3 id="document-flatten">Aplatir</h3>
<p class="where">Document &gt; Aplatir...; Outils &gt; Aplatir...; onglet Pages &gt; Convertir</p>
<p><b>Aplatir</b> intègre définitivement à la page les annotations, les champs de formulaire ou
les deux. Ils ont le même aspect, mais aucun programme PDF ne les reconnaît plus comme des
annotations ou des champs.</p>
<ul>
<li><b>Annotations et champs de formulaire</b> : tous les commentaires et les annotations, et ce
qui a été saisi, coché ou choisi dans le formulaire.</li>
<li><b>Champs de formulaire seulement (les annotations restent des annotations)</b> : les réponses
du formulaire font partie de la page, et les commentaires et les annotations restent
modifiables. Pour envoyer un formulaire rempli dont les réponses ne peuvent plus être changées
dans le formulaire.</li>
<li><b>Pages</b> : toutes les pages, ou la page actuelle seulement. Avec la page actuelle
seulement, les champs des autres pages restent remplissables.</li>
</ul>
<p><b>Les marques de caviardage</b> pas encore appliquées ne sont jamais aplaties : il demande
s'il faut d'abord les appliquer ou les garder comme marques.</p>
<p><b>L'annulation</b> fonctionne jusqu'à la fermeture du fichier. Si vous risquez de remplir à
nouveau le formulaire, gardez d'abord une copie (Fichier &gt; Enregistrer sous...).</p>
<p><b>Commentaires et annotations seulement</b>, avec le formulaire toujours remplissable :
<a href="#review-10">Aplatir les commentaires</a>. Cette section explique aussi pourquoi aplatir
n'est pas un verrou.</p>
<p><b>Plusieurs fichiers</b> : Outils &gt; Traitement par lots..., étape Aplatir les champs de
formulaire (voir <a href="#batch-1">Étapes</a>).</p>
<h3 id="document-3">Enregistrer en PDF/A</h3>
<p class="where">Fichier &gt; Enregistrer en PDF/A...</p>
<p>Enregistre une copie d'archivage conforme à PDF/A-2b (ISO 19005-2, niveau B), la norme qui
garantit qu'un document reste lisible et garde le même aspect pendant des décennies, souvent exigée
par les tribunaux, les administrations et les services d'archives. Dans la copie :</p>
<ul>
<li>toutes les polices sont incorporées (une police standard qui ne l'est pas, comme Helvetica,
Times, Courier, Symbol et ZapfDingbats, ou Arial, Times New Roman et Courier New, qui sont affichées
avec elles, est incorporée à partir des propres copies de KanzonasPDF, les polices mêmes avec
lesquelles il les affiche, si bien que le texte a exactement le même aspect et les mêmes mesures
qu'avant) ;</li>
<li>les couleurs sont définies par un profil de couleur (un mode de sortie sRGB, et un profil CMJN
pour les couleurs CMJN) ;</li>
<li>les métadonnées indiquent qu'il s'agit d'un PDF/A, avec le titre, l'auteur, l'objet et les
mots-clés identiques dans les propriétés du document et les métadonnées XMP ;</li>
<li>il n'y a ni JavaScript ni action qui lance un programme, lit un média ou s'exécute toute seule
(les liens vers des pages et des adresses web restent) ;</li>
<li>chaque commentaire et chaque annotation a sa propre apparence et est défini pour l'impression,
et les annotations masquées sont supprimées (PDF/A affiche toutes les annotations, une annotation
masquée apparaîtrait donc) ;</li>
<li>les champs de formulaire sont dessinés (au lieu d'être laissés à la visionneuse) et perdent
leurs actions ;</li>
<li>les paramètres de calques reçoivent un nom ;</li>
<li>les fonctions de transfert, les modes de fusion inconnus, le lissage des images agrandies, la
compression LZW (y compris celle des images écrites dans le contenu d'une page) et les versions de
PDF supérieures à 1.7 sont remplacés par ce que PDF/A autorise, sans changer l'aspect des
pages.</li>
</ul>
<p>Les <b>fichiers joints</b> restent : s'ils sont tous eux-mêmes des fichiers PDF/A, la copie est
au format PDF/A-2b ; sinon, elle est au format PDF/A-3b, la partie de la norme qui autorise
n'importe quel fichier joint (chacun est alors répertorié comme fichier associé au document, avec
son type).</p>
<p>Les <b>signatures numériques</b> sont supprimées (les champs restent, vides) : la copie est un
nouveau fichier, dans lequel elles ne pourraient pas être valides ; signez la copie si elle doit
porter une signature.</p>
<p>Un document <b>protégé par mot de passe</b> ne peut pas être enregistré en PDF/A (une archive
doit s'ouvrir sans mot de passe) : supprimez d'abord sa sécurité (Protéger &gt; Supprimer la
sécurité).</p>
<p>Le nom proposé est celui du document suivi de _PDFA. Comme après Enregistrer sous, l'onglet
affiche ensuite la copie (les modifications non enregistrées s'y trouvent ; le fichier d'origine
reste tel quel), et une fenêtre indique ce qui a été modifié et répertorie ce qui n'a pas pu être
corrigé, chaque élément avec sa page.</p>
<h3 id="document-4">Vérifier PDF/A</h3>
<p class="where">Fichier &gt; Vérifier PDF/A...</p>
<p>Répertorie, par type, ce qui empêche le document, dans son état actuel, d'être un PDF/A, chaque
élément avec sa page (double-cliquez sur une ligne pour y aller) et en indiquant si Enregistrer en
PDF/A le corrige ; un bouton de cette fenêtre l'enregistre en PDF/A. Ce qui ne peut pas être
corrigé :</p>
<ul>
<li>une police qui n'est pas incorporée et qui n'est pas l'une des polices standard (recréez le PDF
avec ses polices incorporées) ;</li>
<li>une police standard dont les largeurs de caractères dans le fichier diffèrent de celles de la
police standard ;</li>
<li>une page de plus de 200 pouces ou de moins de 3 points ;</li>
<li>du PostScript, des parties conservées dans d'autres fichiers ou une compression
inhabituelle ;</li>
<li>un texte de plus de 32 767 octets (un très long commentaire) ;</li>
<li>des instructions de dessin imbriquées sur plus de 28 niveaux.</li>
</ul>
<p class="tip">Il vérifie les exigences courantes de PDF/A-2b (et de PDF/A-3b pour un fichier qui
se déclare comme tel), pas toutes : pour une validation formelle, utilisez <b>veraPDF</b>, gratuit,
de la PDF Association (verapdf.org).</p>
<h3 id="document-props">Propriétés du document...</h3>
<p class="where">Fichier &gt; Propriétés du document...</p>
<p>Affiche le titre, l'auteur, l'objet et les mots-clés du document, que vous pouvez modifier,
ainsi que des informations sur le fichier.</p>
<p><b>Titre</b>, <b>Auteur</b>, <b>Objet</b> et <b>Mots-clés</b> sont ce que les bibliothèques de
documents, les gestionnaires de fichiers et les moteurs de recherche affichent pour le fichier et
ce dans quoi ils recherchent. Séparez les mots-clés par des virgules.</p>
<p><b>OK</b> les modifie en une seule étape, qu'Annuler défait. Enregistrer les écrit dans le
fichier, avec la date de leur modification.</p>
<p><b>Remplir</b> suggère un titre tiré du titre de la première page (ou du nom du
fichier), votre nom comme auteur (celui d'Édition &gt; Nom d'auteur des annotations) et le type
de document comme mot-clé. Rien n'est enregistré avant que vous cliquiez sur OK.</p>
<p><b>Ce qu'il modifie</b> :</p>
<ul>
<li><b>Une case vide</b>, ou contenant une valeur vide de sens mise par un programme (Untitled,
« Microsoft Word - Document1.docx », Administrator), reçoit la suggestion, marquée Suggéré.</li>
<li><b>Une case qui a sa propre valeur</b> la garde, avec la suggestion en dessous : cliquez
dessus pour l'utiliser.</li>
<li><b>Mots-clés</b> : le type de document s'ajoute aux mots-clés déjà présents.</li>
</ul>
<p><b>Types de document</b> : facture, reçu, bon de commande, devis, relevé, contrat, lettre,
carte de visite, plan et formulaire, reconnus d'après les mots des premières pages et la taille
de la page (une carte de visite par sa taille, un ticket de caisse par sa page étroite, un plan
par sa grande feuille). Si ce n'est pas clair, aucun n'est suggéré. Une numérisation a d'abord
besoin de son texte (Outils &gt; Reconnaître le texte (OCR)...).</p>
<p>Un fichier peut contenir ses propriétés deux fois : dans ses informations de document et dans
ses métadonnées XMP (un fichier PDF/A y est tenu). Les deux sont modifiées, si bien qu'elles disent
toujours la même chose.</p>
<p>En dessous : le nom, le dossier et la taille du fichier, ses pages et la taille de la première
page, sa version de PDF, le programme avec lequel il a été créé (<b>Application</b>) et celui qui a
écrit le PDF (<b>Producteur PDF</b>), ses dates de création et de dernière modification, sa
protection, s'il se déclare PDF/A et s'il est balisé pour les lecteurs d'écran.</p>
<p>Pour les modifier dans de nombreux fichiers à la fois, utilisez l'étape Définir les propriétés
du document du <a href="#batch-properties">Traitement par lots</a>.</p>
<p class="tip">Un PDF protégé contre les modifications affiche ses propriétés mais ne permet pas de
les modifier.</p>
<h3 id="document-5">Comparer des documents...</h3>
<p class="where">Fichier &gt; Comparer des documents...; Document &gt; Comparer des documents...; onglet Pages
&gt; Document</p>
<ol>
<li>Choisissez la révision antérieure (si elle est protégée par mot de passe, KanzonasPDF demande
son mot de passe).</li>
<li>Choisissez la méthode de comparaison. La méthode adaptée est choisie pour vous (le texte quand
les deux documents ont une couche de texte sur la plupart des pages) ; vous pouvez choisir l'une ou
l'autre.</li>
</ol>
<p><b>Texte, mot à mot</b> convient à tout ce qui se recompose (lettres, cahiers des charges,
permis, rapports) : les mots des deux documents sont comparés dans l'ordre de lecture, si bien
qu'un texte simplement descendu d'une ligne ou d'une page n'est pas une modification.</p>
<ul>
<li>Le résultat est une copie de ce document où les mots ajoutés sont surlignés en bleu, avec une
marque rouge là où des mots de l'ancien ont été supprimés (le commentaire de la marque indique
lesquels) et un cadre autour de chaque image ajoutée, supprimée ou redimensionnée.</li>
<li>Chaque modification est une annotation dont le commentaire indique ce qui a changé (« Avant :
July 13  |  Maintenant : draft »), répertoriée dans la Liste des annotations.</li>
<li>Une page de récapitulatif à la fin les répertorie toutes, une modification répétée sur chaque
page (un en-tête) une seule fois avec ses pages.</li>
<li>Un paragraphe déplacé compte comme supprimé à un endroit et ajouté à l'autre.</li>
<li>Une page numérisée sans couche de texte n'est comparée que comme image (lancez d'abord l'OCR
sur les deux documents pour comparer ses mots).</li>
</ul>
<p><b>Dessins, superposés</b> convient aux plans et aux feuilles : un nouveau document superpose les
deux sur chaque page : rouge = seulement dans l'ancien, bleu = seulement dans celui-ci, gris =
inchangé, chaque zone modifiée étant entourée d'un nuage et répertoriée dans la Liste des
annotations.</p>
<ul>
<li>Si le dessin s'est déplacé sur la feuille entre les révisions (retracé avec une autre marge,
par exemple), les pages sont d'abord alignées, pour que seules les vraies modifications
apparaissent ; le haut de la page indique de combien il s'est déplacé.</li>
<li>Une révision tracée sur un autre format de papier (une feuille 24x36 et son tirage 11x17) est
d'abord mise à l'échelle de l'ancienne, avec une certaine tolérance pour les traits plus épais
d'un tirage réduit, et le haut de la page l'indique.</li>
</ul>
<p class="tip">Deux tirages du même dessin ne doivent alors montrer aucune modification ; si un
résultat présente des modifications partout, les deux fichiers ne sont pas le même dessin à la même
échelle.</p>
<h3 id="document-6">Supprimer les filigranes...</h3>
<p class="where">Document &gt; Supprimer les filigranes...</p>
<p>Retire les filigranes de la page active, de toutes les pages ou de pages telles que 1-3, 7.
Ctrl+Z annule l'opération. Il trouve :</p>
<ul>
<li>les filigranes ajoutés avec Document &gt; Filigrane ;</li>
<li>ceux ajoutés par des applications qui les marquent comme filigranes (Adobe Acrobat, PDF-XChange
et d'autres) ;</li>
<li>les annotations de filigrane.</li>
</ul>
<p class="tip">Un « filigrane » qui n'est qu'un texte ordinaire ou une image dans la page ne peut
pas être distingué du reste de la page ; supprimez-le avec Effacer le contenu ou Modifier les
objets.</p>
<h3 id="document-7">Arrière-plan...</h3>
<p class="where">Document &gt; Arrière-plan...; onglet Pages &gt; Document, sous la flèche d'En-tête
et pied de page</p>
<p>Place l'un des éléments suivants derrière tout le contenu de la page, avec l'opacité de votre
choix :</p>
<ul>
<li>une <b>couleur unie</b> ;</li>
<li>un <b>dégradé</b> : deux couleurs, de haut en bas, de bas en haut, de gauche à droite ou en
diagonale ;</li>
<li>une <b>image</b> : Ajuster, Remplir, Étirer à la page ou Centrer à sa taille réelle.</li>
</ul>
<p>Appliquez-le à la page active, à toutes les pages ou à des pages telles que 1-3, 7. Il est
enregistré dans le fichier, donc tout le monde le voit, et il n'est pas pris pour du texte. Ajouter
un arrière-plan à une page qui en a déjà un le remplace.</p>
<p><b>Document &gt; Supprimer l'arrière-plan...</b> le retire de la page active, de toutes les pages
ou des pages que vous indiquez ; Ctrl+Z annule l'une ou l'autre opération.</p>
<p class="tip">Un arrière-plan ne peut pas transparaître à travers une page numérisée, car la
numérisation est une image qui couvre toute la page ; utilisez un Filigrane pour ces pages.</p>
<h3 id="document-8">Exporter</h3>
<p class="where">Fichier &gt; Exporter vers</p>
<ul>
<li>Microsoft Word (.docx), Microsoft Excel (.xlsx), Microsoft PowerPoint (.pptx) ;</li>
<li>Dessin AutoCAD (.dxf) ;</li>
<li>Images (PNG), Images (JPEG) ;</li>
<li>Texte brut (.txt).</li>
</ul>
<p>Word produit des paragraphes, des tableaux et des images à partir de la page, pour la modifier
dans Word. Une page tournée avec Faire pivoter les pages est exportée telle qu'elle est
affichée.</p>
<p>Les <b>dessins</b> d'une page (une pièce, un schéma de câblage, un logo) sont importés sous forme
d'images, avec leurs étiquettes écrites dessus.</p>
<p>Les <b>signes</b> d'une police de signes (un chiffre cerclé, un symbole Wingdings) sont importés
sous forme de petites images, car Word les afficherait dans une autre police, sous forme de lettres
ou de carrés.</p>
<p>Les <b>tableaux à lignes ombrées</b> (une ligne sur deux en gris, sans traits) deviennent des
tableaux Word, avec leurs colonnes alignées.</p>
<p>Les <b>pages numérisées</b> doivent d'abord voir leur texte reconnu (Outils &gt; Reconnaître le
texte (OCR)..., ou l'OCR de votre scanner). Ensuite :</p>
<ul>
<li>chaque ligne est écrite sous forme de texte, dans la police, la taille et la couleur
correspondant à la numérisation ; les mots en gras et en italique restent en gras et en italique,
mot par mot, et un titre souligné reste souligné ;</li>
<li>les lignes d'un tableau ou d'un formulaire deviennent un tableau Word ;</li>
<li>les lignes à remplir d'un formulaire (à côté d'une étiquette, ou au-dessus comme pour une
signature) deviennent des traits de soulignement (______) à leur emplacement, et ses cases à cocher
deviennent des caractères de case (&#9744;, &#9746; lorsqu'elles sont cochées), pour que vous
puissiez remplir le formulaire dans Word ;</li>
<li>le reste de ce qui est imprimé (un logo, une signature, un tampon) est importé sous forme
d'images.</li>
</ul>
<p>Comparez le texte à la numérisation : la reconnaissance peut mal lire des lettres. Une page
numérisée sans texte reconnu est importée sous forme d'une seule image. Le message affiché après
l'exportation répertorie les pages numérisées de chaque sorte.</p>
<p>PowerPoint crée une diapositive par page :</p>
<ul>
<li>le texte de la page dans des zones de texte modifiables (une par ligne), dans sa police, sa
taille et sa couleur, à son emplacement sur la page ;</li>
<li>par-dessus une image du reste de la page : ses dessins, images et annotations, qui ne peuvent
pas être modifiés comme des formes PowerPoint ;</li>
<li>le texte de la page une nouvelle fois dans les commentaires de la diapositive.</li>
</ul>
<p>Le texte qui n'est pas horizontal (tourné, ou écrit le long d'un dessin) reste dans l'image. Les
pages numérisées avec du texte reconnu sont lues comme pour Word, si bien que leur texte est lui
aussi exporté sous forme de texte. PowerPoint affiche une police absente de l'ordinateur dans une
police similaire.</p>
<p>Images crée une image par page, nommée d'après le nom que vous choisissez suivi du numéro de
page (plan_p1.png, plan_p2.png...) ; si l'une d'elles existe déjà, une confirmation vous est
demandée une seule fois avant leur remplacement.</p>


<h2 id="accessibility">Accessibilité</h2>
<p class="intro">Les personnes aveugles ou malvoyantes lisent les PDF avec des lecteurs d'écran,
qui suivent les <b>balises</b> du document : sa structure (titres, paragraphes, listes, tableaux,
figures), l'ordre dans lequel les lire et les descriptions des images.</p>
<p>Les lois exigent de plus en plus des PDF accessibles (aux États-Unis, l'ADA Title II pour les
administrations des États et des collectivités locales et la Section 508 pour les agences fédérales ;
l'Acte européen sur l'accessibilité dans l'UE) ; les normes auxquelles elles renvoient sont les WCAG
2.1 et, pour le PDF, <b>PDF/UA</b> (ISO 14289-1).</p>
<p>Les commandes se trouvent dans <b>Document &gt; Accessibilité</b> ; Vérifier l'accessibilité,
Baliser automatiquement et Texte de remplacement figurent aussi dans l'onglet Pages, sous la flèche
du groupe Document, et la palette de commandes (Ctrl+Maj+P) les trouve toutes par leur nom. Chaque
modification est une seule étape que Ctrl+Z annule, et les pages gardent exactement le même aspect
qu'avant.</p>
<h3 id="accessibility-0">Vérifier l'accessibilité...</h3>
<p class="where">Document &gt; Accessibilité &gt; Vérifier l'accessibilité...; onglet Pages &gt; Document,
sous la flèche du groupe</p>
<ol>
<li>Sélectionnez une ligne de la liste et cliquez sur <b>Corriger...</b>.</li>
<li>La vérification est relancée.</li>
</ol>
<p>Répertorie ce qui empêche le document, dans son état actuel, d'être accessible, par type (le
document, le contenu des pages et les balises, les titres, les listes, les tableaux et les figures,
les liens et les commentaires, les champs de formulaire, les polices), chaque élément avec sa page
(double-cliquez sur une ligne pour y aller), la règle qu'il enfreint (la clause de PDF/UA et la
condition d'échec du <b>protocole Matterhorn</b>, la liste de contrôle de PDF/UA de la PDF
Association) et la correction proposée ici pour y remédier.</p>
<p>Il vérifie ce qu'un programme peut vérifier :</p>
<ul>
<li>document balisé, chaque élément de contenu étant balisé ou marqué comme artefact
(décoration) ;</li>
<li>titre et langue ;</li>
<li>figures et formules avec texte de remplacement ;</li>
<li>tableaux dont les cellules d'en-tête indiquent ce qu'elles titrent ;</li>
<li>titres qui commencent à H1 et ne sautent aucun niveau ;</li>
<li>listes et tableaux construits comme le prévoit le PDF ;</li>
<li>liens, champs de formulaire et commentaires balisés et décrits ;</li>
<li>ordre de tabulation ;</li>
<li>polices incorporées et texte lisible sous forme de lettres (Unicode) ;</li>
<li>sécurité permettant aux lecteurs d'écran de lire ;</li>
<li>signets dans les documents de plus de 20 pages (sa correction, <b>Créer des signets</b>, les
crée à partir des titres des balises dans un document balisé, sinon d'après l'aspect des titres,
avec le même aperçu que Document &gt; Outils de signets).</li>
</ul>
<p>Le dernier groupe répertorie ce que seule une personne peut juger : l'ordre de lecture est
logique, le texte de remplacement décrit ce que montre chaque image, le contraste des couleurs est
suffisant (les WCAG demandent 4,5:1, 3:1 pour le texte de grande taille), les en-têtes et pieds de
page sont des artefacts, le texte reconnu est exact.</p>
<p class="tip">Pour une validation formelle, utilisez <b>PAC 2024</b> (gratuit, pour Windows,
pac.pdf-accessibility.org) ou le profil PDF/UA de <b>veraPDF</b> (verapdf.org).</p>
<h3 id="accessibility-1">Baliser automatiquement...</h3>
<p class="where">Document &gt; Accessibilité &gt; Baliser automatiquement...; onglet Pages &gt; Document, sous la
flèche du groupe</p>
<p>Donne ses balises à un document non balisé, à partir de ce que dessinent les pages :</p>
<ul>
<li><b>titres</b> (lignes courtes plus grandes ou en gras ; leurs niveaux classés par taille dans
tout le document, en commençant à H1 et sans jamais en sauter un) ;</li>
<li><b>paragraphes</b> ;</li>
<li><b>listes</b> (lignes qui commencent par une puce ou un numéro tel que 1., a) ou (iv) : la puce
ou le numéro sert d'étiquette à l'élément) ;</li>
<li><b>tableaux</b> dessinés avec des filets autour de chaque cellule (leur première ligne servant
d'en-têtes de colonnes quand elle se distingue : en gras, plus grande, ou des mots au-dessus de
nombres) ;</li>
<li><b>figures</b> (images ; une numérisation recouverte de texte reconnu est une décoration, son
texte est lu) ;</li>
<li><b>liens</b> (avec les mots qu'ils recouvrent), <b>champs de formulaire</b> et
<b>commentaires</b> ;</li>
<li><b>artefacts</b> que les lecteurs d'écran ignorent : <b>en-têtes, pieds de page et numéros de
page</b> (les mêmes mots en haut ou en bas de nombreuses pages) et traits, cadres et autres dessins
tracés.</li>
</ul>
<p>L'<b>ordre de lecture</b> va de haut en bas, les colonnes étant lues l'une après l'autre, de
gauche à droite. La commande demande le titre et la langue du document (définis ensemble).</p>
<p>Elle convient aux mises en page simples et reste prudente : ce qu'elle ne peut pas reconnaître
avec certitude est balisé comme paragraphe. Elle ne reconnaît pas les listes imbriquées (elles sont
lues comme une seule liste), les tableaux sans filets ou avec des cellules fusionnées (lus comme des
paragraphes), les légendes, les notes de bas de page, les formules ni les graphiques dessinés avec
des traits (artefacts : décrivez-les dans le texte ou dans le texte de remplacement d'une
figure).</p>
<ul>
<li>Un document déjà balisé est laissé tel quel.</li>
<li>Une page dont les caractères ne peuvent pas être mis en correspondance avec ses instructions de
dessin (une police inhabituelle) est balisée comme un seul paragraphe, et la fenêtre affichée à la
fin l'indique.</li>
<li>Une page qui contient déjà du contenu marqué (un programme l'a balisée, puis ses balises ont été
retirées, comme le font certains outils) est balisée d'après ce marquage : chaque élément marqué
devient un élément du type que nomme son marquage (un paragraphe si ce type n'est pas standard), le
reste comme tout contenu ajouté à une page balisée ; la fenêtre indique quelles pages.</li>
</ul>
<p class="tip">Décrivez ensuite les figures (Texte de remplacement) et lancez Vérifier
l'accessibilité.</p>
<h3 id="accessibility-2">Texte de remplacement...</h3>
<p class="where">Document &gt; Accessibilité &gt; Texte de remplacement...; onglet Pages &gt; Document, sous la
flèche du groupe</p>
<p>Répertorie les figures du document, chacune avec son image : saisissez une description (ce
qu'elle montre, ou à quoi elle sert, en une phrase ou deux), ou cochez <b>Décoratif</b> pour une
image purement décorative : elle devient un artefact et quitte les balises.</p>
<p>Pour un document sans balises, Baliser automatiquement est d'abord proposé (les descriptions sont
conservées dans les balises).</p>
<h3 id="accessibility-3">Ordre de lecture...</h3>
<p class="where">Document &gt; Accessibilité &gt; Ordre de lecture...</p>
<ol>
<li>Faites glisser une balise dans la liste (ou utilisez Monter et Descendre) pour changer
l'ordre.</li>
<li>Cliquez sur OK.</li>
</ol>
<p>Affiche les balises de la page active, numérotées dans l'ordre où les lecteurs d'écran les
lisent, chacune dessinée sous forme de cadre sur une image de la page. Les balises situées dans des
sections différentes du document restent dans leurs sections.</p>
<h3 id="accessibility-4">Titre et langue...</h3>
<p class="where">Document &gt; Accessibilité &gt; Titre et langue...</p>
<p>Le titre qu'annoncent les lecteurs d'écran, écrit dans les propriétés du document et les
métadonnées XMP, et affiché dans la barre de titre de la fenêtre à la place du nom de fichier.</p>
<p>La langue du document (English (United States), Español (España)... ou toute balise de langue
saisie) détermine la voix et la prononciation. La langue proposée est celle de KanzonasPDF.</p>
<h3 id="accessibility-5">Info-bulles des champs de formulaire...</h3>
<p class="where">Document &gt; Accessibilité &gt; Info-bulles des champs de formulaire...</p>
<p>Le nom que les lecteurs d'écran prononcent pour chaque champ, proposé à partir des mots situés
juste à gauche ou au-dessus (sinon son nom de champ rendu lisible) : vérifiez-les et corrigez-les
dans la liste, puis cliquez sur OK.</p>
<h3 id="accessibility-6">Descriptions des liens...</h3>
<p class="where">Document &gt; Accessibilité &gt; Descriptions des liens...</p>
<p>Ce que les lecteurs d'écran prononcent pour chaque lien, proposé à partir des mots qu'il
recouvre, sinon de son adresse web ou de la page vers laquelle il mène.</p>
<h3 id="accessibility-7">L'ordre de tabulation suit les balises</h3>
<p class="where">Document &gt; Accessibilité &gt; L'ordre de tabulation suit les balises</p>
<p>Sur chaque page, Tab parcourt les liens et les champs dans l'ordre des balises.</p>
<h3 id="accessibility-8">Marquer comme décoratif</h3>
<p class="where">Document &gt; Accessibilité &gt; Marquer comme décoratif</p>
<p>Les images et les formes sélectionnées avec Modifier les objets deviennent des artefacts (une
image balisée seule comme figure quitte les balises). Une image balisée avec du texte ne peut pas
en être séparée ici.</p>
<h3 id="accessibility-9">Incorporer les polices</h3>
<p class="where">Document &gt; Accessibilité &gt; Incorporer les polices</p>
<p>Incorpore les polices standard qui ne le sont pas (Helvetica, Times, Courier, Symbol,
ZapfDingbats, ainsi qu'Arial, Times New Roman et Courier New, qui sont affichées avec elles) à
partir des propres copies de KanzonasPDF, comme le fait Enregistrer en PDF/A, si bien que le texte
garde le même aspect et les mêmes mesures.</p>
<p class="tip">Les autres polices ne peuvent pas être incorporées après coup : recréez le PDF avec
ses polices incorporées.</p>
<h3 id="accessibility-10">Identifier comme PDF/UA...</h3>
<p class="where">Document &gt; Accessibilité &gt; Identifier comme PDF/UA...</p>
<p>Indique dans les métadonnées XMP du fichier qu'il est conforme à PDF/UA-1 ; faites-le une fois
que Vérifier l'accessibilité ne trouve plus rien (sinon, un avertissement s'affiche).</p>
<h3 id="accessibility-editing">Modifier un document balisé</h3>
<p>Chaque modification maintient les balises en accord avec les pages, dans la même étape
Ctrl+Z :</p>
<ul>
<li>le texte ajouté, collé ou réécrit avec Modifier le texte est balisé (un paragraphe, dans
l'ordre de lecture à l'endroit où la page l'affiche ; un titre, un élément de liste ou une cellule
de tableau réécrit reste ce qu'il était) ;</li>
<li>une image déplacée avec Modifier les objets ou en Mode CAO, y compris vers une autre page,
conserve sa figure et son texte de remplacement, et une image collée est une nouvelle figure
(Vérifier l'accessibilité demande sa description) ;</li>
<li>les traits et les formes ajoutés sont des artefacts ;</li>
<li>les annotations, liens et champs ajoutés sont balisés (la fenêtre contextuelle d'une note avec
sa note, décrite par le texte de la note, comme l'exige la vérification PDF/UA de veraPDF), et
quittent les balises lorsqu'ils sont supprimés ;</li>
<li>les pages dupliquées, insérées, remplacées (Remplacer des pages : le nouveau dessin est balisé
à nouveau) ou supprimées emportent leurs balises ;</li>
<li>En-tête et pied de page et les numéros Bates sont des artefacts de pagination.</li>
</ul>
<p>Appliquer les caviardages (ainsi que le texte masqué de Nettoyer le document) retire aussi le
texte de remplacement, l'ActualText et la forme développée du contenu balisé que touche une marque,
ainsi que les balises du contenu entièrement supprimé, afin que rien dans les balises n'indique
encore ce qui a été caviardé.</p>
<p>Lorsqu'un fichier modifié par un autre programme a des balises en désaccord avec ses pages (du
contenu qu'aucune balise ne contient, des balises de contenu absent, une arborescence parente qui
pointe au mauvais endroit), Vérifier l'accessibilité le signale et sa correction <b>Réparer les
balises</b> les remet en ordre.</p>


<h2 id="batch">Traitement par lots</h2>
<p class="intro">Appliquez les mêmes étapes à de nombreux PDF à la fois. Aucun document ne doit
être ouvert, et la fenêtre reste ouverte pendant que vous continuez à travailler.</p>
<h3 id="batch-0">Fichiers</h3>
<p class="where">Fichier &gt; Traitement par lots...; Outils &gt; Traitement par lots...</p>
<ol>
<li>Ouvrez <b>Outils &gt; Traitement par lots...</b>.</li>
<li>Ajoutez les PDF : <b>Ajouter des fichiers...</b>, <b>Ajouter un dossier...</b>, ou déposez des
fichiers et des dossiers sur la liste.</li>
<li>Ajoutez les étapes ou choisissez une séquence (voir <a href="#batch-1">Étapes</a> et
<a href="#batch-2">Séquences</a>).</li>
<li>Choisissez l'emplacement des résultats (voir <a href="#batch-3">Sortie</a>), puis cliquez sur <b>Exécuter</b>.</li>
</ol>
<p>Quelques exemples de travaux :</p>
<ul>
<li>un bureau rend interrogeables 200 factures numérisées et les archive en PDF/A ;</li>
<li>un cabinet d'avocats appose des numéros Bates sur un ensemble de pièces à communiquer ;</li>
<li>CONFIDENTIEL est apposé sur chaque fichier d'un dossier ;</li>
<li>les annotations de 40 feuilles sont aplaties ;</li>
<li>un dossier est rendu assez petit pour être envoyé par e-mail.</li>
</ul>
<p><b>La liste des fichiers :</b></p>
<ul>
<li><b>Ajouter un dossier...</b> ajoute les PDF du dossier ; cochez <b>Inclure les
sous-dossiers</b> pour y ajouter aussi ceux de ses sous-dossiers.</li>
<li>La liste indique le nombre de pages de chaque fichier, ou « protégé » pour un fichier qui
demande un mot de passe à l'ouverture.</li>
<li>Les fichiers sont traités dans l'ordre de la liste. <b>Monter</b>, <b>Descendre</b> et <b>Trier
par nom</b> (par dossier, puis par nom) le définissent, et les numéros Bates et la combinaison le
suivent.</li>
<li><b>Retirer</b> enlève les fichiers sélectionnés de la liste ; <b>Effacer</b> la vide.</li>
<li>Un fichier ouvert dans un onglet est lu tel qu'il a été enregistré pour la dernière fois.</li>
</ul>
<h3 id="batch-passwords">Fichiers protégés par mot de passe</h3>
<p>Sous <b>Fichiers protégés par mot de passe :</b>, choisissez ce qui arrive à un fichier qui
demande un mot de passe à l'ouverture :</p>
<ul>
<li><b>Demander le mot de passe</b> : il est demandé une fois. Le mot de passe est ensuite essayé
en premier sur les fichiers protégés suivants, si bien qu'un ensemble partageant le même mot de
passe ne le demande qu'une fois. <b>Ignorer ce fichier</b> ou <b>Ignorer tous les fichiers
protégés</b> les laissent de côté.</li>
<li><b>Les ignorer</b> : les fichiers protégés sont laissés de côté.</li>
</ul>
<p>Un fichier qui s'ouvre mais n'autorise pas les modifications nécessite son mot de passe des
autorisations, demandé de la même façon.</p>
<p class="tip">Un fichier signé numériquement est ignoré lorsqu'une étape le modifierait : la
signature ne serait plus valide.</p>
<h3 id="batch-1">Étapes</h3>
<ol>
<li>Cliquez sur <b>Ajouter une étape</b> et choisissez-en une.</li>
<li>Cliquez sur une étape pour voir ses options, et définissez-les.</li>
<li>Mettez les étapes dans l'ordre avec <b>Monter</b> et <b>Descendre</b> ; <b>Retirer</b> en
enlève une.</li>
</ol>
<p>Les étapes s'exécutent dans l'ordre de la liste. Chacune fait exactement ce que fait la commande
du même nom sur un document ouvert :</p>
<ul>
<li><b>Reconnaître le texte (OCR)</b> : ignore les pages qui contiennent déjà du texte, sauf si
vous décochez cette option. Précision comme dans la fenêtre OCR. Les pages sont lues par le même
OCR que Reconnaître le texte, par les mêmes petits morceaux et avec la même mémoire.</li>
<li><b>Enregistrer au format PDF/A</b> : après les étapes qui modifient le document ; seules
Exporter et Tout combiner peuvent la suivre. Un fichier protégé par mot de passe nécessite d'abord
Supprimer le mot de passe.</li>
<li><b>Filigrane</b> : du texte ou une image.</li>
<li><b>En-tête et pied de page</b> : avec les variables {page} {pages} {date} {file} {bates}.</li>
<li><b>Numéros de page</b>.</li>
<li><b>Numérotation Bates</b> : préfixe, premier numéro, chiffres, position. Les numéros se
poursuivent d'un fichier au suivant dans l'ordre de la liste : le premier fichier commence au
premier numéro, et chaque fichier suivant là où le précédent s'est arrêté. Un fichier en échec ou
ignoré n'utilise aucun numéro. Le rapport indique le premier et le dernier numéro de chaque
fichier.</li>
<li><b>Aplatir les commentaires</b> : les marques de caviardage pas encore appliquées restent des
marques, sauf si vous choisissez Les appliquer d'abord.</li>
<li><b>Aplatir les champs de formulaire</b> : ainsi que, si l'option est cochée, les commentaires
et les annotations.</li>
<li><b>Appliquer les caviardages</b> et <b>Rechercher et caviarder</b> : voir
<a href="#batch-redact">Caviarder de nombreux fichiers</a>.</li>
<li><b>Nettoyer le document</b> : les mêmes choix que <b>Protéger &gt; Nettoyer le document</b>.</li>
<li><b>Réduire la taille du fichier</b> : comme Compresser. Un fichier qui ne deviendrait pas plus
petit est conservé tel quel.</li>
<li><b>Faire pivoter les pages</b> : toutes les pages, les pages impaires, paires, en paysage ou en
portrait, ou une liste.</li>
<li><b>Supprimer les pages blanches</b> : les pages sans texte et presque sans encre, comme les
versos vierges d'une numérisation recto verso. Une page comportant des annotations, des champs de
formulaire, un numéro de page ou quelques mots écrits est conservée, et un fichier n'est jamais
laissé sans pages. Le rapport répertorie les pages supprimées : vérifiez-les.</li>
<li><b>Ajouter un mot de passe</b> et <b>Supprimer le mot de passe</b> : comme Propriétés de
sécurité. Pour supprimer un mot de passe des autorisations, saisissez-le.</li>
<li><b>Définir les propriétés du document</b> : titre, auteur, objet, mots-clés ; {name} est
le nom du fichier. Voir <a href="#batch-properties">Propriétés de nombreux documents</a>.</li>
<li><b>Exporter</b> : Word, Excel, PowerPoint, images PNG ou JPEG, ou texte, à partir du document
tel que l'ont laissé les étapes précédentes, enregistré à côté du PDF. Cette étape doit venir après
Rechercher et caviarder et Appliquer les caviardages, sinon la copie contiendrait encore les
mots.</li>
<li><b>Tout combiner en un seul PDF</b> : la dernière étape. Les fichiers traités dans l'ordre de la
liste, avec un signet pour chacun ; cochez Enregistrer aussi chaque fichier pour les conserver
également. Un fichier ignoré ou en échec n'y figure pas et n'utilise aucun numéro Bates. Si
Rechercher et caviarder ne fait que marquer, il est nommé Combiné-marqué.</li>
</ul>
<p>Le PDF de chaque fichier est écrit lorsque les étapes modifient les documents. Avec uniquement
des étapes Exporter, seuls les fichiers exportés sont écrits.</p>
<h3 id="batch-redact">Caviarder de nombreux fichiers</h3>
<p><b>Appliquer les caviardages</b> applique les marques déjà présentes dans chaque fichier,
exactement comme Appliquer les caviardages. Les mots marqués par Rechercher et caviarder sont aussi
retirés des autres emplacements du fichier, et rien de ce qui se trouvait sous une marque ne reste
dans le fichier : ni dans l'ActualText d'un passage balisé, ni dans la miniature de la page, ni
dans la copie privée de la page conservée par un programme.</p>
<p><b>Rechercher et caviarder</b> prend une liste de mots ou d'expressions, un par ligne :</p>
<ul>
<li>Chaque occurrence est marquée, y compris dans les calques masqués et là où une page est
recadrée, et les marques sont appliquées.</li>
<li>Les mots sont retirés des champs, des notes, des liens, des signets, des propriétés et des
autres emplacements du fichier, comme les noms de calques, les adresses web, les données de
formulaire et le texte de remplacement, comme le font Rechercher et caviarder et Appliquer les
caviardages. Un mot trouvé uniquement à ces emplacements y est supprimé.</li>
<li><b>Appliquer les caviardages</b> est coché au départ : les originaux restent tels quels, et les
copies caviardées vont dans le dossier de sortie. Le rapport indique pour chaque fichier ce qui a
été supprimé et où : les pages, et le nombre des autres emplacements.</li>
<li>Décochez l'option pour seulement marquer les occurrences en vue d'une relecture. Rien n'est
encore supprimé, et le rapport l'indique (« rien n'a encore été supprimé : ouvrez le fichier et
utilisez Appliquer les caviardages »). Chaque fichier qui garde des marques est nommé avec -marqué à
la fin, par exemple rapport-marqué.pdf, sauf si vous avez choisi votre propre modèle de nom de
fichier.</li>
</ul>
<p>Avec <b>Supprimer les informations masquées</b> coché (dans les deux étapes, et coché au départ),
les métadonnées, les fichiers joints, le texte masqué, les scripts et les annotations entièrement
situées hors des pages (voir <a href="#start-12">Annotations hors de la page</a>) de chaque fichier
sont supprimés, même si rien n'a été trouvé à caviarder. Si l'option est décochée, les fichiers
joints restent et ne sont pas examinés, et le rapport le signale.</p>
<h3 id="batch-properties">Propriétés de nombreux documents</h3>
<p>L'étape <b>Définir les propriétés du document</b> a trois options :</p>
<ul>
<li><b>Si le fichier en a déjà un</b> : le garder et ne remplir que ce qui manque (une valeur vide
de sens comme Untitled compte comme manquante), ou le remplacer.</li>
<li><b>Suggérer...</b> : cochée, les cases vides reçoivent les suggestions de
<a href="#document-props">Remplir</a> dans Propriétés du document.</li>
<li><b>Afficher les modifications avant d'enregistrer</b> : la liste de toutes les modifications
vient d'abord. Celles qui sont cochées sont enregistrées, et une nouvelle valeur se modifie d'un
double-clic.</li>
</ul>
<p><b>Les séquences</b> enregistrées avant la version 1.24 continuent de remplacer ce qui est là,
sans suggestions ni liste.</p>
<h3 id="batch-2">Séquences</h3>
<p>Une séquence conserve une liste d'étapes avec leurs options sous un nom.</p>
<ul>
<li>Choisissez-en une dans <b>Séquence</b>.</li>
<li><b>Enregistrer la séquence...</b> conserve les étapes actuelles ; <b>Supprimer la séquence</b>
supprime l'une des vôtres.</li>
<li>Séquences prêtes à l'emploi : <b>Rendre interrogeable (OCR)</b>, <b>Archiver (OCR + PDF/A)</b>,
<b>Confidentiel (filigrane + aplatir)</b>, <b>Numérotation Bates pour la communication de
pièces</b> et <b>Réduire pour l'envoi par e-mail</b>.</li>
</ul>
<p>Les dernières étapes et les derniers choix de sortie sont mémorisés pour la fois suivante.</p>
<p class="tip">Les mots de passe saisis dans les étapes ne sont jamais enregistrés dans une
séquence.</p>
<h3 id="batch-3">Sortie</h3>
<p>Emplacement des résultats :</p>
<ul>
<li><b>Un dossier "Traités" à côté de chaque fichier</b> (par défaut).</li>
<li><b>Ce dossier :</b> un seul dossier pour tous. <b>Conserver l'arborescence des dossiers</b> y
place les fichiers des sous-dossiers d'un dossier dans les mêmes sous-dossiers.</li>
</ul>
<p><b>Nom du fichier :</b> {name} (le nom propre du fichier), {n} (son numéro dans la liste : 001,
002...), {date} (aujourd'hui) et {bates} (son premier numéro Bates), par exemple {name}_ocr. Un nom
désigne toujours un fichier du dossier de sortie : les barres obliques, les deux-points, .. et les
lettres de lecteur font partie du nom, les noms de périphériques de Windows (CON, NUL, LPT1...)
sont précédés d'un _, et un nom trop long est raccourci.</p>
<p><b>Si le fichier existe déjà :</b> Demander (Remplacer, Tout remplacer, Ignorer, Tout ignorer),
Ajouter un numéro (nom (2).pdf), Le remplacer ou Ignorer le fichier.</p>
<p>Ce qui n'est jamais écrasé :</p>
<ul>
<li>Les résultats ne remplacent jamais les fichiers dont ils sont issus, sauf si vous cochez
<b>Autoriser le remplacement des fichiers d'origine</b> (désactivé à chaque ouverture de la
fenêtre).</li>
<li>Deux fichiers portant le même nom ne s'écrasent jamais l'un l'autre.</li>
<li>Rien n'est jamais écrit hors du dossier de sortie : un fichier déjà présent qui est un lien
est remplacé, et non écrit à travers le lien, et un dossier présent qui est un lien vers un autre
emplacement est ignoré.</li>
<li>Un résultat dont le fichier est ouvert dans un onglet est ignoré (fermez l'onglet pour le
remplacer).</li>
</ul>
<p class="tip">Un dossier « Traités » est laissé de côté lorsqu'un dossier est de nouveau ajouté,
de même que les fichiers du dossier de sortie lorsque celui-ci se trouve dans le dossier ajouté
(les résultats d'une exécution précédente).</p>
<h3 id="batch-4">Exécuter</h3>
<p>Cliquez sur <b>Exécuter</b>. La fenêtre affiche la progression du fichier en cours de traitement
et de l'ensemble des fichiers.</p>
<ul>
<li><b>Annuler</b> termine le fichier en cours de traitement, puis s'arrête. Cliquez de nouveau
(<b>Arrêter maintenant</b>) pour arrêter immédiatement, en laissant ce fichier de côté.</li>
<li>Les résultats d'un fichier apparaissent tous ensemble ou pas du tout : rien d'écrit à moitié
n'est jamais laissé.</li>
<li>Un seul document est ouvert à la fois et sa mémoire est libérée avant le suivant, si bien
qu'un long traitement n'utilise pas plus de mémoire au fil du temps.</li>
</ul>
<h3 id="batch-report">Le rapport</h3>
<p>À la fin, le <b>rapport</b> répertorie chaque fichier comme Terminé, Ignoré, Échec ou Annulé (non
traité parce que l'exécution a été arrêtée), avec la raison (un mot de passe erroné, un fichier qui
n'est pas un PDF, une étape qui n'a pas pu être effectuée) et ce qu'il a écrit.</p>
<ul>
<li><b>Enregistrer le rapport...</b> l'enregistre sous forme de fichier CSV (qui s'ouvre dans
Excel) ou de texte.</li>
<li><b>Ouvrir le dossier de sortie</b> ouvre le dossier dans lequel les résultats ont été
écrits.</li>
<li><b>Rapport...</b> dans la fenêtre de traitement par lots l'affiche de nouveau.</li>
</ul>
<p class="tip">Après un caviardage, un mot encore trouvé dans le fichier est signalé par un
avertissement : vérifiez ce fichier.</p>


<h2 id="preferences">Préférences</h2>
<p class="intro">Les options que KanzonasPDF mémorise, réunies dans une seule fenêtre, avec ses sections listées
à gauche.</p>
<h3 id="preferences-0">Fichier &gt; Préférences...</h3>
<p class="shortcut">Ctrl+K</p>
<p class="where">Fichier &gt; Préférences... ; sur un Mac, le menu KanzonasPDF</p>
<p><b>Fichier &gt; Préférences...</b> ouvre la fenêtre. Une option qui a aussi une commande de menu fait
exactement la même chose que cette commande : vous pouvez donc la modifier à l'un ou l'autre endroit.</p>
<ul>
<li><b>OK</b> applique vos modifications et ferme la fenêtre.</li>
<li><b>Appliquer</b> les applique immédiatement et laisse la fenêtre ouverte, pour que vous puissiez voir l'effet et
continuer à ajuster.</li>
<li><b>Annuler</b> la ferme sans les modifications faites depuis le dernier Appliquer.</li>
</ul>
<h3 id="preferences-1">Général</h3>
<ul>
<li><b>Thème</b> : Identique à Windows (Identique au système sous Linux et macOS), Clair ou Sombre.</li>
<li><b>Langue</b> : Automatique (la langue de Windows, ou du système sous Linux et macOS),
English, Español, Italiano, 简体中文 (chinois simplifié), Deutsch ou Français : les menus,
les messages et ce manuel. Automatique choisit le chinois sur un système chinois en caractères simplifiés. Une modification
s'applique au prochain démarrage de KanzonasPDF.</li>
<li><b>Ruban (au lieu des barres d'outils)</b>, <b>Afficher les noms de groupe sur le ruban</b>, <b>Afficher la barre
de menus</b> (pas sur un Mac, où la barre de menus est toujours en haut de l'écran), <b>Afficher les libellés
dans les barres d'outils</b> et <b>Rechercher automatiquement les mises à jour</b>.</li>
<li>Sous Linux, <b>Ajouter KanzonasPDF au menu des applications et ouvrir les PDF avec</b> (voir
<a href="#linux">KanzonasPDF sous Linux</a>).</li>
</ul>
<p>Elle indique aussi où vos paramètres sont enregistrés : votre profil d'utilisateur Windows ; sous Linux et macOS,
le fichier de paramètres et le dossier de vos signatures, tampons et autres fichiers ; ou le dossier data
en mode portable.</p>
<p class="tip">Un paramètre enregistré inutilisable (modifié à la main, par exemple) est remplacé par sa
valeur par défaut. Si l'un d'eux empêche malgré tout KanzonasPDF de démarrer, celui-ci démarre avec les paramètres par défaut,
le signale et liste les anciens dans settings-before-reset.txt, dans le dossier data.</p>
<h3 id="preferences-2">Vous</h3>
<ul>
<li><b>Nom d'auteur des annotations</b> : enregistré dans les nouvelles annotations et affiché sur les tampons (identique à
Édition &gt; Nom d'auteur des annotations...).</li>
<li><b>Signer en tant que</b> : la personne dont les lignes ci-dessous montrent la signature et les initiales. <b>Ajouter...</b>
ajoute une autre personne, <b>Renommer...</b> renomme celle choisie et <b>Supprimer...</b> la supprime avec sa signature et ses
initiales enregistrées, après son code PIN si elle en a un. La première personne peut être renommée mais
pas supprimée ; tant qu'elle n'est pas renommée, elle affiche le nom d'auteur.</li>
<li><b>Votre signature</b> et <b>Vos initiales</b> : si chacune est déjà enregistrée, avec <b>Configurer ma
signature...</b> et <b>Configurer mes initiales...</b>.</li>
<li><b>Largeur de la signature</b> et <b>Largeur des initiales</b> : la largeur avec laquelle elles sont placées quand vous cliquez (en
pouces). Tracez un cadre en en plaçant une pour lui donner exactement cette largeur.</li>
<li><b>Format de date</b> : la façon dont l'outil Date écrit la date du jour.</li>
<li><b>Code PIN de signature</b> : <b>Modifier le code PIN...</b> définit, modifie ou supprime le code PIN qui protège
votre signature et vos initiales. Laissez le nouveau code PIN vide pour le supprimer.</li>
</ul>
<p>Votre signature et vos initiales sont conservées uniquement sur cet ordinateur (dans le dossier data en mode
portable).</p>
<h3 id="preferences-3">Styles d'annotation</h3>
<p>Choisissez un outil à gauche pour définir ses couleurs, épaisseur de trait, taille de police, remplissage, opacité, etc.
par défaut : les mêmes paramètres que ceux du panneau Propriétés quand cet outil est actif. <b>Rétablir les valeurs
par défaut</b> remet un outil tel qu'il était à l'installation de KanzonasPDF.</p>
<h3 id="preferences-4">Démarrage et ouverture</h3>
<ul>
<li><b>Rouvrir les documents ouverts à la fermeture de KanzonasPDF</b> (désactivé par défaut). Cela
fonctionne aussi quand un programme d'installation ferme KanzonasPDF pour le mettre à jour, ou quand Windows le ferme pour s'arrêter ou
fermer la session.</li>
<li><b>Demander avant de fermer KanzonasPDF avec plusieurs documents ouverts</b> (activé par défaut). Si l'un
d'eux contient des modifications non enregistrées, KanzonasPDF demande toujours.</li>
<li><b>Zoom à l'ouverture</b> : Pleine largeur (par défaut), Page entière (toute la page dans la fenêtre),
Taille réelle (100%) ou Le zoom utilisé à la dernière fermeture.</li>
<li><b>Rouvrir à la dernière page consultée</b> (activé par défaut).</li>
</ul>
<h3 id="preferences-5">Enregistrement</h3>
<ul>
<li><b>Sauvegarder les modifications non enregistrées toutes les</b> : 5 minutes par défaut, jusqu'à 60 ; Désactivé désactive la sauvegarde.</li>
<li><b>Dossier de sauvegarde</b> : <b>Modifier...</b> choisit un autre dossier (si KanzonasPDF ne peut pas y écrire,
il le signale) ; <b>Utiliser le dossier par défaut</b> revient au dossier standard (dans le dossier data en version
portable) ; <b>Ouvrir le dossier de sauvegarde</b> l'affiche.</li>
</ul>
<p>Une copie de chaque document contenant des modifications non enregistrées est conservée dans le dossier des sauvegardes et supprimée quand vous
l'enregistrez ou le fermez. Si KanzonasPDF ou l'ordinateur s'arrête de façon inattendue, le démarrage suivant propose
d'ouvrir les copies.</p>
<p>Quand un programme d'installation ou l'arrêt de Windows (sous Linux, la fermeture de session ou l'arrêt) ferme
KanzonasPDF, rien ne peut être demandé. Les dernières modifications non enregistrées de chaque document sont donc d'abord écrites dans
sa copie, et le démarrage suivant les propose de la même façon.</p>
<p>Chaque copie s'ouvre dans un onglet portant le nom de son fichier d'origine suivi de « (récupéré) », marquée comme
non enregistrée. Enregistrer demande où la conserver, en proposant le fichier d'origine (ou Sans titre pour un PDF
jamais enregistré). Les copies proposées restent 30 jours dans le dossier des sauvegardes.</p>
<p>Les sauvegardes des documents ouverts sont déplacées vers un nouveau dossier de sauvegarde ; les copies récupérées auparavant restent dans
l'ancien. Les documents protégés par mot de passe ne sont pas sauvegardés, car la copie n'aurait pas le
mot de passe.</p>
<p class="tip">Choisissez un dossier de sauvegarde sur cet ordinateur. Un dossier réseau ou synchronisé avec le cloud fonctionne aussi,
mais vos modifications non enregistrées y sont alors copiées.</p>
<h3 id="preferences-6">Mesure</h3>
<ul>
<li><b>Unités par défaut d'une nouvelle échelle</b> : les unités proposées pour une page qui n'a pas encore d'échelle
(Pieds et pouces par défaut).</li>
<li><b>Arrondir les pieds et pouces à</b> : de 1/2" à 1/64" (1/16" par défaut).</li>
<li><b>Décimales</b> pour les autres unités : Automatique (2, millimètres entiers), par défaut, ou
de 0 à 4.</li>
</ul>
<p>Les étiquettes de mesure existantes se mettent à jour la prochaine fois que vous les déplacez ou les modifiez.</p>
<h3 id="preferences-7">Souris</h3>
<p>Choisissez le mode de souris : <b>Standard</b>, <b>Main</b> ou <b>CAO</b>. L'outil du mode est celui avec lequel
KanzonasPDF démarre et auquel Échap revient. Chaque mode a ses propres options (activées ou désactivées au
départ) :</p>
<ul>
<li>Standard : Faire défiler d'une page par cran de molette (activé), Déplacement libre de la page (désactivé).</li>
<li>Main : Déplacement libre de la page (activé), Faire défiler d'une page par cran de molette (activé).</li>
<li>CAO : La molette zoome sur le curseur (Ctrl+molette fait défiler), Curseur en croix, Zone de travail ouverte autour des
pages, Sélection par fenêtre (bleue) et par capture (verte), Cliquer, déplacer, cliquer, sans jamais maintenir le bouton
(cadres de sélection, poignées, déplacement de la sélection, dessin ; désactivé : par glisser), Maintenez le bouton enfoncé et faites glisser
pour tracer un lasso, Afficher l'onglet CAO, Les lettres tapées sur le dessin vont dans la ligne de commande. Toutes sont
activées sauf le lasso : le mode CAO ne fait maintenir aucun bouton, sauf si vous le demandez.</li>
<li><b>Un clic du milieu sur un lien ouvre</b> : Demander à chaque fois, Un nouvel onglet ou La vue fractionnée (voir
<a href="#navigate-2">La destination d'un lien à part</a>).</li>
</ul>
<p>Avec Cliquer, déplacer, cliquer désactivé, le mode CAO fait glisser comme les autres modes : appuyer, faire glisser et relâcher
trace un cadre de sélection (ou un lasso), déplace la sélection, une poignée ou une forme.</p>
<p>La note sous Faire défiler d'une page par cran de molette indique quand l'option s'applique : uniquement lorsque toute la page
tient dans la fenêtre, comme après Page entière.</p>
<p class="tip">Les personnes qui avaient la souris de style CAO avant la version 1.5 ont Les lettres tapées sur le
dessin vont dans la ligne de commande désactivé, pour que les raccourcis d'outils à une lettre qu'elles utilisaient continuent de fonctionner.</p>
<h3 id="preferences-8">Pages et affichage</h3>
<ul>
<li><b>Verrouiller l'ordre des pages</b> (panneau Pages).</li>
<li><b>Afficher les zones de commentaire</b>, <b>Mettre en évidence les champs de formulaire</b>, <b>Mode nuit (lignes blanches sur
noir)</b>, <b>Améliorer les traits fins</b>, <b>Afficher les épaisseurs de ligne</b> et <b>Afficher la barre d'échelle</b>.</li>
<li><b>Format de page des nouveaux PDF</b> : le format et l'orientation (Portrait ou Paysage) qu'utilise Fichier &gt; Nouveau PDF,
ou Toujours demander. Un format personnalisé se saisit dans Fichier &gt; Nouveau PDF lui-même ; le dernier
saisi est aussi proposé ici.</li>
</ul>
<p><b>Grille et accrochage</b>, tout au même endroit (les mêmes paramètres qu'Affichage &gt; Paramètres de la grille... ;
voir <a href="#snap">Grille et accrochage</a>) :</p>
<ul>
<li><b>Espacement de la grille (sur papier)</b> et ses unités, et <b>Ligne plus foncée toutes les</b> : l'intervalle des
lignes plus foncées.</li>
<li><b>Afficher la grille</b>, <b>Accrocher à la grille</b>, <b>Accrocher aux objets</b> et <b>Accrocher à la page</b>.</li>
</ul>
<p class="tip">Maintenez Alt enfoncée pendant que vous dessinez ou faites glisser pour placer un point sans accrochage.</p>
<h3 id="preferences-9">Lecture</h3>
<ul>
<li><b>Voix de lecture</b> : la voix avec laquelle Lecture à voix haute lit, parmi les voix installées sur
l'ordinateur (la liste se remplit quand vous l'ouvrez).</li>
<li><b>Vitesse de lecture</b> : plus lente vers la gauche, plus rapide vers la droite ; le milieu est la vitesse
normale de la voix. <b>Tester</b> vous permet d'entendre la voix et la vitesse.</li>
<li><b>Vitesse du défilement automatique</b> : en pixels par seconde. Pendant le Défilement automatique, les flèches Haut et Bas
la modifient.</li>
</ul>
<p>La taille du texte du Mode Lecture se règle avec ses boutons A+ et A&minus; ou avec Ctrl+molette.</p>
<h3 id="preferences-10">OCR</h3>
<p><b>Précision par défaut</b> : la précision avec laquelle s'ouvre la boîte de dialogue Reconnaître le texte. Automatique (rapide, refaite
plus nette si nécessaire), par défaut ; Rapide (150 ppp : numérisations propres, texte de taille normale) ; Normale (300 ppp) ;
ou Élevée (400 ppp, vérifie toutes les orientations : petits caractères, numérisations de mauvaise qualité).</p>


<h2 id="install">Installation, mise à jour et désinstallation</h2>
<p class="intro">Installez KanzonasPDF sous Windows ou exécutez-le sans l'installer, tenez-le à jour
et supprimez-le. Pour les autres systèmes, voir <a href="#linux">KanzonasPDF sous Linux</a> et
<a href="#macos">KanzonasPDF sous macOS</a>.</p>
<h3 id="install-setup">Installer sous Windows</h3>
<p class="where"><b>KanzonasPDF-v&lt;version&gt;-setup.exe</b></p>
<ol>
<li>Exécutez le programme d'installation. Son icône est bleue ; celle du programme lui-même est rouge.</li>
<li>Sur la première page, conservez l'installation pour votre compte Windows, ou choisissez « all users » si
vous êtes administrateur et le souhaitez.</li>
<li>Choisissez s'il faut ajouter un raccourci sur le bureau (désactivé au départ) et proposer KanzonasPDF comme application
pour ouvrir les PDF.</li>
</ol>
<p>Aucun droit d'administrateur n'est nécessaire : il s'installe pour votre compte Windows, sauf si vous choisissez
tous les utilisateurs. Il ajoute un raccourci dans le menu Démarrer.</p>
<h3 id="install-1">En faire votre application PDF par défaut</h3>
<ol>
<li>Cliquez avec le bouton droit sur un PDF &gt; Ouvrir avec &gt; Choisir une autre application.</li>
<li>Choisissez KanzonasPDF et cochez « Toujours utiliser cette application ».</li>
</ol>
<p>Windows ne permet pas aux programmes d'installation de le faire sans vous le demander.</p>
<p>Ouvrir un autre PDF pendant que KanzonasPDF est en cours d'exécution l'ouvre dans un nouvel onglet de la même
fenêtre.</p>
<h3 id="install-2">Miniatures dans l'Explorateur de fichiers</h3>
<p>Une fois KanzonasPDF défini comme application PDF par défaut, les dossiers de l'Explorateur affichent la première page de chaque PDF
au lieu de l'icône de KanzonasPDF (dans l'affichage Icônes moyennes ou plus grand).</p>
<ul>
<li>Elles sont dessinées avec le même moteur PDF que KanzonasPDF, par Windows en dehors de l'Explorateur
lui-même.</li>
<li>Un PDF protégé par mot de passe affiche l'icône.</li>
<li>Les versions portables ne les ajoutent pas (elles ne modifient rien dans Windows).</li>
</ul>
<p>Les aperçus (le volet de visualisation de l'Explorateur, Alt+P, et l'aperçu des pièces jointes d'Outlook) proviennent de
l'aperçu PDF propre à Windows. Outlook n'utilise que les programmes d'aperçu installés pour tout l'ordinateur ;
KanzonasPDF n'installe donc pas le sien (avec lui, Outlook indiquait « aucun programme d'aperçu installé » pour les
PDF).</p>
<p class="tip">Si un dossier affiche encore des icônes, Windows affiche les images qu'il avait conservées auparavant :
elles sont redessinées à mesure que les fichiers changent, ou immédiatement après avoir vidé « Miniatures » dans Nettoyage de
disque.</p>
<h3 id="install-4">Mettre à jour</h3>
<p class="where">Mettre à jour maintenant, dans l'avis de mise à jour ou dans Aide &gt; Rechercher des mises à jour...</p>
<ol>
<li>Cliquez sur <b>Mettre à jour maintenant</b>.</li>
<li>Enregistrez vos documents ouverts quand cela vous est demandé.</li>
</ol>
<p>KanzonasPDF télécharge le nouveau programme d'installation uniquement depuis GitHub, et ne l'exécute que si le sha256 du fichier
correspond à l'empreinte publiée avec cette version. Il se ferme, installe la nouvelle version par-dessus
celle-ci (pour vous, ou pour tous les utilisateurs avec l'invite d'administrateur de Windows si c'est ainsi qu'il a été
installé) et redémarre.</p>
<p>Vous pouvez aussi exécuter vous-même le nouveau programme d'installation par-dessus l'ancien ; inutile de désinstaller d'abord. Dans les deux
cas, il s'installe au même endroit et conserve vos paramètres, signatures, tampons et coffre à
outils.</p>
<p><b>COM Surrogate :</b> une fois que l'Explorateur a affiché la miniature d'un PDF, Windows garde la partie
miniatures chargée dans un COM Surrogate. Le programme d'installation le ferme (Windows le redémarre quand il en a de nouveau
besoin). Exécuté manuellement, le programme d'installation le liste sous « Preparing to Install », avec <b>Automatically
close the applications</b> sélectionné.</p>
<p class="tip">Si une mise à jour ne se termine pas, KanzonasPDF le signale au démarrage suivant, avec le
journal du programme d'installation, et propose d'exécuter ce programme d'installation avec ses fenêtres, qui montrent ce qui bloque.</p>
<h3 id="install-uninstall">Désinstaller</h3>
<p class="where">Paramètres Windows &gt; Applications</p>
<p>Désinstallez KanzonasPDF à cet endroit, ou avec le programme de désinstallation du dossier d'installation.</p>
<h3 id="install-5">Version portable</h3>
<p class="where"><b>KanzonasPDF-portable.zip</b></p>
<ol>
<li>Décompressez le dossier KanzonasPDF n'importe où : une clé USB, un lecteur réseau, vos Documents.</li>
<li>Exécutez KanzonasPDF.exe.</li>
</ol>
<p>Aucune installation. Grâce au fichier portable.txt qu'il contient, vos paramètres, signatures, images de tampons
et certificat sont conservés dans un dossier <b>data</b> à côté du programme au lieu du registre et des dossiers
utilisateur de l'ordinateur : ils voyagent ainsi avec le dossier. Gardez tout le dossier
ensemble. Le titre de la fenêtre et Aide &gt; À propos indiquent <b>(portable)</b> quand cette copie s'exécute en
mode portable.</p>
<p>Le téléchargement porte le même nom pour toutes les versions (KanzonasPDF-portable.zip, avec un
dossier KanzonasPDF à l'intérieur) : le chemin du programme n'a donc jamais à changer.</p>
<p><b>Pour mettre à jour</b>, utilisez <b>Mettre à jour maintenant</b> dans l'avis de mise à jour ou dans Aide &gt; Rechercher des
mises à jour... : KanzonasPDF télécharge le nouveau zip portable uniquement depuis GitHub, et ne l'installe que
si le sha256 du fichier correspond à l'empreinte publiée avec cette version. Il demande d'enregistrer les documents
ouverts, se ferme, remplace ses fichiers de programme dans le même dossier et redémarre.</p>
<p>Ou mettez à jour manuellement : fermez KanzonasPDF et décompressez le nouveau téléchargement par-dessus le même dossier,
en remplaçant les fichiers.</p>
<p>Dans les deux cas, votre dossier data est conservé, et si vous avez fait de KanzonasPDF.exe votre application PDF par défaut
(Paramètres Windows &gt; Applications &gt; Applications par défaut), il le reste. L'ouverture d'un fichier joint
utilise toujours le dossier temporaire de Windows.</p>
<p>Le téléchargement <b>KanzonasPDF-windows.zip</b> est le même programme sans le fichier portable.txt :
il s'exécute depuis n'importe quel dossier mais stocke ses paramètres sur l'ordinateur comme la version
installée.</p>
<p class="tip">Si la commande Extraire tout de Windows propose un nouveau nom de dossier, remplacez-le par le dossier que vous
utilisez déjà.</p>
<h3 id="install-6">Version PortableApps.com</h3>
<p class="where">KanzonasPDF Portable, pour la plateforme PortableApps.com</p>
<p>Vos paramètres et fichiers sont conservés dans le dossier <b>Data</b> du paquet. La plateforme PortableApps.com
le met à jour ; KanzonasPDF ne recherche donc pas de mises à jour et ne propose pas Mettre à jour maintenant, sauf si vous réactivez
Aide &gt; Rechercher automatiquement les mises à jour.</p>
<p>Les deux versions portables suivent votre clé USB sur une nouvelle lettre de lecteur : si Fichiers récents liste
E:\\Docs\\plan.pdf et que la clé est maintenant F:, c'est F:\\Docs\\plan.pdf qui s'ouvre.</p>
<h3 id="install-7">Aide &gt; Rechercher des mises à jour</h3>
<p class="where">Aide &gt; Rechercher des mises à jour... ; Aide &gt; Rechercher automatiquement les mises à jour</p>
<p><b>Aide &gt; Rechercher des mises à jour...</b> demande à GitHub si une version plus récente de KanzonasPDF a été
publiée, et une boîte vous donne la réponse. S'il existe une version plus récente, elle liste <b>les nouveautés
depuis votre version</b> : les notes courtes de chaque version plus récente que la vôtre, de la plus récente à la plus ancienne (en
espagnol ou en italien quand KanzonasPDF est dans cette langue et que les notes existent dans celle-ci, sinon en
anglais).</p>
<ul>
<li><b>Télécharger</b> ouvre la page de la version dans votre navigateur.</li>
<li><b>Mettre à jour maintenant</b> met à jour cette copie sur place (voir <a href="#install-4">Mettre à jour</a> ; pas dans la
version PortableApps.com, que sa plateforme met à jour).</li>
</ul>
<p><b>Aide &gt; Rechercher automatiquement les mises à jour</b>, cochée (par défaut), vérifie discrètement :</p>
<ul>
<li>la première fois que vous ouvrez KanzonasPDF chaque jour, quelques secondes après son démarrage (le rouvrir
le même jour ne lance pas de vérification) ;</li>
<li>à 8 h, heure de votre ordinateur, si KanzonasPDF est ouvert à ce moment-là (en veille à 8 h : au réveil de
l'ordinateur).</li>
</ul>
<p>Il ne vérifie jamais à d'autres moments. Quand il existe une version plus récente, un avis en bas de la
fenêtre propose <b>Nouveautés</b> (les mêmes notes), <b>Mettre à jour maintenant</b>, <b>Télécharger</b>, <b>Ignorer
cette version</b> et <b>Plus tard</b>. Quand il n'y a rien de plus récent, la barre d'état l'indique pendant quelques
secondes (« Recherche de mises à jour : Vous avez la dernière version »).</p>
<p>Quand la vérification ne peut pas joindre GitHub (pas de connexion, GitHub n'a pas répondu, ou la limite de GitHub
pour votre réseau a été atteinte), un avis en bas de la fenêtre l'indique, avec <b>Réessayer</b> et
<b>Fermer</b>. Vous pouvez continuer à travailler ; il ne réessaie pas de lui-même.</p>
<p>Rien n'est téléchargé ni installé tant que vous ne cliquez pas sur un bouton. Décochez la vérification automatique et
KanzonasPDF ne contacte jamais GitHub de lui-même ; Aide &gt; Rechercher des mises à jour interroge toujours GitHub quand vous
la choisissez.</p>
<h3 id="install-8">Aide &gt; Signaler un problème ou suggérer une idée...</h3>
<p><b>Aide &gt; Signaler un problème ou suggérer une idée...</b> ouvre la page de KanzonasPDF sur GitHub dans
votre navigateur, avec des formulaires pour un rapport de bogue ou une idée (un compte GitHub gratuit est nécessaire pour en envoyer
un). Décrivez ce que vous avez fait et ce qui s'est passé.</p>
<p class="tip">Veuillez ne pas joindre de PDF confidentiels. Les problèmes de sécurité (caviardage, mots de passe,
signatures) ont leur propre formulaire privé sur cette page.</p>


<h2 id="linux">KanzonasPDF sous Linux</h2>
<p class="intro">Sous Linux, KanzonasPDF existe sous deux formes, avec le même programme : un <b>paquet .deb</b> pour Debian, Ubuntu et Linux Mint, qui l'ajoute au menu des applications, et une <b>AppImage</b>, un seul fichier qui s'exécute sur la plupart des distributions sans être installé. Ce chapitre décrit ce qui diffère de Windows.</p>
<h3 id="linux-0">Installer</h3>
<p><b>Le paquet .deb</b> est pour Debian 12, Ubuntu 22.04, Linux Mint 21 ou plus récents, et les systèmes basés sur eux :</p>
<ol>
<li>Téléchargez <b>kanzonaspdf_&lt;version&gt;_amd64.deb</b> depuis la page Releases.</li>
<li>Dans un terminal, dans le dossier où vous l'avez téléchargé, exécutez <code>sudo apt install ./kanzonaspdf_*_amd64.deb</code>. apt installe aussi les bibliothèques système dont il a besoin.</li>
<li>Démarrez KanzonasPDF depuis le menu des applications, ou avec <code>kanzonaspdf</code>.</li>
</ol>
<p><b>L'AppImage</b> s'exécute sur toute distribution aussi récente qu'Ubuntu 22.04 (glibc 2.35 ou plus récente), sans installation ni droits d'administrateur :</p>
<ol>
<li>Téléchargez <b>KanzonasPDF-x86_64.AppImage</b> depuis la page Releases.</li>
<li>Rendez-la exécutable : clic droit &gt; Propriétés &gt; Permissions &gt; Autoriser l'exécution du fichier
comme un programme, ou <code>chmod +x KanzonasPDF-x86_64.AppImage</code>.</li>
<li>Double-cliquez dessus.</li>
</ol>
<p><b>Une erreur FUSE :</b> si l'AppImage ne démarre pas et dit qu'elle ne peut pas se monter, installez FUSE 3 (<code>sudo apt install fuse3</code> sous Debian et Ubuntu, <code>sudo dnf install fuse3</code> sous Fedora), ou démarrez-la avec <code>--appimage-extract-and-run</code>. Elle n'a pas besoin de libfuse2.</p>
<h3 id="linux-1">Menu des applications et application PDF par défaut</h3>
<p class="where">Fichier &gt; Préférences... &gt; Général</p>
<p><b>Le paquet .deb :</b> KanzonasPDF est déjà dans le menu des applications, et l'option s'appelle <b>Ouvrir les PDF avec KanzonasPDF</b>. Cochez-la pour que KanzonasPDF soit l'application qui ouvre les fichiers PDF pour vous ; décochez-la pour les rendre à l'application que choisit votre bureau.</p>
<p><b>En passant de l'AppImage au .deb :</b> décochez d'abord l'option de l'AppImage, sinon le menu des applications affiche KanzonasPDF deux fois.</p>
<p><b>L'AppImage :</b> cochez <b>Ajouter KanzonasPDF au menu des applications et ouvrir les PDF avec</b>. Cela ajoute une entrée
de menu et une icône pour votre utilisateur uniquement (dans ~/.local/share) et fait de KanzonasPDF l'application qui ouvre
les fichiers PDF.</p>
<ul>
<li>Décochez-la pour les retirer ; l'application qui ouvrait les PDF auparavant redevient celle par
défaut.</li>
<li>Si vous aviez créé vous-même une entrée de menu nommée kanzonaspdf.desktop, elle est mise de côté tant que
celle de KanzonasPDF est présente, et revient quand vous décochez l'option.</li>
<li>Si vous déplacez l'AppImage, démarrez-la une fois depuis son nouvel emplacement et l'entrée de menu la
suit.</li>
</ul>
<p class="tip">Certains bureaux n'affichent la nouvelle entrée qu'après une déconnexion et une reconnexion.</p>
<p><b>L'entrée cachée :</b> tant que l'option n'est pas cochée, l'AppImage garde une entrée cachée de ce nom, avec
l'icône : aucun menu ne l'affiche et elle n'ouvre aucun fichier. Sous Wayland, la barre des
tâches, le dock et le sélecteur de fenêtres ne prennent l'icône d'une fenêtre que dans une telle
entrée, et sans elle ils affichent une icône vide. Cocher l'option la remplace.</p>
<h3 id="linux-2">Mettre à jour</h3>
<p class="where">Mettre à jour maintenant, dans l'avis de mise à jour ou dans Aide &gt; Rechercher des mises à jour...</p>
<p><b>Le paquet .deb :</b> Mettre à jour maintenant télécharge le nouveau .deb uniquement depuis GitHub et vérifie que son sha256 correspond à l'empreinte publiée avec la version. Il demande ensuite d'enregistrer les documents ouverts, se ferme, l'installe (votre ordinateur vous demande votre mot de passe) et démarre la nouvelle version.</p>
<ul>
<li>Si l'installation ne se termine pas (le mot de passe n'a pas été donné, ou un autre programme installait des logiciels), KanzonasPDF le dit au prochain démarrage, avec la commande pour l'installer vous-même.</li>
<li>Si vous gardez un document ouvert, rien n'est installé.</li>
<li>Si votre ordinateur n'a pas pkexec ou apt-get, il n'y a pas de Mettre à jour maintenant : l'avis vous informe seulement, et Télécharger ouvre la page de la version.</li>
</ul>
<p><b>L'AppImage :</b> Mettre à jour maintenant télécharge la nouvelle AppImage uniquement depuis GitHub, vérifie que son sha256 correspond à
l'empreinte publiée avec la version et la met à la place de l'ancien fichier : même nom et même
emplacement, de sorte que l'entrée de menu et l'application par défaut continuent de fonctionner. Il demande ensuite d'enregistrer les documents ouverts,
se ferme et démarre la nouvelle version.</p>
<ul>
<li>Si vous gardez un document ouvert, la nouvelle version démarre la prochaine fois que vous ouvrez
KanzonasPDF.</li>
<li>Si l'AppImage se trouve dans un dossier que vous ne pouvez pas modifier, la page de la version s'ouvre à la place : téléchargez
le nouveau fichier et remplacez vous-même l'ancien.</li>
<li>Si vous démarrez l'AppImage avec --appimage-extract-and-run, la nouvelle version est démarrée de la
même façon.</li>
</ul>
<p class="tip">Exécuté depuis le code source, KanzonasPDF se contente de vous signaler les nouvelles versions.</p>
<h3 id="linux-3">Vos fichiers</h3>
<ul>
<li>Paramètres : ~/.config/KanzonasPDF/KanzonasPDF.conf</li>
<li>Signatures, images de tampons, votre certificat et sauvegardes :
~/.local/share/KanzonasPDF/KanzonasPDF</li>
</ul>
<p>Fichier &gt; Préférences... &gt; Général affiche les deux.</p>
<p>Une déconnexion ou un arrêt (ou Ctrl+C, ou la fermeture du terminal depuis lequel KanzonasPDF a été démarré)
avec des modifications non enregistrées conserve des copies de sauvegarde, qui sont proposées au démarrage suivant, comme sous
Windows.</p>
<h3 id="linux-4">Polices</h3>
<p>Modifier le texte utilise les polices installées pour fontconfig (/usr/share/fonts, ~/.local/share/fonts,
~/.fonts...).</p>
<ul>
<li>Les polices TrueType et OpenType sont incorporées, ainsi que les collections TrueType (.ttc, comme la plupart
des polices chinoises, japonaises et coréennes : la première police du fichier).</li>
<li>Une police Type 1 ne l'est pas, et Helvetica est utilisée à la place.</li>
<li>Sans Serif, Serif et Monospace utilisent la police que votre système affiche pour elles.</li>
</ul>
<h3 id="linux-5">Différences avec Windows</h3>
<ul>
<li>Le premier choix d'Affichage &gt; Thème est <b>Comme le système</b> (le réglage clair ou sombre du
bureau).</li>
<li>La signature numérique utilise votre certificat personnel ou un fichier .pfx/.p12 (il n'y a pas de magasin de
certificats Windows).</li>
<li>L'impression nécessite une imprimante configurée dans le système (CUPS).</li>
<li>Les fenêtres Ouvrir et Enregistrer sont celles du bureau ou celles de Qt.</li>
</ul>
<h3 id="linux-6">Supprimer</h3>
<p><b>Le paquet .deb :</b> exécutez <code>sudo apt remove kanzonaspdf</code>.</p>
<p><b>L'AppImage</b> se supprime en deux étapes :</p>
<ol>
<li>Décochez l'option dans Fichier &gt; Préférences... &gt; Général (voir
<a href="#linux-1">Menu des applications et application PDF par défaut</a>).</li>
<li>Supprimez l'AppImage.</li>
</ol>
<p>Pour supprimer aussi vos paramètres et fichiers, supprimez ~/.config/KanzonasPDF et
~/.local/share/KanzonasPDF.</p>
<p><b>L'entrée cachée</b> que garde l'AppImage (~/.local/share/applications/kanzonaspdf.desktop, avec
son icône dans ~/.local/share/icons/hicolor/256x256/apps) ne fait plus rien une fois l'AppImage
supprimé : supprimez-la aussi si vous le souhaitez.</p>


<h2 id="macos">KanzonasPDF sous macOS</h2>
<p class="intro">KanzonasPDF pour les Mac équipés d'une puce Apple, sous forme d'image disque. Ce chapitre décrit
ce qui diffère de Windows.</p>
<h3 id="macos-0">Installer</h3>
<ol>
<li>Depuis la page Releases, téléchargez <b>KanzonasPDF-macos-arm64.dmg</b>.</li>
<li>Ouvrez l'image disque et faites glisser KanzonasPDF sur le dossier Applications situé à côté.</li>
<li>Éjectez l'image disque.</li>
</ol>
<p>Il est destiné aux Mac équipés d'une puce Apple (M1 ou plus récente : menu Pomme &gt; À propos de ce Mac indique Puce Apple
M...) et à macOS 14.4 (Sonoma) ou version ultérieure. Il n'existe pas encore de version pour les Mac à processeur Intel ;
elle pourra venir plus tard si des utilisateurs la demandent.</p>
<p class="tip">Démarrez KanzonasPDF depuis Applications, pas depuis l'image disque.</p>
<h3 id="macos-1">La première fois que vous l'ouvrez (Ouvrir quand même)</h3>
<ol>
<li>Ouvrez KanzonasPDF. macOS le bloque et indique qu'Apple n'a pas pu vérifier qu'il ne contient pas de logiciel malveillant :
cliquez sur <b>Terminé</b> (pas sur Placer dans la corbeille).</li>
<li>Ouvrez Réglages Système &gt; <b>Confidentialité et sécurité</b> et faites défiler jusqu'à Sécurité, où il est
indiqué que KanzonasPDF a été bloqué.</li>
<li>Cliquez sur <b>Ouvrir quand même</b> et confirmez avec votre mot de passe ou Touch ID.</li>
<li>Cliquez à nouveau sur <b>Ouvrir quand même</b>.</li>
</ol>
<p>macOS le bloque parce que KanzonasPDF n'est pas encore signé ni notarié par Apple. Ensuite, il
s'ouvre comme n'importe quelle autre app. macOS redemande après l'installation d'une nouvelle version.</p>
<p class="tip">Ne faites cela qu'avec une image disque provenant de la page Releases de ce projet. Vous pouvez d'abord la vérifier
dans Terminal avec <code>shasum -a 256 KanzonasPDF-macos-arm64.dmg</code> : le résultat doit
correspondre à la ligne du fichier dans SHA256SUMS.txt de la version.</p>
<h3 id="macos-2">Ouvrir des PDF</h3>
<p>Double-cliquez sur un PDF, utilisez Ouvrir avec dans le Finder, faites glisser des PDF sur KanzonasPDF dans le Dock, ou utilisez
<b>Fichier &gt; Ouvrir...</b>. Un PDF ouvert pendant que KanzonasPDF est en cours d'exécution s'ouvre dans un nouvel onglet de la même
fenêtre.</p>
<h3 id="macos-default">Ouvrir tous les PDF avec lui</h3>
<ol>
<li>Sélectionnez un PDF dans le Finder et choisissez Fichier &gt; Lire les informations.</li>
<li>Choisissez KanzonasPDF sous Ouvrir avec.</li>
<li>Cliquez sur <b>Tout modifier...</b>.</li>
</ol>
<h3 id="macos-3">Touches</h3>
<p>Là où ce manuel indique Ctrl, appuyez sur Command (&#8984;), et là où il indique Alt, appuyez sur Option
(&#8997;) :</p>
<ul>
<li>Ctrl+S correspond à Command-S, et Ctrl+molette à Command avec la molette de la souris.</li>
<li>Ctrl+clic correspond à Command-clic, et Alt+clic à Option-clic.</li>
</ul>
<p>Les menus, les info-bulles et le tableau <a href="#shortcuts">Raccourcis clavier</a> de ce
manuel affichent les touches du Mac. À propos, Préférences et <b>Quitter</b> se trouvent dans le menu KanzonasPDF, à gauche
de Fichier.</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Touches</th><th>Commande</th></tr>
<tr><td>Command-K</td><td>Préférences</td></tr>
<tr><td>Command-Q</td><td>Quitter : ferme toutes les fenêtres, en demandant quoi faire des modifications non enregistrées</td></tr>
<tr><td>Command-Option-F</td><td>Remplacer le texte (Command-H masque l'app sur un Mac)</td></tr>
</table>
<p>Pour les touches de fonction (F1 ce manuel, F2 le mode CAO, F11 le plein écran, F12 le mode nuit...), maintenez fn enfoncée sur la plupart des
claviers Mac. Si macOS utilise une touche pour lui-même, modifiez-la dans <b>Affichage &gt; Raccourcis clavier...</b>
ou dans Réglages Système &gt; Clavier.</p>
<p>La touche Suppr (&#9003;) supprime ce qui est sélectionné.</p>
<h3 id="macos-4">Mettre à jour</h3>
<p class="where">Aide &gt; Rechercher des mises à jour...</p>
<ol>
<li>Quand KanzonasPDF vous signale une nouvelle version, cliquez sur <b>Télécharger</b> : cela ouvre la page de la
version.</li>
<li>Téléchargez la nouvelle image disque.</li>
<li>Faites glisser KanzonasPDF sur Applications et choisissez Remplacer.</li>
</ol>
<p>Sur un Mac, KanzonasPDF ne se remplace pas lui-même. Vos paramètres sont conservés. Si macOS bloque la nouvelle
version, autorisez-la de nouveau avec Ouvrir quand même (voir <a href="#macos-1">La première fois que vous
l'ouvrez</a>).</p>
<p class="tip">De temps en temps, une version n'a pas de téléchargement pour Mac (GitHub n'avait aucun Mac libre pour la compiler).
KanzonasPDF sur un Mac ne vous signale que les versions qui en ont un ; il attend donc la suivante.</p>
<h3 id="macos-5">Vos fichiers</h3>
<ul>
<li>Paramètres : ~/Library/Preferences/com.kanzonaspdf.KanzonasPDF.plist</li>
<li>Signatures, images de tampons, votre certificat et sauvegardes : ~/Library/Application
Support/KanzonasPDF/KanzonasPDF</li>
</ul>
<p>Préférences &gt; Général affiche les deux.</p>
<h3 id="macos-6">Polices</h3>
<p>Modifier le texte utilise les polices de /System/Library/Fonts, /Library/Fonts et de votre propre dossier
~/Library/Fonts.</p>
<ul>
<li>Les polices TrueType et OpenType et les collections TrueType (.ttc : la première police du fichier) sont
incorporées.</li>
<li>Les autres types (.dfont, Type 1) ne le sont pas, et Helvetica est utilisée à la place.</li>
</ul>
<h3 id="macos-7">Différences avec Windows</h3>
<ul>
<li>Le premier choix d'Affichage &gt; Thème est <b>Comme le système</b> (l'apparence Clair ou Sombre du
Mac).</li>
<li>La signature numérique utilise votre certificat personnel ou un fichier .pfx/.p12 (il n'y a pas de magasin de certificats
Windows, et le trousseau macOS n'est pas utilisé).</li>
<li>La barre de menus est toujours en haut de l'écran ; Affichage &gt; Afficher la barre de menus n'est donc pas
proposé.</li>
<li>Il n'y a pas de version portable.</li>
</ul>
<h3 id="macos-8">Supprimer</h3>
<p>Faites glisser KanzonasPDF depuis Applications vers la Corbeille. Pour supprimer aussi vos paramètres et fichiers,
supprimez les deux emplacements indiqués dans <a href="#macos-5">Vos fichiers</a>.</p>


<h2 id="shortcuts">Raccourcis clavier</h2>
<p class="intro">Les touches des principales commandes et des principaux outils, et ce que fait la souris avec une touche maintenue enfoncée. Sur
un Mac, le tableau affiche les touches du Mac.</p>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Touches</th><th>Commande</th></tr>
<tr><td>V / H</td><td>Sélection / Main</td></tr>
<tr><td>Espace (maintenue) et glisser</td><td>Déplacer la page, avec n'importe quel outil</td></tr>
<tr><td>Ctrl+E</td><td>Modifier le texte (clic : sélectionner le paragraphe ; double-clic : le modifier ; Alt+double-clic : une ligne ; clic sur un emplacement vide : nouveau texte)</td></tr>
<tr><td>Ctrl+B / Ctrl+I / Ctrl+U (modification de texte)</td><td>Mettre en gras / en italique / souligner les mots sélectionnés</td></tr>
<tr><td>Ctrl+] / Ctrl+[ (modification de texte)</td><td>Texte plus grand / plus petit (les mots sélectionnés, d'un point à la fois)</td></tr>
<tr><td>Ctrl+B (hors modification de texte)</td><td>Ajouter un signet à la vue actuelle</td></tr>
<tr><td>Ctrl+P</td><td>Imprimer (avec aperçu)</td></tr>
<tr><td>Ctrl+N</td><td>Nouveau PDF (page vierge)</td></tr>
<tr><td>Ctrl+O / Ctrl+S / Ctrl+Maj+S</td><td>Ouvrir / Enregistrer / Enregistrer sous</td></tr>
<tr><td>Ctrl+W (ou Ctrl+F4)</td><td>Fermer l'onglet (demande d'abord s'il contient des modifications non enregistrées)</td></tr>
<tr><td>Ctrl+K</td><td>Préférences</td></tr>
<tr><td>Ctrl+;</td><td>Date (la date du jour là où vous cliquez)</td></tr>
<tr><td>Maj+O</td><td>Modifier les objets (les images et formes propres à la page)</td></tr>
<tr><td>Ctrl+Maj+H / U / X</td><td>Surligner / Souligner / Barrer</td></tr>
<tr><td>C / N / T / K</td><td>Commentaire / Note / Zone de texte / Bulle d'appel</td></tr>
<tr><td>B</td><td>Point numéroté</td></tr>
<tr><td>R / E / O / D / Y</td><td>Rectangle / Ellipse / Cercle / Nuage / Polygone</td></tr>
<tr><td>L / A / Maj+L / P</td><td>Ligne / Flèche / Polyligne / Stylo</td></tr>
<tr><td>M / X</td><td>Tampon / Gomme</td></tr>
<tr><td>G / I</td><td>Signer / Initiales</td></tr>
<tr><td>Maj+M / Maj+A / Maj+C</td><td>Longueur / Surface / Comptage</td></tr>
<tr><td>Maj+D</td><td>Cote</td></tr>
<tr><td>Maj+R</td><td>Caviarder</td></tr>
<tr><td>Maj+E</td><td>Effacer le contenu</td></tr>
<tr><td>Maj+P</td><td>Capturer une zone</td></tr>
<tr><td>Ctrl+molette</td><td>Zoomer autour du pointeur (défilement vers le haut et vers le bas dans le mode de souris CAO)</td></tr>
<tr><td>Maj+molette</td><td>Défilement vers la gauche et vers la droite</td></tr>
<tr><td>Alt+molette</td><td>Agrandir ou réduire une signature, des initiales ou un tampon avant de les placer</td></tr>
<tr><td>Maj (pendant le dessin)</td><td>Lignes à 45&deg;, carrés et cercles</td></tr>
<tr><td>Maj+clic (outil de dessin)</td><td>Commencer une nouvelle annotation par-dessus une annotation existante</td></tr>
<tr><td>Ctrl+clic, Ctrl+glisser</td><td>Sélectionner plusieurs annotations</td></tr>
<tr><td>Ctrl+clic sur un lien (tout outil, tout mode de souris)</td><td>Ouvrir le lien, aussi sur une annotation transformée en lien (un simple clic avec l'outil Main)</td></tr>
<tr><td>Ctrl+clic du milieu sur un lien</td><td>Sa destination dans un nouvel onglet (lecture seule) ou dans la vue fractionnée (un simple clic du milieu avec l'outil Main)</td></tr>
<tr><td>Échap</td><td>Effacer la sélection / poser l'outil (retour à l'outil du mode de souris : Main, Sélection, ou Modifier les objets en mode CAO) / annuler une commande CAO ou un cadre de sélection commencé</td></tr>
<tr><td>Suppr</td><td>Supprimer ce qui est sélectionné : les annotations et, en mode CAO, aussi les objets du dessin</td></tr>
<tr><td>Ctrl+Z / Ctrl+Maj+Z</td><td>Annuler / Rétablir</td></tr>
<tr><td>Ctrl+C / Ctrl+X / Ctrl+V</td><td>Copier / couper / coller (texte, annotations, images, pages ; avec Modifier les objets, les images, formes et texte propres à la page, vers n'importe quelle page ou n'importe quel document)</td></tr>
<tr><td>Ctrl+A</td><td>Sélectionner tout le texte de la page (toutes les pages dans la liste des pages)</td></tr>
<tr><td>Ctrl+D</td><td>Dupliquer les annotations sélectionnées (avec Modifier les objets, le texte, les images et les formes sélectionnés ; les pages, dans la liste des pages)</td></tr>
<tr><td>Suppr (dans la liste des pages)</td><td>Supprimer les pages sélectionnées</td></tr>
<tr><td>Ctrl+L</td><td>Verrouiller la sélection (les annotations sélectionnées)</td></tr>
<tr><td>Ctrl+G / Ctrl+Maj+G</td><td>Grouper / Dissocier les annotations sélectionnées, ou les lignes, formes et images sélectionnées de la page</td></tr>
<tr><td>Ctrl+Maj+] / Ctrl+] / Ctrl+[ / Ctrl+Maj+[</td><td>Mettre au premier plan / Avancer / Reculer / Mettre en arrière-plan</td></tr>
<tr><td>Gauche / Droite, Pg préc / Pg suiv</td><td>Page précédente / suivante</td></tr>
<tr><td>Origine / Fin</td><td>Première / dernière page</td></tr>
<tr><td>Ctrl+Alt+G</td><td>Aller à la page (la zone de page)</td></tr>
<tr><td>Tab / Maj+Tab</td><td>Champ de formulaire suivant / précédent (Espace ou Entrée le remplit)</td></tr>
<tr><td>Touches fléchées (quelque chose de sélectionné)</td><td>Le déplacer de 1 pt ; avec Maj, de 10 pt ; avec Ctrl, de 0,1 pt</td></tr>
<tr><td>Ctrl+Maj+Plus / Moins</td><td>Faire pivoter la page vers la droite / la gauche</td></tr>
<tr><td>Ctrl+Maj+Haut / Bas</td><td>Déplacer la page vers le haut / le bas</td></tr>
<tr><td>Ctrl+Plus (ou Ctrl+=) / Ctrl+Moins</td><td>Zoom avant / Zoom arrière</td></tr>
<tr><td>Ctrl+2 / Ctrl+0 / Ctrl+3 / Ctrl+1</td><td>Pleine largeur / page entière / ajuster au contenu / taille réelle</td></tr>
<tr><td>Ctrl+F, Entrée / F3, Maj+Entrée / Maj+F3</td><td>Rechercher, résultat suivant, résultat précédent</td></tr>
<tr><td>Ctrl+H</td><td>Remplacer le texte</td></tr>
<tr><td>Ctrl+Maj+N</td><td>Déplacer l'onglet vers une nouvelle fenêtre</td></tr>
<tr><td>Ctrl+Tab / Ctrl+Maj+Tab</td><td>Onglet suivant / onglet précédent</td></tr>
<tr><td>Alt+Bas / Alt+Haut</td><td>Commentaire suivant / précédent</td></tr>
<tr><td>Alt+Gauche / Alt+Droite</td><td>Retour / Avancer (là où vous étiez avant un saut)</td></tr>
<tr><td>F1</td><td>Ce manuel</td></tr>
<tr><td>Ctrl+Maj+P</td><td>Palette de commandes</td></tr>
<tr><td>Ctrl+F1</td><td>Réduire le ruban / le développer à nouveau</td></tr>
<tr><td>Ctrl+Maj+M</td><td>Afficher la barre de menus activé / désactivé (disposition en ruban)</td></tr>
<tr><td>F2</td><td>Souris : CAO activé / désactivé (désactivé revient à Standard ou à Main, selon ce que vous aviez)</td></tr>
<tr><td>Lettres, Entrée (mode CAO)</td><td>Saisir une commande dans la ligne de commande (M Déplacer, CO Copier, RO Faire pivoter...) ; Entrée l'exécute et, sur une ligne vide, répète la dernière. Les raccourcis d'outils à une lettre ne s'appliquent pas en mode CAO (ceux avec Maj+lettre, si), sauf si Préférences &gt; Souris désactive la saisie dans la ligne de commande.</td></tr>
<tr><td>F12</td><td>Mode nuit (lignes blanches sur noir) activé / désactivé</td></tr>
<tr><td>Ctrl+R</td><td>Règles activées / désactivées</td></tr>
<tr><td>F11 (ou Ctrl+Maj+L) / F5</td><td>Plein écran (Échap pour le quitter) / Présentation</td></tr>
<tr><td>B / W / L (présentation)</td><td>Écran noir / écran blanc / pointeur laser</td></tr>
<tr><td>Ctrl+molette / Ctrl+Plus / Ctrl+Moins / Ctrl+0 (présentation)</td><td>Zoomer là où se trouve le pointeur / zoom avant / zoom arrière / page entière</td></tr>
<tr><td>Alt+Gauche / Alt+Droite (présentation)</td><td>Retour à la page qu'un lien a quittée / de nouveau en avant</td></tr>
<tr><td>Ctrl+5 / Ctrl+6 / Ctrl+7 / Ctrl+8</td><td>Page unique / Continu / Deux pages / Deux pages en continu</td></tr>
<tr><td>Ctrl+4</td><td>Mode Lecture (le texte de la page remis en forme)</td></tr>
<tr><td>Ctrl+Maj+V / Ctrl+Maj+B</td><td>Lire à voix haute cette page / tout le document</td></tr>
<tr><td>Ctrl+Maj+C / Ctrl+Maj+E</td><td>Suspendre ou reprendre / arrêter la lecture à voix haute</td></tr>
<tr><td>Ctrl+Maj+A</td><td>Défilement automatique (Haut / Bas : plus lent / plus rapide)</td></tr>
<tr><td>Molette maintenue + glisser</td><td>Déplacer la vue (tout outil)</td></tr>
<tr><td>Alt (pendant le dessin ou le glissement)</td><td>Pas d'accrochage</td></tr>
<tr><td>Maj ou Ctrl (clic sur un point d'une commande CAO)</td><td>Horizontalement ou verticalement à partir du point précédent</td></tr>
<tr><td>F4 / F6 / F7 / F8 / F9 / F10</td><td>Miniatures des pages / Panneau Propriétés / Liste des annotations / Coffre à outils / Signets / Vue fractionnée</td></tr>
</table>
<p>Sous Windows et Linux, Rétablir est aussi Ctrl+Y, et Alt+F4 est <b>Fichier &gt; Quitter</b>.</p>
<h3 id="shortcuts-change">Modifier les raccourcis</h3>
<p class="where">Affichage &gt; Raccourcis clavier... ; onglet Affichage &gt; Aide &gt; Raccourcis</p>
<ol>
<li>Ouvrez <b>Affichage &gt; Raccourcis clavier...</b>. Saisissez du texte dans <b>Filtrer</b> pour trouver une commande.</li>
<li>Cliquez sur le raccourci de la commande et appuyez sur la nouvelle combinaison de touches. Retour arrière l'efface.</li>
<li>Cliquez sur <b>OK</b>. Les modifications s'appliquent dans toutes les fenêtres.</li>
</ol>
<ul>
<li>Une touche ne peut être utilisée que par une seule commande : si deux commandes en partagent une, rien n'est modifié tant que
vous n'avez pas corrigé le conflit.</li>
<li>Une touche que vous avez attribuée vous-même à une commande reste la vôtre : un nouveau raccourci par défaut qu'une version ultérieure donne à
une autre commande ne la prend pas. Cette commande n'affiche alors aucun raccourci ; Tout réinitialiser par défaut
le lui rend.</li>
<li><b>Tout réinitialiser par défaut</b> rétablit immédiatement les raccourcis intégrés.</li>
</ul>
<p class="tip">Ctrl+Maj+Plus et Ctrl+Maj+Moins font toujours pivoter la page, quels que soient les réglages
ici.</p>
"""
