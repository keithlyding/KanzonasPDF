"""The user manual in Spanish (Latin America): Help > User manual (F1) when the interface is in
Spanish (manual.manual_html() picks it).

A translation of manual.MANUAL with the same HTML: the same <h2 id="..."> chapters (ids in
English), tables, lists and links. Names from the interface are written exactly as
kanzonas/locale/es.po translates them (without the & accelerator), so the build's check that
every menu command is in the manual also works in Spanish. Keep it in step with the English.
"""

MANUAL = """
<h1>Manual del usuario de KanzonasPDF</h1>
<p>Un lector y editor de PDF gratuito. Elija un capítulo abajo, o en el contenido de la izquierda (los temas de cada capítulo están debajo de él). O busque: escriba en el cuadro de arriba; los lugares encontrados se muestran a la izquierda, Enter (o F3) va al siguiente y Shift+Enter (Shift+F3) al anterior. Las flechas de arriba, o Alt+Izquierda y Alt+Derecha, vuelven atrás y adelante por los lugares que ha abierto. Con una herramienta elegida, F1 abre su tema. A&minus; y A+ (Ctrl+menos, Ctrl+más) cambian el tamaño del texto. El último capítulo, <b>Todos los comandos</b>, muestra cada comando con su método abreviado y lo que hace.</p>

<h2 id="start">Primeros pasos</h2>
<p class="intro">Abra, cree y guarde archivos PDF, y oriéntese en la ventana: la cinta arriba,
los paneles a los lados y la barra de abajo.</p>
<h3 id="start-0">Abrir un PDF</h3>
<p class="shortcut">Ctrl+O</p>
<p class="where">Archivo &gt; Abrir...; Archivo &gt; Abrir recientes</p>
<ol>
<li>Elija <b>Archivo &gt; Abrir...</b>, o arrastre un archivo a la ventana.</li>
<li>Elija el PDF.</li>
</ol>
<p>Cada archivo se abre en su propia pestaña, en la página y con el zoom con que lo dejó. La
pestaña de delante tiene una línea azul arriba; los nombres de las demás se ven un poco más
tenues. La flecha del extremo derecho de las pestañas muestra la lista de todos los documentos
abiertos: elija uno para verlo, por muchos que haya.</p>
<p>Si KanzonasPDF ya está abierto, un PDF que se abre desde el Explorador, un correo electrónico o
un navegador se abre en una nueva pestaña en él, y la ventana pasa al frente (se restaura si
estaba minimizada). Abrir un archivo que ya está abierto cambia a su pestaña; si el archivo
cambió en el disco desde que se abrió, la pestaña lo muestra tal como está ahora (y pregunta
antes si la pestaña tiene cambios sin guardar).</p>
<h3 id="start-1">Crear un PDF nuevo</h3>
<p class="shortcut">Ctrl+N</p>
<p class="where">Archivo &gt; Nuevo PDF...; pestaña Páginas</p>
<ol>
<li>Elija <b>Archivo &gt; Nuevo PDF...</b>.</li>
<li>Elija el tamaño de página (Carta, Legal, Tabloide, ANSI C a E, ARCH A a E, A4 a A0) y la
orientación vertical u horizontal.</li>
</ol>
<p>Se abre una pestaña llamada Sin título 1 con una página en blanco. Agregue páginas con
<b>Páginas &gt; Insertar página en blanco después de la actual</b> o <b>Páginas &gt; Insertar
páginas desde archivo...</b> (archivos PDF e imágenes), y dibuje, escriba o firme en él como en
cualquier PDF. No se guarda en ningún lugar hasta que usted lo guarda: Guardar pregunta dónde,
como Guardar como, y al cerrarlo después de hacer cambios se le pregunta si desea guardarlo.</p>
<p class="tip">Marque <b>No volver a preguntar</b> para usar siempre el tamaño que eligió.
Cámbielo, o vuelva a hacer que se le pregunte, en Preferencias &gt; Páginas y visualización &gt;
Tamaño de página del nuevo PDF.</p>
<p>Sin ningún documento abierto, Insertar página en blanco crea un PDF nuevo de la misma manera,
e Insertar páginas desde archivo crea un PDF nuevo, sin guardar, a partir de los archivos que
elija. Cuando los archivos incluyen imágenes, Insertar páginas desde archivo ofrece <b>Hacer las
imágenes buscables (reconocer texto, OCR)</b>, como Crear PDF desde imágenes (la misma opción,
recordada): las páginas hechas a partir de imágenes reconocen su texto una vez insertadas.</p>
<h3 id="start-2">Guardar</h3>
<p class="shortcut">Ctrl+S</p>
<p class="where">Archivo &gt; Guardar; Archivo &gt; Guardar como...</p>
<p><b>Guardar como...</b> (Ctrl+Shift+S) guarda con otro nombre o en otra carpeta. Guardar está atenuado mientras no hay nada que guardar (ningún cambio desde la última vez que
se guardó). Para una copia de archivo, vea <b>Guardar como PDF/A</b> en
<a href="#document">Herramientas de documento</a>.</p>
<p>Un archivo abierto en una pestaña nunca se sobrescribe: Guardar como, Guardar como PDF/A,
Extraer páginas, Combinar archivos, las copias que guardan Comprimir, Sello de tiempo y la firma
digital, y un archivo adjunto guardado avisan de que el archivo está abierto y no escriben nada.
Cierre antes su pestaña o guarde con otro nombre. (Guardar como con el nombre del propio
documento simplemente lo guarda.)</p>
<h3 id="start-undo">Deshacer y rehacer</h3>
<p class="shortcut">Ctrl+Z</p>
<p class="where">Editar &gt; Deshacer; Editar &gt; Rehacer; las flechas a la izquierda de las
pestañas de la cinta</p>
<p><b>Rehacer</b> es Ctrl+Y o Ctrl+Shift+Z. Lo que estaba seleccionado sigue seleccionado al deshacer o rehacer (salvo que el paso lo
quite). Se conservan hasta 100 pasos. Cada paso guarda solo lo que cambió la edición, así que
deshacer y rehacer son rápidos y los 100 pasos caben incluso en PDF muy grandes. El historial
sigue sin superar un límite de memoria (256 MB por documento, 512 MB para todos los documentos
abiertos juntos; los pasos más antiguos se descartan primero).</p>
<p class="tip">Si Deshacer se pone gris antes de volver al punto de partida, los pasos anteriores
quedan fuera de los 100 que se conservan (o del límite de memoria) y no se pueden deshacer. El
archivo tal como se abrió sigue en el disco hasta que lo guarde encima.</p>
<h3 id="start-5">Cerrar KanzonasPDF</h3>
<p class="shortcut">Alt+F4</p>
<p class="where">Archivo &gt; Salir</p>
<p>Con un documento abierto, se le pide que lo guarde si tiene cambios sin guardar. Con varios
documentos abiertos se le hace una sola pregunta: enumera los que tienen cambios sin guardar y
ofrece <b>Guardar todo</b>, <b>No guardar</b> o <b>Cancelar</b> (Cancelar mantiene todo
abierto). Cuando ninguno tiene cambios sin guardar, pregunta "¿Cerrarlos todos y salir?";
desactive esa pregunta en Preferencias &gt; Inicio y apertura &gt; <b>Preguntar antes de cerrar
KanzonasPDF con varios documentos abiertos</b>. Cerrar una pestaña (<b>Archivo &gt; Cerrar
pestaña</b>, Ctrl+W) solo pregunta por ese documento.</p>
<h3 id="start-6">Cinta</h3>
<p>Los comandos se agrupan en pestañas: Inicio, Marcas, Dibujo, Medir, Organizar, Revisar,
Proteger, Formularios, Páginas, Imprimir, Ver, Lectura y CAD. Abrir, guardar, imprimir, deshacer,
rehacer, Atrás y Adelante están a la izquierda de las pestañas, y el cuadro Buscar (con su número
de coincidencias y sus flechas arriba y abajo) está a su derecha.</p>
<p align="center"><img src="kz:ribbon/Home/Tools"><br><span class="cap">El grupo Herramientas de
la pestaña Inicio</span></p>
<p>La pestaña <b>Marcas</b> solo tiene marcas: comentarios, notas, cuadros de texto, llamadas,
sellos, leyendas, formas e iconos de archivos adjuntos. Las marcas siguen siendo editables en
cualquier visor de PDF (Adobe Reader, navegadores) hasta que las acopla. Todo lo demás que agregue
(imágenes, texto escrito con Editar texto, firmas, iniciales, fechas) se escribe en la propia
página, de modo que en un visor se ve y se comporta como acoplado; Editar texto y Editar objetos
(pestaña Inicio) siguen pudiendo cambiarlo aquí, como pueden hacerlo Acrobat y PDF-XChange.</p>
<p>La cinta es compacta: dos filas de botones, y cada pestaña cabe en una pantalla de 1366
píxeles de ancho, en inglés, español e italiano. Los comandos que se usan menos comparten un
botón con una flecha al lado: haga clic en el botón para el comando que muestra, o en la flecha
para los demás (el botón muestra luego el último usado).</p>
<ul>
<li>Pestaña Inicio: la flecha de Resaltado tiene Resaltado de área, Subrayado y Tachado; la de
Comentario tiene Nota; la de Cuadro de texto tiene Llamada; la de Firmar tiene Iniciales. Alejar
y Acercar son iconos debajo de Tamaño real.</li>
<li>Pestaña Marcas: la flecha de Resaltado tiene Resaltado de área; la de Comentario tiene Nota;
la de Llamada tiene Cuadro de texto.</li>
<li>Pestaña Páginas: la flecha de Encabezado y pie tiene Marca de agua y Fondo; la de Extraer
tiene Reemplazar.</li>
</ul>
<p>Otros están en la lista de la flecha estrecha al final de un grupo: Configuración de
cuadrícula junto a los interruptores de ajuste, Subir y Bajar en el grupo Ordenar de la pestaña
Páginas, Archivos adjuntos y Referencias a planos en su grupo Documento, Contraer y Nombres de
grupo en el grupo Cinta de la pestaña Ver, Alinear en el grupo Modificar de la pestaña CAD. Si la
ventana es demasiado estrecha para una pestaña, desplácela lateralmente con la rueda del mouse o
con la barra delgada que hay debajo.</p>
<p><b>Cambiar la cinta</b> (menú Ver):</p>
<ul>
<li><b>Ver &gt; Mostrar nombres de grupo en la cinta</b> agrega un nombre debajo de cada grupo de
botones (la cinta queda un poco más alta, como en Microsoft Office).</li>
<li><b>Ver &gt; Mostrar barra de menús</b> (Ctrl+Shift+M) oculta o muestra la barra de menús
Archivo, Editar, Ver... Cuando está oculta, el botón &#9776; a la derecha de las pestañas de la
cinta tiene todos los menús, y todos los métodos abreviados de teclado siguen funcionando.</li>
<li><b>Ver &gt; Contraer cinta</b> (Ctrl+F1, o doble clic en una pestaña) muestra solo los nombres
de las pestañas; haga clic en una pestaña para abrirla de nuevo.</li>
<li>Desmarque <b>Ver &gt; Cinta (en lugar de barras de herramientas)</b> para usar las barras de
herramientas compactas clásicas (el zoom, el número de página y Buscar vuelven entonces a la barra
de herramientas superior).</li>
</ul>
<p>Los menús siempre tienen todos los comandos. El menú <b>Herramientas</b> tiene todas las
herramientas: primero Seleccionar, Mano, Editar texto y Editar objetos, y las demás en submenús
por tipo: Marcas, Formas, Medir, Firmar, Campos de formulario, Herramientas de página y
Dibujo.</p>
<h3 id="start-statusbar">Barra inferior</h3>
<p>Abajo a la derecha: la navegación de páginas (primera, anterior, número de página, siguiente,
última página), Ajustar página, Ajustar al ancho, Tamaño real, un control deslizante de zoom y el
cuadro de zoom con alejar y acercar, como PDF-XChange Editor. Luego el tamaño de la página y
dónde está el puntero en ella ("8.50 &times; 11.00 in&nbsp;&nbsp;(1.25, 3.40)": desde la esquina
superior izquierda de la página tal como se ve, en las unidades de las reglas), <b>Reutilizar</b>,
y la escala del dibujo de la página actual (en rojo cuando no tiene ninguna; haga clic en ella
para establecerla).</p>
<p><b>Reutilizar</b> activado (lo predeterminado): después de dibujar una marca, su herramienta
queda elegida para la siguiente. Desactivado: se vuelve a la herramienta del modo del mouse
(Seleccionar, Mano o Editar objetos), como el botón Reuse de Bluebeam. En ambos casos lo que
dibujó queda seleccionado, así que Propiedades lo cambia.</p>
<p class="tip">Un mensaje de la barra inferior demasiado largo para el espacio a la izquierda de
los controles de página termina en «...»: pase el mouse sobre él para leerlo entero.</p>
<h3 id="start-3">Paneles</h3>
<p class="where">Menú Ver; la franja de paneles del borde izquierdo</p>
<p>Teclas: F4 Páginas, F9 Marcadores, F6 Propiedades, F8 Caja de herramientas, F7 Lista de marcas, F10 Vista dividida.</p>
<p>Páginas, Marcadores, Capas, Objetos y Conjuntos empiezan a la izquierda, Propiedades y la Caja
de herramientas a la derecha, la Lista de marcas abajo. <b>Ver &gt; Panel de capas</b>, <b>Panel
de objetos</b> y <b>Panel de conjuntos</b> abren y cierran los otros tres (Ver &gt; Métodos
abreviados de teclado... puede darles teclas). Cada tecla, comando de menú e icono de la franja de
paneles abre su panel, o lo cierra cuando está a la vista.</p>
<p><b>Varios paneles a la vez:</b> los paneles abiertos del mismo lado se apilan uno encima de
otro. Arrastre el asa entre dos de ellos para dar más altura a uno, y el asa entre los paneles y
la página para ensanchar ese lado.</p>
<p><b>Mover un panel:</b> arrástrelo por su título al otro lado o a otro lugar del suyo (encima o
debajo de los paneles que hay allí), o sobre otro panel para que los dos sean pestañas de un mismo
panel. O haga clic con el botón derecho en su título &gt; <b>Mover al lado izquierdo</b> o
<b>Mover al lado derecho</b>; el resto de ese menú enumera los paneles y las barras de
herramientas que se pueden mostrar u ocultar.</p>
<p>Los paneles que tenía abiertos al cerrar KanzonasPDF (sus lados, sus tamaños y cuál está
delante donde los paneles son pestañas) vuelven la próxima vez que se inicia. Una ventana a la que
se saca una pestaña empieza con los paneles de la ventana de la que viene. La Vista dividida
siempre se inicia cerrada.</p>
<h3 id="start-7">Franja de paneles</h3>
<p class="where">Los iconos del borde izquierdo</p>
<p>Abren los paneles Páginas, Marcadores, Capas, Objetos, Conjuntos, Propiedades, Caja de
herramientas y Lista de marcas, tantos a la vez como quiera; un icono iluminado es un panel a la
vista. Haga clic de nuevo en un icono iluminado para cerrar su panel y tener más espacio para la
página (un panel que es una pestaña detrás de otro pasa primero al frente). El icono de Archivos
adjuntos también está allí.</p>
<p class="tip"><b>Ver &gt; Mostrar franja de paneles (borde izquierdo)</b> oculta la franja; el
menú Ver y el botón de cerrar de cada panel siguen abriendo y cerrando los paneles.</p>
<h3 id="start-4">Un documento en su propia ventana</h3>
<p class="shortcut">Ctrl+Shift+N</p>
<p class="where">Ver &gt; Mover pestaña a una nueva ventana; clic derecho en una pestaña &gt;
Mover a una nueva ventana</p>
<p>Para un segundo monitor: arrastre una pestaña hacia arriba o hacia abajo fuera de la barra de
pestañas y suéltela, o use uno de los comandos de arriba. El documento no se vuelve a abrir: los
cambios sin guardar y el historial de deshacer se trasladan con él. Suelte una pestaña sobre las
pestañas de otra ventana de KanzonasPDF (o haga clic con el botón derecho en ella &gt; <b>Mover a
la ventana</b>) para moverla allí.</p>
<p>Cada ventana tiene sus propios paneles, herramientas y cuadro Buscar, con la misma
configuración. Las opciones de vista (cuadrícula, ajuste, cuadros de comentario, resaltar campos
de formulario, mostrar marcas, revisar ortografía, tema, modo del mouse) son las mismas en todas
las ventanas: al cambiar una, el menú de cada ventana la sigue.</p>
<p>Cerrar la última pestaña de una ventana separada cierra esa ventana. Cerrar la ventana
principal (la primera) las cierra todas, y volver a abrir los últimos archivos al iniciar trae de
vuelta los documentos de todas las ventanas, en la ventana principal. Cerrar una ventana separada
con varios documentos pregunta solo por los documentos de esa ventana.</p>
<h3 id="start-8">Paleta de comandos</h3>
<p class="shortcut">Ctrl+Shift+P</p>
<p class="where">Ayuda &gt; Paleta de comandos...; pestaña Ver</p>
<ol>
<li>Abra la paleta de comandos.</li>
<li>Escriba algunas letras de lo que quiere hacer.</li>
<li>Elija el comando en la lista; Enter ejecuta el primero.</li>
</ol>
<p>Todos los comandos de menú y todas las herramientas están allí con su menú y su método
abreviado, así que no hay que buscar nada en la cinta. Las letras solo tienen que aparecer en
orden ("gd com" encuentra Guardar como, "gir izq" encuentra Girar página a la izquierda), y los
comandos que ejecutó desde la paleta últimamente aparecen primero.</p>
<h3 id="start-13">Tema</h3>
<p class="where">Ver &gt; Tema</p>
<p>Igual que Windows (Igual que el sistema en Linux y macOS), Claro u Oscuro. Los menús, también
los del clic derecho, siguen el tema; el gris alrededor de las páginas sigue gris.</p>
<p><b>Ver &gt; Mostrar etiquetas de texto en las barras de herramientas</b> agrega nombres debajo
de los iconos. Coloque el puntero sobre cualquier botón o cuadro de la barra de herramientas o de
la cinta para ver una información sobre herramientas que indica qué hace y su método abreviado de
teclado (el que haya establecido en Métodos abreviados de teclado); un botón que agrupa varias
herramientas (Formas, Medir) nombra la herramienta que muestra y su tecla. En la pestaña CAD
indica las letras que se escriben en la línea de comandos (Mover: escriba M y presione
Enter).</p>
<h3 id="start-9">Modo nocturno (líneas blancas sobre negro)</h3>
<p class="shortcut">F12</p>
<p class="where">Menú Ver; pestaña Ver; Preferencias &gt; Páginas y visualización</p>
<p>Dibuja las páginas como una pantalla de CAD. La luminosidad se invierte y los colores se
conservan, de modo que las líneas y el texto negros se vuelven blancos sobre una hoja negra,
mientras que una línea roja sigue siendo roja y un resaltado amarillo sigue siendo amarillo. Las
imágenes y los escaneos también se invierten, como un negativo.</p>
<p>Solo cambia la pantalla: la impresión, la exportación, Capturar área y el archivo guardado son
los mismos de siempre. Su elección se recuerda.</p>
<h3 id="start-10">Mejorar líneas finas</h3>
<p class="where">Menú Ver; Preferencias &gt; Páginas y visualización; activado de forma
predeterminada</p>
<p>Cada línea se dibuja con al menos un píxel de pantalla de ancho, como la opción del mismo
nombre de Acrobat. Los dibujos de CAD usan líneas muy finas (una décima de punto o menos); con su
ancho real cubren solo parte de un píxel de pantalla al alejar y se ven de un gris pálido. Con
esta opción activada siguen oscuras y legibles con cualquier zoom.</p>
<p>Solo cambia la pantalla: la impresión, la exportación, el OCR, Comparar y el archivo guardado
usan los anchos de línea reales. Su elección se recuerda.</p>
<h3 id="start-11">Mostrar grosores de línea</h3>
<p class="where">Menú Ver; la flecha del grupo Visualización de la pestaña Ver; Preferencias &gt;
Páginas y visualización; activado de forma predeterminada</p>
<p>Las líneas se dibujan con el grosor que les da el dibujo. Desactívelo para dibujar cada línea
del dibujo de la página fina, de un píxel de pantalla, como hacen los programas de CAD con los
grosores de línea ocultos: un contorno grueso y una línea de cota fina se ven iguales, y las
líneas cercanas siguen separadas al alejar. Las marcas conservan su propio ancho.</p>
<p>Solo cambia la pantalla: la impresión, la exportación, el OCR, Comparar y el archivo guardado
usan los anchos de línea reales. Su elección se recuerda.</p>
<h3 id="start-12">Marcas fuera de la página</h3>
<p>Ponga marcas, imágenes y planos capturados en cualquier lugar del gris alrededor de una página:
junto a un plano, u otros planos pegados al lado para volver a juntar un plano repartido en varias
hojas (Capturar área, Mayús+P, los mantiene nítidos). Una página con marcas junto a ella recibe
solo el espacio que necesitan, en esos lados (el mismo a la izquierda y a la derecha, para que las
páginas sigan alineadas; con dos páginas lado a lado, la página siguiente se aparta para que nada
quede tapado). Un clic o un arrastre en el gris va a la página más cercana.</p>
<p>Esas marcas se guardan en el archivo, pero <b>no se imprimen</b> salvo que lo elija en la
ventana Imprimir (Marcas fuera de las páginas), y otros programas de PDF como Acrobat no las
muestran (en Acrobat, como mucho se ven al alejar), así que úselas para sus propias notas.</p>
<p class="tip">Para dar el espacio a todos, use <b>Páginas &gt; Agregar espacio alrededor de la
página...</b>: ese espacio es parte de la página.</p>
<ul>
<li><b>Ver &gt; Ajustar página y marcas</b> (también en la lista del cuadro de zoom) muestra una
página con todo lo que tiene al lado; Ajustar página y Ajustar al ancho ajustan las páginas como
siempre.</li>
<li><b>Revisar &gt; Mostrar marcas</b> oculta o muestra todas; <b>Mostrar marcas en la
página</b> y <b>Mostrar marcas fuera de las páginas</b> ocultan un tipo u otro (con las de fuera
ocultas, el espacio alrededor de las páginas se cierra).</li>
<li>Sanear documento y Quitar la información oculta (al aplicar censuras) quitan las marcas que
están por completo fuera de una página.</li>
</ul>
<p>La primera vez en un documento que algo que dibuja, pega o mueve sale de la página,
KanzonasPDF pregunta cómo se imprimen esas marcas: <b>No imprimirlas</b>, <b>Misma hoja</b> u
<b>Hoja extra</b>. Su respuesta es como empieza la ventana Imprimir (allí puede cambiarlo).
Marque <b>No volver a preguntar</b> para que no pregunte más.</p>
<h2 id="free">Gratuito</h2>
<p>Las versiones oficiales de KanzonasPDF siguen siendo gratuitas para uso personal y comercial: sin suscripciones, sin vencimiento de prueba, sin niveles de funciones de pago, sin cuenta obligatoria ni servicio en la nube de pago obligatorio. Las donaciones opcionales nunca desbloquean funciones. El código fuente está disponible bajo la licencia GNU AGPL-3.0.</p>

<h2 id="install">Instalar, actualizar y desinstalar</h2>
<ul>
<li>Ejecute <b>KanzonasPDF-v&lt;versión&gt;-setup.exe</b> (el instalador tiene un icono azul; el programa en sí es rojo). No se necesitan derechos de administrador: se
instala para su cuenta de Windows (elija "todos los usuarios" en la primera página si es administrador y
lo desea así). Agrega un acceso directo en el menú Inicio, opcionalmente un acceso directo en el escritorio, y ofrece
KanzonasPDF como aplicación para abrir archivos PDF.</li>
</ul>
<h3 id="install-1">Convertirla en su aplicación predeterminada para PDF</h3>
<p>Windows no permite que los instaladores lo hagan sin preguntar. Haga clic con el botón derecho en
cualquier PDF &gt; Abrir con &gt; Elegir otra aplicación &gt; KanzonasPDF, y marque "Usar siempre esta aplicación".</p>
<h3 id="install-2">Miniaturas en el Explorador de archivos</h3>
<p>Cuando KanzonasPDF es su aplicación
predeterminada para PDF, las carpetas del Explorador muestran la primera página de cada PDF en
lugar del icono de KanzonasPDF (en la vista Iconos medianos o mayor). Se dibujan con el mismo motor
de PDF que KanzonasPDF, y Windows las ejecuta fuera del propio Explorador. Un PDF con contraseña
muestra el icono. Las vistas previas (el panel de vista previa del Explorador, Alt+P, y la vista
previa de adjuntos de Outlook) las da el visor de PDF propio de Windows: Outlook solo usa visores
instalados para todo el equipo, así que KanzonasPDF no añade uno propio (con uno, Outlook decía
"no hay ningún visor instalado" para los PDF). Si una carpeta sigue mostrando iconos,
Windows está mostrando las imágenes que guardó de antes: se vuelven a dibujar cuando cambian los
archivos, o de inmediato después de limpiar "Miniaturas" en el Liberador de espacio en disco.
Las versiones portátiles no las añaden (no cambian nada en Windows).</p>
<ul>
<li>Abrir otro PDF mientras KanzonasPDF se está ejecutando lo abre en una nueva pestaña de la misma ventana.</li>
</ul>
<h3 id="install-4">Actualizar</h3>
<p>Use <b>Actualizar ahora</b> en el aviso de actualización o en Ayuda &gt; Buscar
actualizaciones. KanzonasPDF descarga el nuevo instalador solo desde GitHub y solo lo ejecuta cuando el
sha256 del archivo coincide con el resumen publicado con esa versión; pide guardar los documentos abiertos,
se cierra, instala la nueva versión sobre esta (para usted, o para todos los usuarios con el aviso de
administrador de Windows si así se instaló) y se vuelve a iniciar. También puede ejecutar usted mismo el
instalador más reciente sobre el anterior; no hace falta desinstalar primero. De cualquier forma se instala
en el mismo lugar y conserva su configuración, sus firmas, sus sellos y su caja de herramientas. Windows mantiene
cargada la parte de miniaturas en un <b>COM Surrogate</b> una vez que el Explorador ha
mostrado la miniatura de un PDF: el instalador lo cierra (Windows lo vuelve a iniciar cuando hace falta); si lo
ejecuta usted, el instalador lo muestra en "Preparando la instalación", con <b>Cerrar automáticamente las
aplicaciones</b> elegido. Si una actualización no termina, KanzonasPDF lo dice la próxima vez que se inicia, con el
registro del instalador, y ofrece ejecutar ese instalador con sus ventanas, que muestran qué lo impide. <b>Desinstalar:</b> Configuración de Windows &gt; Aplicaciones, o el desinstalador de la carpeta de instalación.</p>
<h3 id="install-5">Versión portátil</h3>
<p class="where"><b>KanzonasPDF-portable.zip</b></p>
<p>No requiere instalación. Descomprima la carpeta KanzonasPDF
en cualquier lugar (una memoria USB, una unidad de red, su carpeta Documentos) y ejecute KanzonasPDF.exe. Gracias al
archivo portable.txt que contiene, su configuración, sus firmas, sus imágenes de sellos y su certificado se guardan en una
carpeta <b>data</b> junto al programa en lugar de en el registro y las carpetas de usuario del equipo, de modo que
viajan con la carpeta. El título de la ventana y Ayuda &gt; Acerca de indican <b>(portátil)</b> cuando
esta copia se ejecuta en modo portátil. Mantenga toda la carpeta junta. La descarga tiene el mismo nombre en todas las versiones
(KanzonasPDF-portable.zip, con una carpeta KanzonasPDF dentro), así que la ruta del programa nunca tiene que
cambiar. <b>Para actualizar</b>, use <b>Actualizar ahora</b> en el aviso de actualización o en Ayuda &gt; Buscar
actualizaciones: KanzonasPDF descarga el nuevo zip portátil solo desde GitHub, y solo lo instala
cuando el sha256 del archivo coincide con el resumen publicado con esa versión. Pide guardar los documentos
abiertos, se cierra, reemplaza sus archivos de programa en la misma carpeta y se vuelve a iniciar. También puede hacerlo a mano: cierre
KanzonasPDF y descomprima la nueva descarga sobre la misma carpeta, reemplazando los archivos. Su carpeta data se conserva y, si convirtió KanzonasPDF.exe en su aplicación predeterminada para PDF
(Configuración de Windows &gt; Aplicaciones &gt; Aplicaciones predeterminadas), sigue siendo la predeterminada. Sugerencia: si Extraer todo de
Windows sugiere un nombre de carpeta nuevo, cámbielo por la carpeta que ya usa.
(Abrir un archivo adjunto sigue usando la carpeta temporal de Windows).</p>
<h3 id="install-6">Versión de PortableApps.com</h3>
<p class="where">KanzonasPDF Portable, para la plataforma PortableApps.com</p>
<p>Su configuración y sus archivos se guardan en la carpeta <b>Data</b> del paquete, y la plataforma PortableApps.com
la actualiza, de modo que KanzonasPDF no busca actualizaciones ni ofrece Actualizar ahora a menos que
vuelva a activar Ayuda &gt; Buscar actualizaciones automáticamente. Ambas versiones portátiles siguen a su memoria
USB a una nueva letra de unidad: si Abrir recientes muestra E:\\Docs\\plan.pdf y la memoria ahora es F:,
abre F:\\Docs\\plan.pdf.</p>
<h3 id="install-7">Ayuda &gt; Buscar actualizaciones</h3>
<p>Pregunta a GitHub si se ha publicado una versión más reciente de KanzonasPDF.
Un cuadro le indica la respuesta. Si hay una versión más reciente, muestra las <b>novedades desde su versión</b>: las
notas breves de cada versión más reciente que la suya, de la más nueva a la más antigua (en español o en italiano cuando KanzonasPDF
está en ese idioma y las notas lo tienen; si no, en inglés); <b>Descargar</b> abre la página de la versión en su navegador y <b>Actualizar ahora</b> actualiza esta
copia en el mismo lugar (vea más arriba; no en la versión de PortableApps.com, que su plataforma actualiza). La búsqueda
automática, en cambio, muestra un aviso en la parte inferior de la ventana con <b>Novedades</b> (las mismas notas),
<b>Actualizar ahora</b>, <b>Descargar</b>, <b>Omitir esta versión</b> y <b>Más tarde</b>. No se descarga ni se instala
nada hasta que hace clic en un botón.
Con Ayuda &gt; <b>Buscar actualizaciones automáticamente</b> marcado (el valor predeterminado), la aplicación busca
discretamente una vez al día: unos segundos después de iniciarse, y otra vez cada día mientras sigue abierta. Cuando no hay
nada más reciente, la barra de estado lo dice durante unos segundos ("Actualizaciones comprobadas: Tiene la última
versión"). Desmárquelo para no contactar nunca con GitHub. Si su red bloquea GitHub, la búsqueda automática simplemente
no encuentra nada.</p>
<h3 id="install-8">Ayuda &gt; Informar un problema o sugerir una idea...</h3>
<p>Abre la página de KanzonasPDF en GitHub en
su navegador, con formularios para informar un error o proponer una idea (se necesita una cuenta gratuita de GitHub para enviar
uno). Describa lo que hizo y lo que ocurrió; por favor, no adjunte archivos PDF confidenciales. Los problemas de
seguridad (censura, contraseñas, firmas) tienen allí su propio formulario privado.</p>
<ul>
<li>La descarga <b>KanzonasPDF-windows.zip</b> es el mismo programa sin el archivo portable.txt: se ejecuta
desde cualquier carpeta, pero guarda la configuración en el equipo, como la versión instalada.</li>
</ul>

<h2 id="linux">KanzonasPDF en Linux</h2>
<h3 id="linux-0">Instalar</h3>
<p>Descargue <b>KanzonasPDF-x86_64.AppImage</b> de la página Releases, hágalo ejecutable (clic derecho &gt; Propiedades &gt; Permisos &gt; Permitir ejecutar el archivo como programa, o <code>chmod +x KanzonasPDF-x86_64.AppImage</code>) y haga doble clic en él. No necesita instalación ni permisos de administrador. Si no se abre y menciona FUSE o libfuse.so.2, instale FUSE 2 (Ubuntu 22.04 y Debian 12: <code>sudo apt install libfuse2</code>; Ubuntu 24.04 y posteriores: <code>sudo apt install libfuse2t64</code>; Fedora: <code>sudo dnf install fuse-libs</code>) o ábralo con <code>--appimage-extract-and-run</code>.</p>
<h3 id="linux-1">Menú de aplicaciones y aplicación predeterminada para PDF</h3>
<p>Archivo &gt; Preferencias &gt; General &gt; <b>Agregar KanzonasPDF al menú de aplicaciones y abrir los PDF con él</b> agrega una entrada de menú y un icono solo para su usuario (en ~/.local/share) y hace que KanzonasPDF abra los archivos PDF. Desmárquelo para quitarlos de nuevo; la aplicación que abría los PDF antes vuelve a ser la predeterminada. Si usted había creado una entrada de menú llamada kanzonaspdf.desktop, se aparta mientras está la de KanzonasPDF y vuelve cuando desmarca la opción. Algunos escritorios muestran la nueva entrada solo después de cerrar sesión y volver a iniciarla. Si mueve la AppImage, ábrala una vez desde su nuevo lugar y la entrada del menú la sigue.</p>
<h3 id="linux-2">Actualizar</h3>
<p><b>Actualizar ahora</b> (en el aviso de actualización o en Ayuda &gt; Buscar actualizaciones) descarga la nueva AppImage solo desde GitHub, comprueba que su sha256 coincida con el publicado con la versión, la pone en lugar del archivo anterior (mismo nombre y lugar, así que la entrada del menú y la aplicación predeterminada siguen funcionando), le pide que guarde los documentos abiertos, se cierra y abre la nueva versión. Si deja un documento abierto, la nueva versión se abrirá la próxima vez que abra KanzonasPDF. Si la AppImage está en una carpeta que usted no puede cambiar, se abre la página de la versión: descargue el nuevo archivo y reemplace el anterior usted mismo. Si inicia la AppImage con --appimage-extract-and-run, la nueva versión se inicia de la misma manera. Ejecutado desde el código fuente, KanzonasPDF solo avisa de las nuevas versiones.</p>
<h3 id="linux-3">Sus archivos</h3>
<p>La configuración se guarda en ~/.config/KanzonasPDF/KanzonasPDF.conf; las firmas, las imágenes de sellos, su certificado y las copias de seguridad, en ~/.local/share/KanzonasPDF/KanzonasPDF (Preferencias &gt; General muestra ambos). Al cerrar sesión o apagar el equipo (o con Ctrl+C o al cerrar la terminal desde la que se inició KanzonasPDF) con cambios sin guardar se conservan copias de seguridad, que se ofrecen en el próximo inicio, como en Windows.</p>
<h3 id="linux-4">Fuentes</h3>
<p>Editar texto usa las fuentes instaladas para fontconfig (/usr/share/fonts, ~/.local/share/fonts, ~/.fonts...): las fuentes TrueType y OpenType se incrustan (también las colecciones TrueType, .ttc, como la mayoría de las fuentes chinas, japonesas y coreanas: la primera fuente del archivo); una fuente Type 1 no, y se usa Helvetica en su lugar. Sans Serif, Serif y Monospace usan la fuente que su sistema muestra para ellas.</p>
<h3 id="linux-5">Diferencias con Windows</h3>
<p>La primera opción de Ver &gt; Tema es <b>Igual que el sistema</b> (el modo claro u oscuro del escritorio); la firma digital usa su certificado personal o un archivo .pfx/.p12 (no hay almacén de certificados de Windows); para imprimir hace falta una impresora configurada en el sistema (CUPS); las ventanas Abrir y Guardar son las del escritorio o las de Qt.</p>
<h3 id="linux-6">Quitar</h3>
<p>Desmarque la opción de Preferencias de arriba y luego elimine la AppImage. Para quitar también su configuración y sus archivos, elimine ~/.config/KanzonasPDF y ~/.local/share/KanzonasPDF.</p>


<h2 id="macos">KanzonasPDF en macOS</h2>
<h3 id="macos-0">Instalar</h3>
<p>En la página Releases, descargue <b>KanzonasPDF-macos-arm64.dmg</b>. Es para Mac con Apple silicon (M1 o posterior: menú Apple &gt; Acerca de este Mac dice Chip Apple M...) y macOS 14.4 (Sonoma) o posterior. Todavía no hay versión para Mac con procesador Intel; puede llegar más adelante si la gente la pide. Abra la imagen de disco, arrastre KanzonasPDF a la carpeta Aplicaciones que está a su lado y luego expulse la imagen de disco (abra KanzonasPDF desde Aplicaciones, no desde la imagen de disco).</p>
<h3 id="macos-1">La primera vez que lo abre (Abrir igualmente)</h3>
<p>KanzonasPDF aún no está firmado ni notarizado por Apple, así que macOS lo detiene la primera vez y dice que Apple no pudo verificar que esté libre de malware. Cierre el aviso con <b>OK</b> o <b>Aceptar</b> (no con Trasladar a la Papelera). Luego abra Ajustes del Sistema &gt; <b>Privacidad y seguridad</b>, desplácese hasta Seguridad, donde dice que se bloqueó KanzonasPDF, haga clic en <b>Abrir igualmente</b>, confirme con su contraseña o Touch ID y vuelva a hacer clic en <b>Abrir igualmente</b>. Después se abre como cualquier otra aplicación. macOS vuelve a preguntar después de instalar una nueva versión. Hágalo solo con una imagen de disco de la página Releases de este proyecto; puede comprobarla antes en Terminal con <code>shasum -a 256 KanzonasPDF-macos-arm64.dmg</code>: el resultado debe coincidir con la línea del archivo en SHA256SUMS.txt de la versión.</p>
<h3 id="macos-2">Abrir archivos PDF</h3>
<p>Haga doble clic en un PDF, use Abrir con en el Finder, arrastre archivos PDF a KanzonasPDF en el Dock o use Archivo &gt; Abrir. Un PDF abierto mientras KanzonasPDF se ejecuta se abre como una nueva pestaña en la misma ventana. Para abrir todos los PDF con él: seleccione un PDF en el Finder, elija Archivo &gt; Obtener información, escoja KanzonasPDF en Abrir con y haga clic en <b>Cambiar todo...</b>.</p>
<h3 id="macos-3">Teclas</h3>
<p>Donde este manual dice Ctrl, pulse Comando (&#8984;), y donde dice Alt, pulse Opción (&#8997;): Ctrl+S es Comando-S, Ctrl+clic es Comando-clic, Alt+clic es Opción-clic, Ctrl+rueda es Comando con la rueda del ratón. Los menús, la información sobre herramientas y la tabla de métodos abreviados de teclado de este manual muestran las teclas del Mac. Acerca de, Preferencias (Comando-K) y <b>Salir</b> (Comando-Q, que cierra todas las ventanas y pregunta por los cambios sin guardar) están en el menú KanzonasPDF, a la izquierda de Archivo. Reemplazar texto es Comando-Opción-F (Comando-H oculta la aplicación en un Mac). Para las teclas de función (F1 este manual, F11 modo CAD, F12 modo nocturno...) mantenga pulsada fn en la mayoría de los teclados de Mac; si macOS usa una tecla para sí mismo, cámbiela en Ver &gt; Métodos abreviados de teclado o en Ajustes del Sistema &gt; Teclado. La tecla Eliminar (&#9003;) elimina lo seleccionado.</p>
<h3 id="macos-4">Actualizar</h3>
<p>KanzonasPDF le avisa cuando hay una nueva versión (Ayuda &gt; Buscar actualizaciones); en un Mac no se reemplaza a sí mismo. <b>Descargar</b> abre la página de la versión: descargue la nueva imagen de disco, arrastre KanzonasPDF a Aplicaciones y elija Reemplazar. Su configuración se conserva. Si macOS detiene la nueva versión, vuelva a permitirla con Abrir igualmente (arriba). De vez en cuando una versión no tiene descarga para Mac (GitHub no tenía un Mac libre para crearla); KanzonasPDF en un Mac solo le avisa de las versiones que la tienen, así que espera a la siguiente.</p>
<h3 id="macos-5">Sus archivos</h3>
<p>La configuración se guarda en ~/Library/Preferences/com.kanzonaspdf.KanzonasPDF.plist; las firmas, las imágenes de sellos, su certificado y las copias de seguridad, en ~/Library/Application Support/KanzonasPDF/KanzonasPDF (Preferencias &gt; General muestra ambos).</p>
<h3 id="macos-6">Fuentes</h3>
<p>Editar texto usa las fuentes de /System/Library/Fonts, /Library/Fonts y su propia carpeta ~/Library/Fonts: las fuentes TrueType y OpenType y las colecciones TrueType (.ttc: la primera fuente del archivo) se incrustan; otros tipos (.dfont, Type 1) no, y se usa Helvetica en su lugar.</p>
<h3 id="macos-7">Diferencias con Windows</h3>
<p>La primera opción de Ver &gt; Tema es <b>Igual que el sistema</b> (el aspecto claro u oscuro del Mac); la firma digital usa su certificado personal o un archivo .pfx/.p12 (no hay almacén de certificados de Windows y no se usa el llavero de macOS); la barra de menús está siempre en la parte superior de la pantalla, así que no se ofrece Ver &gt; Mostrar barra de menús; no hay versión portátil.</p>
<h3 id="macos-8">Quitar</h3>
<p>Arrastre KanzonasPDF desde Aplicaciones a la Papelera. Para quitar también su configuración y sus archivos, elimine los dos lugares de arriba.</p>


<h2 id="navigate">Desplazarse por el documento</h2>
<p class="intro">Pasar páginas, saltar y volver, acercar y desplazar, seguir y crear vínculos,
buscar y reemplazar texto, y ver dos lugares a la vez.</p>
<h3 id="navigate-0">Página siguiente / anterior</h3>
<p class="where">Ver &gt; Ir a; los botones &#9664; &#9654; junto al número de página en la
barra inferior</p>
<ul><li>Página siguiente o anterior: flecha derecha o izquierda, Av Pág o Re Pág.</li><li>Primera o última página: Inicio o Fin.</li><li>Ir a la página: Ctrl+G.</li></ul>
<p>Escriba un número de página en el cuadro de página y presione Enter para ir a ella. <b>Ver
&gt; Ir a &gt; Ir a la página...</b> (Ctrl+G) pone el cursor en el cuadro de página, listo para
un número. Con las barras de herramientas clásicas, los botones y el cuadro de página están en la
barra de herramientas.</p>
<p>Ver &gt; Ir a también tiene <b>Página siguiente</b>, <b>Página anterior</b>, <b>Primera
página</b> y <b>Última página</b>, así que la paleta de comandos y la línea de comandos CAD
también los encuentran ("página siguiente", "última página").</p>
<h3 id="navigate-1">Atrás / Adelante</h3>
<p class="shortcut">Alt+Left / Alt+Right</p>
<p class="where">Ver &gt; Ir a &gt; Atrás y Adelante; las flechas junto a Deshacer y Rehacer, a
la izquierda de las pestañas de la cinta; los dos primeros elementos al hacer clic derecho en la
página</p>
<p><b>Atrás</b> vuelve a donde estaba antes de un salto, en el mismo lugar y con el mismo zoom,
y <b>Adelante</b> avanza otra vez después de Atrás. Un salto es:</p>
<ul><li>seguir un vínculo, también un vínculo a otro PDF (Atrás vuelve al documento en el que
estaba, abriéndolo de nuevo si cerró su pestaña);</li><li>un marcador, Ir a la página, Primera
página o Última página, o una página elegida en el panel Páginas;</li><li>una marca elegida en la
lista de marcas o con Comentario siguiente / anterior, o una hoja elegida en un conjunto;</li>
<li>la primera coincidencia de una búsqueda (las siguientes no agregan pasos).</li></ul>
<p>Desplazarse y la página siguiente o anterior no son saltos. Se guardan hasta 100 pasos en
cada sentido; un salto nuevo después de Atrás empieza de nuevo desde ahí. Un vínculo a una
página muestra esa página desde el lugar que indica el vínculo, también en hojas giradas un
cuarto de vuelta, y nunca tan abajo que la página salga de la ventana.</p>
<h3 id="navigate-2">El lugar de un vínculo aparte</h3>
<p class="where">Clic central en un vínculo; Preferencias &gt; Mouse &gt; Clic central en un
vínculo abre</p>
<ol><li>Haga clic con el botón central en un vínculo a una página del mismo documento (con Ctrl
presionado, como lo necesita el clic izquierdo, salvo con la herramienta Mano).</li><li>La
primera vez, elija dónde se abre: en una <b>pestaña nueva</b> del documento, a la derecha de su
propia pestaña, o en la <b>vista dividida</b>. Marque <b>Recordar mi elección</b> para que no
vuelva a preguntar.</li></ol>
<p>Ve a dónde lleva el vínculo sin dejar donde está. La pestaña nueva es de solo lectura, y su
nombre lo dice: "(solo lectura)". Sigue cada cambio hecho en la pestaña propia del documento,
pero se edita, se marca, se guarda y se deshace allí (Guardar y Deshacer en la pestaña de solo
lectura actúan sobre ella). Cerrar la pestaña de solo lectura deja el documento abierto, y cerrar
el documento cierra sus pestañas de solo lectura. La vista dividida también es de solo
lectura.</p>
<p class="tip">Mantener presionada la rueda y arrastrar sigue moviendo la página: solo un clic con
el botón central abre el vínculo.</p>
<h3 id="navigate-3">Acercar / Alejar</h3>
<p class="shortcut">Ctrl+Plus / Ctrl+Minus</p>
<p class="where">Menú Ver; pestaña Inicio &gt; Zoom; el control deslizante y el cuadro de zoom
de la barra inferior</p>
<p>Ctrl+rueda del mouse también acerca y aleja. <b>Ajustar al ancho</b> es Ctrl+2, <b>Ajustar página</b> Ctrl+0 y <b>Tamaño real</b> Ctrl+1.</p>
<p>En el cuadro de zoom, escriba un porcentaje del 10% al 6400%: 25.5 y 25,5 funcionan igual, y
1,000 es 1000%. Un zoom que no es un porcentaje entero se muestra con un decimal.</p>
<p>Con la rueda del mouse la página sigue al instante, algo borrosa, y se dibuja nítida en cuanto
la rueda se detiene. Los planos pesados y los escaneos grandes se completan igual después de
cualquier zoom o desplazamiento, primero el centro de la ventana, así la ventana nunca los
espera.</p>
<p><b>Ajustar al ancho</b> y <b>Ajustar página</b> siguen ajustando cuando la ventana o un panel
lateral cambian de tamaño, hasta que usted elige un zoom. Los documentos se abren con Ajustar al
ancho, en la página donde estaba la última vez; cambie las dos cosas en Preferencias &gt; Inicio
y apertura (<b>Zoom al abrir</b> y <b>Volver a abrir en la página donde estaba la última
vez</b>).</p>
<p class="tip">Un documento muy largo no puede acercarse tanto: todas sus páginas, una debajo de
otra, deben caber en el tamaño máximo que una ventana puede dibujar.</p>
<h3 id="navigate-4">Miniaturas de páginas</h3>
<p class="shortcut">F4</p>
<p class="where">Ver &gt; Miniaturas de páginas; pestaña Ver &gt; Paneles; la franja de
paneles</p>
<p>Muestra u oculta el panel Páginas, una imagen pequeña de cada página. Haga clic en una para
ir a esa página (Atrás vuelve). Vea <a href="#pages">Páginas</a> para mover, agregar y eliminar
páginas allí.</p>
<h3 id="navigate-5">Vínculos del PDF</h3>

<p>Coloque el puntero sobre un vínculo para ver a dónde lleva. Con la herramienta <b>Mano</b>,
haga clic en él (el puntero se convierte en una mano). Con cualquier otra herramienta, en todos
los modos del mouse, haga <b>Ctrl+clic</b> en él (al mantener Ctrl sobre un vínculo se ve una
mano y adónde lleva).</p>
<ul><li>Un vínculo a una página del documento lleva a esa página.</li><li>Una dirección web o de
correo electrónico pregunta primero y luego se abre en su navegador o en su programa de correo
(marque <b>No volver a preguntar</b> para omitir la pregunta a partir de entonces).</li><li>Un
vínculo a otro PDF lo abre en una pestaña nueva; uno a un lugar con nombre del otro archivo lo
abre en ese lugar.</li><li>Un vínculo a otro tipo de archivo pregunta antes de abrirlo. Solo se
abren documentos, imágenes, archivos multimedia y dibujos comunes: los vínculos que iniciarían un
programa, un script o un archivo con macros se rechazan.</li><li>Un vínculo a un archivo de otro
equipo (un recurso compartido de red) pregunta primero; en Windows, abrirlo envía su inicio de sesión de Windows a ese equipo.</li></ul>
<p>Los vínculos que escriben AutoCAD y otros programas de CAD al trazar un conjunto de planos
funcionan así, incluidos los vínculos a archivos cuyos nombres tienen espacios.</p>
<p><b>Cuando el archivo vinculado no está donde dice el vínculo</b> (un índice creado en el
equipo de otra persona apunta a su propia carpeta de usuario, C:\\Users\\<i>su nombre</i>\\...,
o las carpetas se movieron o se sincronizan en otro lugar), KanzonasPDF lo busca desde la carpeta
del documento que está leyendo: el nombre de archivo del vínculo en esa carpeta, o sus últimas
carpetas y el nombre de archivo (Drawings\\14854940.pdf) en esa carpeta o en algunas carpetas por
encima. Si encuentra el archivo, lo abre y la barra de estado indica qué archivo abrió; si no, el
mensaje indica adónde apunta el vínculo y, en Windows, cuándo es la carpeta de usuario de otra
persona.</p>
<p class="tip">Por qué Ctrl: un clic normal selecciona, dibuja sobre o edita aquello sobre lo que
está el vínculo, de modo que trabajar con texto, imágenes o marcas con vínculos nunca abre el
vínculo por accidente.</p>
<h3 id="navigate-6">Convertir cualquier cosa en un vínculo</h3>
<p class="where">Clic derecho en lo seleccionado &gt; Agregar vínculo…</p>
<ol><li>Seleccione lo que debe ser interactivo: <b>palabras</b> con la herramienta Seleccionar,
<b>marcas</b> (sellos, cuadros de texto, formas, imágenes, firmas) o las <b>imágenes, formas y
texto</b> propios de la página con Editar objetos.</li><li>Haga clic con el botón derecho y elija
<b>Agregar vínculo…</b>.</li><li>Escriba una dirección web o de correo electrónico
(www.example.com sirve; se agrega https://) o elija una página de este documento.</li><li>Elija su
<b>Aspecto</b>.</li></ol>
<p>Solo las palabras seleccionadas se vuelven interactivas; una selección de varias líneas crea
un solo vínculo. Los aspectos:</p>
<ul><li><b>Subrayado</b>: una línea azul delgada dibujada en la página (el valor predeterminado
para las palabras).</li><li><b>Recuadro alrededor</b>.</li><li><b>Nada</b> (el valor
predeterminado para imágenes, formas y marcas; el puntero sigue detectando el vínculo).</li></ul>
<p>Las palabras, la imagen o la marca en sí no cambian.</p>
<h3 id="navigate-7">Los vínculos permanecen con aquello sobre lo que están</h3>
<p>Mueva, cambie de tamaño o gire una marca, imagen, forma o párrafo con vínculo, o mueva una
línea con vínculo con Editar texto, y el vínculo (y su subrayado) lo acompaña; elimínelo y su
vínculo también desaparece. Editar palabras con vínculo con Editar texto conserva su vínculo,
incluidos los vínculos que AutoCAD escribe en un conjunto de planos.</p>
<p>Un vínculo recuerda sobre qué se creó, así que solo eso lo lleva consigo: una nube o un
rectángulo dibujado alrededor de palabras con vínculo no se lleva el vínculo de las palabras
cuando se mueve o se elimina. Donde los vínculos se superponen, Quitar vínculo y Editar vínculo
actúan sobre el más pequeño que está bajo el puntero (el vínculo de las palabras, no el de una
nube que las rodea).</p>
<h3 id="navigate-8">Texto de vínculo nuevo</h3>
<p class="where">Pestaña Inicio &gt; Insertar &gt; Vínculos; Herramientas &gt; Herramientas de
página &gt; Vínculos</p>
<ol><li>Elija la herramienta <b>Vínculos</b>.</li><li>Haga clic en una zona vacía del papel o
arrastre un cuadro sobre ella.</li><li>Escriba la dirección o elija una página. <b>Escribir este
texto en la página</b> está marcado, y el texto muestra la dirección a medida que la escribe; si
lo prefiere, escriba sus propias palabras en su lugar ("Nuestro sitio web").</li></ol>
<p>El texto se escribe en la página, en azul y subrayado, con el tamaño de Editar texto para el
texto nuevo (o ajustado al cuadro), y el vínculo lo cubre exactamente.</p>
<p class="tip">Arrastre un cuadro sobre lo que ya está en la página (un dibujo, un escaneo) para
que esa zona sea interactiva sin escribir nada.</p>
<h3 id="navigate-9">Cambiar o quitar un vínculo</h3>
<p class="where">Clic derecho en un vínculo &gt; Editar vínculo… o Quitar vínculo; clic en él con
la herramienta Vínculos</p>
<p><b>Editar vínculo…</b> cambia a dónde lleva, su aspecto y las palabras que escribió.
<b>Quitar vínculo</b> quita el vínculo y su subrayado; las palabras o la imagen sobre las que
estaba se quedan, y las palabras que escribió el propio vínculo desaparecen con él. Hacer clic en
un vínculo con la herramienta Vínculos también lo abre para modificarlo, con <b>Eliminar
vínculo</b>.</p>
<p>La herramienta Vínculos muestra los vínculos de la página como cuadros azules discontinuos.
Todas las partes de un vínculo (varias líneas) cambian y desaparecen juntas. Ctrl+Z deshace
cualquiera de estas acciones.</p>
<p class="tip">Para todo un juego de planos, <b>Páginas &gt; Vincular referencias a planos...</b>
crea los vínculos por usted a partir de los números de plano.</p>
<h3 id="navigate-10">Desplazar</h3>
<p class="shortcut">H</p>
<p class="where">Herramientas &gt; Mano; las barras de desplazamiento</p>
<p>Elija la herramienta Mano y arrastre la página, o use las barras de desplazamiento. Con cualquier herramienta, <b>mantenga presionada la barra espaciadora y arrastre</b> o <b>mantenga presionada la rueda del mouse y arrastre</b>: el
puntero es una mano mientras mantiene la barra espaciadora, y al soltarla vuelve la herramienta
(un espacio escrito en un cuadro de texto o en un campo sigue siendo un espacio).
<b>Shift+rueda</b> (o Shift+Left y Shift+Right) siempre desplaza a la izquierda y a la derecha, en todos los modos del mouse,
también donde un paso de la rueda pasaría de página. KanzonasPDF se inicia con la herramienta
Mano en el modo del mouse Mano.</p>
<p class="tip">Sobre una lista desplegable o un cuadro numérico con flechas arriba y abajo, en una
ventana, un panel o la cinta, la rueda desplaza lo que lo contiene y deja su valor como está:
haga clic en él, o use las teclas de flecha o sus flechas, para cambiarlo.</p>
<h3 id="navigate-11">Modo del mouse</h3>
<p class="shortcut">F11</p>
<p class="where">Pestaña Inicio &gt; Mouse (Seleccionar, Mano y CAD); el menú Ver; Preferencias
&gt; Mouse</p>
<p>Tres maneras de trabajar, cada una con sus propias opciones (vea <a href="#preferences">Preferencias</a>). Su elección se recuerda.</p>
<ul><li><b>Mouse: Estándar (flecha, la rueda desplaza)</b>: KanzonasPDF se inicia con la
herramienta Seleccionar (la flecha) y Escape vuelve a ella; la rueda desplaza y Ctrl+rueda acerca
y aleja. En este modo nada arrastra la página: elegir la herramienta Mano (H) da Seleccionar, así
que mantenga presionada la rueda (o la barra espaciadora) y arrastre para mover la página, o
cambie al modo del mouse Mano.</li>
<li><b>Mouse: Mano (arrastrar la página)</b>: se inicia con la herramienta Mano, que solo sirve
para ver: arrastra la página, sigue vínculos y rellena campos de formulario, y nunca selecciona
texto, marcas ni objetos (para eso, elija Seleccionar, V). En este modo el movimiento libre de la
página está activado, así que la Mano arrastra la página a cualquier lugar, aunque quepa en la
ventana. Así se inicia KanzonasPDF la primera vez.</li>
<li><b>Mouse: CAD (la rueda acerca y aleja; mantenga presionada la rueda para desplazar)</b>: como
en AutoCAD, la rueda del mouse acerca y aleja alrededor del cursor y mantener presionada la rueda
mueve la hoja, de modo que puede recorrer un dibujo con cualquier herramienta activa. Como en
Bluebeam, mantenga presionada <b>Ctrl</b> y gire la rueda para desplazarse hacia arriba y hacia
abajo. Las páginas están sobre un lienzo abierto, el puntero es una <b>cruz</b> (excepto con la
Mano), la selección funciona como en CAD y aparece la pestaña <b>CAD</b>, al frente, con Mover,
Copiar, Girar y los demás comandos CAD (vea <a href="#cad">Modo CAD</a>). F11 lo activa, y otra
vez vuelve al modo que tenía.</li></ul>
<h3 id="navigate-12">Movimiento libre de la página (arrastrar la página más allá de sus bordes)</h3>
<p class="where">Menú Ver; bajo la flecha de pestaña Ver &gt; Visualización</p>
<p>Un lienzo abierto alrededor de las páginas, para que la herramienta Mano (o la rueda
presionada) arrastre la página a cualquier lugar, arriba, abajo y a los lados, aunque la página
entera quepa en la ventana, por ejemplo después de Ajustar página.</p>
<p>El menú lo cambia para el modo del mouse en uso; cada modo recuerda su propio ajuste
(activado en el modo Mano, desactivado en el modo Estándar, activado en el modo CAD).</p>
<h3 id="navigate-13">Desplazar una página por paso de la rueda</h3>
<p class="where">Menú Ver; activado de forma predeterminada</p>
<p>Cuando la página entera cabe en la ventana, de arriba abajo y de lado a lado (por ejemplo,
después de <b>Ajustar página</b>), cada paso de la rueda del mouse salta a la página siguiente o
anterior, centrada, en lugar de desplazarse un poco. En cuanto acerca el zoom de modo que algún
borde de la página queda fuera de la ventana, la rueda se desplaza normalmente. Desactívelo para
un desplazamiento continuo. Cada modo del mouse recuerda su propio ajuste; en el modo CAD la rueda
acerca y aleja en su lugar.</p>
<p class="tip">Mantenga presionada <b>Shift</b> para desplazarse a la izquierda y a la derecha en
lugar de pasar de página.</p>
<h3 id="navigate-14">Buscar texto</h3>
<p class="shortcut">Ctrl+F</p>
<p class="where">Editar &gt; Buscar; el cuadro Buscar a la derecha de las pestañas de la
cinta</p>
<ol><li>Presione Ctrl+F.</li><li>Escriba lo que busca.</li><li>Presione Enter (o F3, <b>Buscar siguiente</b>) para la coincidencia siguiente y Shift+Enter (o Shift+F3, <b>Buscar anterior</b>) para la anterior, o use las flechas arriba y abajo junto al cuadro.</li></ol>
<p>El contador junto al cuadro muestra en qué coincidencia está y cuántas hay ("3 de 120"; "Sin
coincidencias" cuando no hay ninguna). Una palabra dividida con un guion al final de una línea
cuenta como una sola coincidencia.</p>
<p>La búsqueda empieza en la página donde está y muestra la primera coincidencia en cuanto la
encuentra. En los documentos largos sigue buscando en el resto en segundo plano (el contador
indica "3 de 120+" y la barra de estado muestra cuántas páginas se han revisado) mientras usted
sigue trabajando. Cambiar el texto o editar el documento inicia una búsqueda nueva.</p>
<p>La coincidencia en la que está se sombrea de naranja con un marco naranja grueso que sigue
siendo lo bastante grande para verlo incluso cuando el zoom está alejado y el texto es diminuto.
En la vista <b>Ajustar página</b>, cada coincidencia trae al frente su página entera,
centrada.</p>
<h3 id="navigate-15">Reemplazar texto...</h3>
<p class="shortcut">Ctrl+H</p>
<p class="where">Editar &gt; Reemplazar texto...</p>
<ol><li>Escriba lo que desea buscar y aquello por lo que desea reemplazarlo.</li><li>Marque
<b>Coincidir mayúsculas y minúsculas</b> o <b>Solo palabras completas</b> si hace falta.</li>
<li>Elija <b>Todas las páginas</b> o esta página.</li><li>Haga clic en <b>Reemplazar
todo</b>.</li></ol>
<p>Cambia el texto propio del PDF (no los comentarios). Cada línea que cambia se vuelve a
escribir como lo hace Editar texto, con la fuente propia de la línea cuando esta tiene los
caracteres, y cada palabra con su propio estilo (negrita, cursiva, color...). Las páginas con
marcas de censura que aún no se han aplicado se omiten (se indica cuáles). Ctrl+Z deshace todo
el reemplazo.</p>
<p class="tip">La línea se vuelve a escribir en su sitio y no se reajusta: cuando el texto nuevo
se mete en otro texto o pasa del borde de la página, Reemplazar texto indica en qué páginas.
Deshágalo, o reajuste el párrafo con Editar texto.</p>
<h3 id="navigate-16">Vista dividida</h3>
<p class="shortcut">F10</p>
<p class="where">Ver &gt; Vista dividida; pestaña Ver &gt; Paneles</p>
<p>Una segunda vista que se desplaza por su cuenta, debajo de los documentos, o a su lado con
<b>Lado a lado</b> en su barra (se recuerda). Arrastre la barra entre ellas para repartir el
espacio. Es solo para mirar: haga los cambios en la vista principal (se ven en las dos).</p>
<p>Su lista muestra <b>El documento de delante</b> (sigue a las pestañas) o cualquier otro
documento abierto, para comparar un plano con una hoja de detalles o una revisión con otra. Si
ese documento se cierra, muestra el de delante.</p>
<p>Marque <b>Sincronizar</b> para desplazar y hacer zoom en las dos vistas a la vez, como Sync de
Bluebeam:</p>
<ul><li><b>Por número de página</b> mantiene la misma página en las dos (dos revisiones de un
juego).</li><li><b>Por las páginas a la vista</b> mantiene emparejadas las dos páginas que se
veían al marcarlo, con sus zooms (un plano y su detalle); mover cualquiera de las vistas mueve la
otra.</li></ul>
<h3 id="navigate-17">Reglas</h3>
<p class="shortcut">Ctrl+R</p>
<p class="where">Ver &gt; Reglas; pestaña Ver &gt; Visualización</p>
<p>Reglas arriba y a la izquierda del documento. Miden la página bajo el puntero (o la página a
la vista) desde su esquina superior izquierda tal como se ve, en unidades de papel: el largo de
la propia página es la franja más clara, y una línea marca dónde está el puntero.</p>
<p>Haga clic con el botón derecho en una regla (o en el cuadrado donde se juntan) para elegir
Pulgadas, Milímetros o Puntos; la posición del puntero en la barra inferior usa las mismas
unidades. La primera vez son pulgadas donde la computadora mide en pulgadas y milímetros en los
demás lugares. Quedan activadas para todos los documentos hasta que las desactive.</p>


<h2 id="reading">Leer con comodidad</h2>
<p>El menú Ver, y la pestaña <b>Lectura</b> de la cinta, tienen formas de leer un documento con
más comodidad: en toda la pantalla, una página o dos lado a lado, como texto grande y sencillo,
o en voz alta.</p>
<h3 id="reading-0">Pantalla completa</h3>
<p class="where">menú Ver, Ctrl+Shift+L</p>
<p>Solo las páginas, en toda la pantalla:
se ocultan las barras de herramientas o la cinta, la barra de menús, los paneles, las pestañas y
la barra de estado. Lleve el puntero hasta el borde superior de la pantalla y baja una barra
delgada con la página anterior y la siguiente, el zoom, las disposiciones de páginas, Vista de
lectura, Leer esta página y <b>Salir de pantalla completa</b>; se va cuando el puntero vuelve a
bajar. <b>Escape</b> sale de la pantalla completa (si hay una herramienta elegida, el primer
Escape la suelta, como siempre, y el siguiente sale; también desde la Vista de lectura), y
también Ctrl+Shift+L otra vez. Todo
vuelve a quedar como estaba. (F11, que muchos programas usan para esto, activa el modo de ratón
CAD en KanzonasPDF, y Ctrl+L bloquea marcas; Ctrl+Shift+L está libre y se parece al Ctrl+L de
Acrobat.)</p>
<h3 id="reading-1">Presentación</h3>
<p class="where">menú Ver, F5</p>
<p>Las páginas de una en una, cada una ajustada a toda la
pantalla sobre fondo negro, para mostrarlas a un público. Página siguiente: clic, Espacio, la
flecha derecha o abajo, Av Pág, Intro o N (o gire la rueda). Página anterior: clic derecho,
Retroceso, la flecha izquierda o arriba, Re Pág o P. <b>Inicio</b> y <b>Fin</b> van a la primera
y a la última página; escriba un número de página y pulse Intro para ir a ella. <b>B</b> (o la
tecla del punto) pone la pantalla en negro y <b>W</b> (o la tecla de la coma) en blanco, para
que el público deje de mirar la diapositiva; cualquier tecla devuelve la página. <b>L</b> muestra
un <b>puntero láser</b>: un punto rojo que sigue al ratón. El puntero del ratón se oculta tras
dos segundos sin moverse. <b>Escape</b> termina la presentación y la ventana muestra la página
en la que terminó. Las marcas se muestran como están en la página (salvo que Mostrar marcas esté
desactivado). La presentación solo muestra el documento: nada en ella cambia el archivo. Un
cambio hecho mientras tanto en la ventana (con la presentación en una segunda pantalla) se ve
enseguida, también Aplicar censuras y Deshacer. F5 otra vez trae la presentación al frente.</p>
<h3 id="reading-2">Disposición de páginas</h3>
<div>(menú Ver), que se recuerda para cada documento, como su
página y su zoom:
<ul>
<li><b>Una sola página</b> (Ctrl+5): una página cada vez. Desplácese hasta su final (rueda, Av
Pág o la flecha abajo al pie de la página) y la página siguiente ocupa su lugar; arriba, Re Pág
o la flecha arriba vuelve al final de la página anterior.</li>
<li><b>Continua</b> (Ctrl+6): las páginas una debajo de otra (como KanzonasPDF las ha mostrado
siempre).</li>
<li><b>Dos páginas</b> (Ctrl+7): dos páginas lado a lado, un par cada vez, que pasan como en
Una sola página.</li>
<li><b>Dos páginas continuas</b> (Ctrl+8): dos páginas lado a lado, los pares uno debajo de
otro.</li>
<li><b>Mostrar la portada aparte</b>: con dos páginas lado a lado, la primera página (la
portada de un libro) queda sola a la derecha, de modo que las páginas izquierda y derecha del
libro coinciden: 2 y 3, 4 y 5, etc. Sin ella, las páginas se emparejan 1 y 2, 3 y 4.</li>
</ul>
Con dos páginas lado a lado, las flechas izquierda y derecha, Página siguiente y Página anterior
avanzan un par entero; Ajustar al ancho ajusta las dos páginas al ancho de la ventana y Ajustar
página el par completo. Todas las herramientas funcionan en cualquier disposición, y también en
pantalla completa (cada cambio es un paso que Deshacer revierte). Con dos páginas lado a lado,
<b>Pegar</b> (Ctrl+V) de Editar objetos pone lo copiado en la página bajo el puntero, una
selección arrastrada de una página a la de al lado se mueve allí, y <b>Mover</b> y <b>Copiar</b>
del modo CAD la llevan a la otra página cuando el segundo punto se hace clic allí.</div>
<h3 id="reading-3">Vista de lectura</h3>
<p class="where">menú Ver, Ctrl+4</p>
<p>El texto de la página en un panel lateral,
recompuesto en párrafos sencillos con letra grande que se ajusta al ancho del panel, para una
pantalla pequeña o una vista cansada. Los títulos son más grandes, como en la página; las
imágenes se omiten. Las columnas se leen en orden (la columna izquierda y luego la derecha), en
la medida en que el texto de la página lo permite. Agrande o reduzca la letra con <b>A+</b> y
<b>A&minus;</b> o con Ctrl+rueda en el panel (se recuerda). El panel sigue la página en la que
está, y el PDF no cambia. Una página escaneada no tiene texto que mostrar hasta que pasa por
Reconocer texto (OCR).</p>
<h3 id="reading-4">Leer en voz alta</h3>
<div>(menú Ver), con las voces propias del equipo (las voces de Windows
en Windows, las voces del sistema en macOS, Speech Dispatcher en Linux):
<ul>
<li><b>Leer esta página</b> (Ctrl+Shift+V) lee la página en la que está.</li>
<li><b>Leer desde el texto seleccionado</b> lee desde el texto que seleccionó con la herramienta
Seleccionar (o desde el principio de la página) hasta el final del documento.</li>
<li><b>Leer todo el documento</b> (Ctrl+Shift+B) lee desde la primera página hasta la última.</li>
<li><b>Pausar o reanudar la lectura</b> (Ctrl+Shift+C) y <b>Detener la lectura</b>
(Ctrl+Shift+E).</li>
</ul>
El texto se lee frase a frase en el orden en que lo lee una persona (los títulos y luego las
columnas, una tras otra). La frase que se está leyendo se sombrea en azul claro en la página y la
palabra que se pronuncia en azul más oscuro (con las voces que indican en qué palabra van), y la
página se desplaza para seguirla. Elija la voz y la velocidad en Archivo &gt; Preferencias &gt;
Lectura. En Linux, instale Speech Dispatcher (el paquete speech-dispatcher, con una voz como
espeak-ng) si la lectura dice que no hay voz disponible.</div>
<h3 id="reading-5">Desplazamiento automático</h3>
<p class="where">menú Ver, Ctrl+Shift+A</p>
<p>El documento se desplaza
despacio por sí solo. Las flechas arriba y abajo lo hacen más lento o más rápido (la velocidad
se recuerda), y Escape o Desplazamiento automático otra vez lo detiene. En Una sola página y Dos
páginas también pasa las páginas.</p>


<h2 id="cad">Modo CAD: selección y la pestaña CAD</h2>
<p>En el modo del mouse <b>CAD</b> (Ver &gt; Mouse: CAD, F11) KanzonasPDF selecciona y edita como un programa CAD.
Empieza con <b>Editar objetos</b>, que selecciona todo a la vez: las líneas, el texto y las imágenes propios del
dibujo y las marcas dibujadas encima (nubes, líneas, notas...), en una sola selección. Mover, Copiar, Girar, Escalar,
Simetría, Alinear, Matriz y Eliminar trabajan entonces sobre todo junto, y un solo Ctrl+Z lo deshace (el texto del
dibujo solo se mueve: no se copia, gira, escala ni refleja). <b>Seleccionar</b> (la pestaña CAD, o V cuando las letras
no van a la línea de comandos) selecciona del mismo modo solo sus marcas, o los caracteres del texto de la página.</p>
<p><b>Solo clics, como en AutoCAD:</b> en el modo CAD nunca se mantiene presionado el botón del mouse. Lo que otros
programas hacen arrastrando aquí es <b>clic, mover, clic</b>: haga clic para empezar (la primera esquina de un recuadro de
selección, un pinzamiento, lo seleccionado, el primer punto de una forma), mueva el mouse sin presionar ningún botón (lo
que está haciendo sigue al puntero, así lo ve antes de que se haga) y vuelva a hacer clic para terminar. <b>Escape</b> o
un <b>clic derecho</b> lo detiene y lo deja todo como estaba. Presionar, arrastrar y soltar cuenta como un clic y un
movimiento: al soltar no se hace nada, el clic siguiente lo termina. Cada clic, mover, clic se deshace con un solo Ctrl+Z.
Mantener presionada la <b>rueda</b> y arrastrar sigue desplazando la vista, también a mitad de camino. (Preferencias &gt;
Mouse, CAD: desactive <b>Clic, mover, clic</b> para arrastrar en su lugar.)</p>
<h3 id="cad-0">Clic</h3>
<p>Haga <b>clic</b> en algo para agregarlo a la selección. <b>Shift+clic</b> lo quita. <b>Escape</b> borra toda la
selección, también justo después de escribir una letra para la línea de comandos o de un clic que empezó un cuadro de
selección. Hacer clic en el papel vacío conserva la selección. Una marca está encima del dibujo, así que un clic sobre ella
toma la marca. Una marca bloqueada no se toma. <b>En varias páginas:</b> lo seleccionado en una página sigue seleccionado (con un contorno azul de trazos) mientras agrega a la selección en otra; Supr lo elimina todo en un solo paso (un Deshacer lo devuelve todo), y los demás comandos (mover, las flechas, Copiar, Propiedades...) trabajan con lo seleccionado en la página en la que está.</p>
<ul>
<li>Las <b>teclas de flecha</b> desplazan toda la selección, los objetos del dibujo y las marcas juntos. Haga clic derecho en
una marca para ver su propio menú, y en los objetos del dibujo para ver el suyo.
<b>Cambiar el tamaño:</b> una marca seleccionada muestra sus propios controladores (las esquinas y los lados de un
rectángulo, los extremos de una línea); las formas e imágenes propias del dibujo muestran controladores a su alrededor;
varios elementos (o marcas junto con objetos del dibujo) muestran un solo recuadro con controladores alrededor de todos.
Haga clic en un controlador y queda <b>activo</b>: sigue al puntero; vuelva a hacer clic donde va. Una esquina conserva
las proporciones (mantenga presionada Shift mientras lo mueve y en el segundo clic para cambiar el tamaño libremente;
Shift en el primer clic quita un elemento de la selección). Todo el cambio se deshace
con un solo Ctrl+Z. El texto propio del dibujo solo se mueve. <b>Doble clic</b> en un texto para editarlo: el texto propio
de la página se abre en Editar texto, el texto de una marca (un cuadro de texto, una nota, el comentario de una forma) en
su editor.
Lo seleccionado se dibuja con <b>línea discontinua</b> (trazos azules sobre blanco, así se ve incluso sobre una línea azul)
con pequeños <b>pinzamientos</b> azules en sus extremos y esquinas, como en AutoCAD.</li>
<li>Antes de hacer clic, el puntero muestra lo que tomaría un clic: sobre algo que puede tomar (una marca, o con Editar
objetos la línea, el texto o la imagen propios del dibujo) la cruz muestra un pequeño <b>cuadro de selección</b> en el
centro, como en AutoCAD, y ese elemento se <b>atenúa</b> (se dibuja más claro) mientras el puntero está encima, así ve lo
que tomarán Mover, Copiar, Simetría, Escalar y los demás comandos. Lo que ya está seleccionado no se atenúa (se dibuja con
línea discontinua), una marca bloqueada no muestra ninguno de los dos, y ninguno aparece mientras un comando pide puntos.</li>
</ul>
<h3 id="cad-3">Clic, mover, clic</h3>
<p>Haga clic en el papel vacío, mueva el puntero (el recuadro lo sigue) y vuelva a hacer
clic. De izquierda a derecha es una <b>ventana azul</b> de línea continua: toma lo que queda completamente dentro. De
derecha a izquierda es un <b>recuadro de captura verde</b> de línea discontinua: toma todo lo que toca, incluida una
línea que lo atraviese. La primera esquina se marca en cuanto hace clic, y la barra de estado pide la otra esquina. Un
clic rápido cuenta como clic aunque el mouse se haya movido un poco al presionar, y hacer clic otra vez en la primera
esquina conserva el recuadro. Presionar en el papel vacío, arrastrar y soltar también empieza un recuadro: su otra
esquina es el clic siguiente. Escape descarta un recuadro empezado. Mantenga presionada Shift en el segundo clic para
quitar elementos en lugar de agregarlos. Un recuadro (o un lazo) también puede empezar y terminar en el <b>área gris
alrededor de la página</b>, útil cuando la hoja está cubierta. Una forma rellena o una imagen que cubre toda la hoja (un
fondo, un escaneo) cuenta aquí como papel vacío: un clic en ella empieza un recuadro, y solo una ventana alrededor de toda
la hoja la toma (una forma rellena, también un clic justo en su borde).</p>
<h3 id="cad-4">Lazo</h3>
<p>, lo único del modo CAD que mantiene presionado el botón, así que está desactivado salvo que active
<b>Mantenga presionado el botón y arrastre para dibujar un lazo</b> en Preferencias &gt; Mouse: entonces mantener
presionado el botón y arrastrar desde el papel vacío dibuja un lazo que sigue al puntero. Si al principio lo dibuja hacia
la derecha es un lazo de ventana azul (lo que queda completamente dentro); hacia la izquierda, un lazo de captura verde
(lo que toca). Shift+lazo quita elementos.</p>
<ul>
<li>Con Seleccionar, un recuadro o un lazo que no toma marcas selecciona texto: los caracteres dentro de una ventana, o
los que toca un recuadro de captura (Ctrl+C los copia).</li>
<li>Mientras dibuja un recuadro o un lazo, lo que tomaría <b>brilla</b> (azul para una ventana, verde para un recuadro de
captura), así que ve lo que obtendrá antes del segundo clic (o, con un lazo, antes de soltar); una vez tomado, se dibuja con línea
discontinua y pinzamientos. En un dibujo muy grande se completa en un
momento mientras se mueve.</li>
</ul>
<h3 id="cad-7">Mover</h3>
<p>Haga clic en lo seleccionado para levantarlo: sobre un elemento seleccionado el puntero es la flecha
de cuatro puntas, y después del clic toda la selección (marcas y las líneas, el texto y las imágenes propios de la página
a la vez) sigue al puntero, con su contorno discontinuo, sin presionar ningún botón. Haga clic donde va para dejarla (con el ajuste
igual que al dibujar; también fuera, en el gris junto a la página), o escriba una distancia en
la línea de comandos y presione Enter: se mueve esa distancia hacia el puntero, en la unidad de medida de la página
(12'-6" también sirve), como la entrada directa de distancia de AutoCAD. Un solo paso de deshacer;
Escape o un clic derecho la deja donde estaba. Un clic en cualquier otro lugar selecciona, o empieza un recuadro, y no
mueve nada. El doble clic en una marca seleccionada sigue editando su texto. <b>Mover</b> de la pestaña CAD mueve desde
un punto base.</p>
<h3 id="cad-8">Pinzamientos</h3>
<p>Los <b>pinzamientos</b> funcionan igual: haga clic en uno para activarlo, mueva y haga clic donde va. Son los
controladores cuadrados que cambian el tamaño de una marca, de los objetos del dibujo o del recuadro alrededor de varios
elementos, los dos extremos de una línea y el rombo de su centro que la curva, las esquinas de un polígono, una polilínea
o una medición, y el controlador redondo encima de una forma que la <b>gira</b> (el ángulo se ve mientras mueve; Shift:
pasos de 15&deg;). La barra de estado indica qué hace el clic siguiente.</p>
<ul>
<li>Preferencias &gt; Mouse activa o desactiva cada una de estas funciones (vea Preferencias).</li>
</ul>
<p>La pestaña <b>CAD</b> (y el menú CAD) solo aparece en el modo CAD. Como en AutoCAD, seleccione primero y luego
inicie un comando, o inicie primero el comando: sin nada seleccionado le pide <b>seleccionar objetos</b> (clics,
recuadros, lazos como arriba), y <b>Enter</b> (o un clic derecho) continúa con lo seleccionado. Luego responda a su
indicación en la línea de comandos: haga clic en puntos
de la página (se ajustan a los extremos de las líneas y a las esquinas como con las herramientas de dibujo; mantenga
presionada Alt para no ajustar), escriba un valor y presione Enter, o haga clic en un botón ahí. Mantenga presionada
<b>Mayús</b> o <b>Ctrl</b> al hacer clic en un punto para que quede justo en horizontal o en vertical respecto al punto
anterior, tal como se muestra la página (como el Orto de AutoCAD): un eje de simetría horizontal o vertical, un
movimiento o una copia en una sola dirección. Un punto ajustado a un objeto conserva la otra coordenada de ese objeto,
así que aún puede alinearse con él. Escape (o Cancelar)
detiene un comando; el clic derecho equivale a Enter. Cada cambio se deshace con un Ctrl+Z.</p>
<p>Para que el modo CAD no necesite otra pestaña en el trabajo diario, la pestaña CAD también tiene las herramientas que más
se usan junto a sus comandos (siguen también en sus propias pestañas). Las herramientas parecidas comparten un botón, como en la
cinta de AutoCAD: haga clic en el botón para la herramienta que muestra, o en la flecha de al lado para elegir otra; el botón
muestra luego la última usada (o la herramienta activa). <b>Marcas</b>: Rectángulo (flecha: Nube, Polígono, Máscara), Círculo (flecha: Arco),
Línea (flecha: Polilínea, Curva, Lápiz), Flecha, Cuadro de texto (flecha: Llamada), Sello (flecha: Imagen, Leyenda); en el modo CAD sus atajos
de una letra escriben en la línea de comandos. <b>Medir</b>: Longitud (flecha: Longitud de polilínea, Área, Ángulo, Radio,
Perímetro, Volumen, Conteo, Calibrar cinta métrica) y, debajo, Ajustar a objetos, Ajustar a la cuadrícula y Ajustar a
la página como iconos (como en la barra de estado de AutoCAD; pase el mouse sobre uno para ver su nombre).
<b>Editar</b>: Borrar contenido, Traer al frente (flecha: Traer adelante, Enviar atrás, Enviar al fondo), Alinear a la
izquierda (flecha: las demás alineaciones, Distribuir horizontalmente y Distribuir verticalmente), Editar texto: cambia las
palabras que ya están en la página, y un clic en un lugar vacío escribe texto nuevo en la página.</p>
<p><b>La línea de comandos</b>, a lo largo de la parte inferior de la ventana en el modo CAD, funciona como la de AutoCAD.
Simplemente empiece a escribir sobre el dibujo (no hace falta hacer clic antes en la línea) y presione <b>Enter</b> (la
barra espaciadora solo escribe un espacio, como en "ajustar página"):</p>
<ul>
<li>Los nombres cortos de AutoCAD: <b>M</b> Mover, <b>CO</b> o <b>CP</b> Copiar, <b>RO</b> Girar, <b>SC</b> Escalar,
<b>MI</b> Simetría, <b>E</b> Eliminar (también ERASE, DEL), <b>AL</b> Alinear, <b>AR</b> Matriz, <b>TR</b> Recortar; o el
comienzo del nombre de un comando, en inglés o en español: MOV, COP, GIR, REC...</li>
<li>Cualquier otro comando por su nombre, como lo encuentra la paleta de comandos (Ctrl+Shift+P): "rectángulo", "nube",
"ajustar página", "guardar como"... Desde la segunda letra, aparece sobre la línea una lista de los comandos cuyo
nombre, o una de sus palabras, empieza por lo que escribió ("gi" muestra Girar y Girar página a la izquierda y a la
derecha), con los nombres cortos de los comandos CAD y el menú y el atajo de cada comando; se acorta con cada letra que
escribe. Elija uno con el mouse, o con Arriba y Abajo y Enter. Solo se ejecuta una coincidencia segura: el nombre completo del comando, o al menos tres
letras con las que empieza el nombre (o una de sus palabras) de ese único comando y de ningún otro. Los acentos y las
mayúsculas no importan. Los comandos que cierran la ventana o quitan cosas del documento (Salir, Cerrar pestaña,
Eliminar páginas, Quitar marcas de agua...) solo se ejecutan escritos completos, para que un EX suelto nunca cierre el
programa. Cualquier otra cosa no ejecuta nada: la línea indica <b>Comando desconocido</b> (o que varios comandos
coinciden) y conserva lo que escribió, para corregirlo o para elegir un comando de la lista con Arriba y Abajo y Enter.
Un ajuste que se activa escribiendo su nombre indica si ahora está activado o desactivado.</li>
<li>Enter con la línea vacía repite el último comando.</li>
<li>Mientras se dibuja un círculo (con el centro ya marcado), escriba su radio y presione Enter; mientras la
selección sigue al puntero (levantada con un clic), escriba cuánto se mueve.</li>
<li>Mientras se ejecuta un comando, la línea indica qué hacer a continuación y toma lo que escribe: un ángulo, un factor
de escala o una elección (bastan las primeras letras del nombre de un botón: C para Conservarlos, E para
Eliminarlos). Una pregunta («¿eliminar los originales?» de Simetría, «¿escalarlo?» de Alinear) también acepta
<b>Sí</b> o <b>No</b>, o solo S o N (también Y, como en AutoCAD); Enter solo es No.</li>
<li>Escape borra lo que escribió; sin nada escrito, cancela el comando.</li>
<li>En el modo CAD, los atajos de una sola letra de las herramientas (V para Seleccionar, H para Mano...) escriben en la
línea de comandos (Preferencias &gt; Mouse, opciones de CAD: desactive <b>Las letras escritas sobre el dibujo van a la
línea de comandos</b> para conservarlos como atajos de herramientas; entonces haga clic en la línea de comandos para
escribir un comando); los atajos con Shift y una letra (Shift+M Longitud, Shift+A Área...) siguen funcionando mientras no
haya nada escrito, los atajos con Ctrl y Alt (Ctrl+S, Ctrl+Z...) funcionan como siempre, y las herramientas están a un
nombre de distancia ("mano", "seleccionar"). Enter sigue terminando un polígono o un área que se está dibujando, y la
barra espaciadora y Enter siguen llenando el campo de formulario al que llevó Tab.</li>
</ul>
<h3 id="cad-17">Mover</h3>
<p>Haga clic en el punto base y luego donde va, en esta página o en otra: en otra página la selección
(las líneas, las imágenes y el texto del dibujo, y las marcas que van con ellos) va allí, a la misma distancia del punto
en el que hizo clic que tenía del punto base, tal como se muestran las páginas (también a una página girada de otra
manera). Los contornos siguen al puntero a la otra página, y los clics allí se ajustan a las líneas de esa página. Un
Ctrl+Z la devuelve a su página.</p>
<h3 id="cad-18">Copiar</h3>
<p>Haga clic en el punto base y luego donde va cada copia, tantas como quiera, en esta página o en
otras (como Mover); Enter, Escape o Listo termina.</p>
<h3 id="cad-19">Girar</h3>
<p>Haga clic en el punto base y luego escriba el ángulo en grados (en sentido antihorario; -90 gira en
sentido horario) y presione Enter, o haga clic en un punto: la selección gira para que el "este" apunte hacia ahí.</p>
<h3 id="cad-20">Escalar</h3>
<p>Haga clic en el punto base y luego escriba el factor (2 = el doble de grande, 0.5 = la mitad; de 0.001
a 1000) y presione Enter, o haga clic en un punto a una longitud que conozca y luego en el punto a la longitud que tendrá.</p>
<h3 id="cad-21">Simetría</h3>
<p>Haga clic en dos puntos del eje de simetría y luego en <b>Conservarlos</b> (una copia reflejada;
escriba N o No, o presione Enter) o <b>Eliminarlos</b> (los originales se reemplazan; escriba S o Sí).</p>
<h3 id="cad-22">Eliminar</h3>
<p>Elimina la selección.</p>
<h3 id="cad-23">Alinear</h3>
<p>Haga clic en un punto de la selección y donde va, luego en un segundo punto y donde va; después en
<b>Escalar</b> (para que también coincidan los segundos puntos; S o Sí) o <b>No escalar</b> (N, No o Enter).</p>
<h3 id="cad-24">Matriz</h3>
<p>Elija las filas y las columnas (hasta 50 de cada una) y luego haga clic en el punto base, donde va la
copia de la columna siguiente y donde va la copia de la fila siguiente (la dirección también cuenta). Una matriz que
crearía más de 20 000 objetos pregunta primero (un grupo cuenta cada objeto que dibuja). Una matriz grande (más de 20 copias de una selección grande) se hace como
los programas CAD hacen los bloques: la selección se guarda una sola vez en el archivo, como un grupo de dibujo, y cada
copia coloca ese grupo, así que es rápida y el archivo no crece mucho. En Editar objetos cada una de esas copias es un
grupo; Desagrupar separa una. Esto se hace solo con líneas, formas e imágenes simples que están todas bajo el mismo
recorte y en la misma capa, donde se ve exactamente igual que copiar cada objeto; todo lo demás (grupos, objetos en
capas distintas) se copia objeto por objeto, lo que tarda más. Las copias de una selección así (Copiar, la copia de
Simetría y las matrices de cualquier tamaño) se dibujan juntas encima de los originales, como los programas CAD dibujan
los objetos nuevos; una selección repartida en capas o recortes distintos deja cada copia justo encima de su original.</p>
<h3 id="cad-25">Recortar</h3>
<p>Como en AutoCAD, primero los <b>bordes de corte</b>: las líneas seleccionadas antes de TR, o las que
seleccione cuando lo pide, y luego Enter (Enter sin nada seleccionado: todas las líneas cortan). Después haga clic en la
parte de una línea que quiere quitar: se quita hasta los bordes de corte más cercanos que la cruzan a cada lado (o hasta su
extremo, si ninguno la cruza de ese lado). Sin bordes de corte elegidos, una línea que ninguno cruza se quita entera; con
bordes de corte elegidos, una línea que no cruza ninguno se queda (lo indica). El clic elige la línea más cercana y no se ajusta; un clic justo donde se cruzan líneas lo indica
en lugar de recortar (haga clic un poco a un lado). Haga clic una y otra vez; Enter, Escape o Listo termina. Recorta las líneas y curvas propias del
dibujo (una curva recortada sigue siendo una curva, cortada exactamente donde la cruzan las líneas), las líneas que un
dibujo pinta como barras finas rellenas (como escriben todas sus líneas algunos programas CAD; las partes que quedan son
barras igual de gruesas) y las marcas de línea, flecha, polilínea, pluma, arco y curva: lo que queda de un arco es un arco
del mismo círculo, de una curva (una línea curvada) la misma curva, y una flecha conserva la punta en la parte de su
extremo (las demás partes pasan a ser líneas simples). Un círculo o una elipse se cortan donde los cruzan líneas: lo que
queda de un círculo es un arco, de una elipse una polilínea a lo largo de ella; si la cruzan menos de dos líneas, se quita
entera, como en AutoCAD. También
recorta rectángulos, polígonos y nubes, y sus propias esquinas cortan además de las líneas que los cruzan: un clic en un lado
de un rectángulo o una nube sueltos quita ese lado de esquina a esquina, y otro clic quita otro lado. Lo que queda es una sola
marca abierta que empieza y termina en el hueco: un rectángulo o polígono se vuelve una polilínea (mismo color, grosor y
opacidad; sus esquinas siguen cortando) y una nube sigue siendo una nube, con los lados que quedan tal como estaban (se mueve,
gira, refleja, cambia de estilo y se recorta como cualquier marca; otros lectores de PDF la muestran tal como está dibujada).
Una nube en forma de elipse solo se corta donde la cruzan líneas. Un clic justo en una esquina lo indica en lugar de recortar
(haga clic en el lado, un poco lejos de la esquina). Las formas rellenas (también una Máscara, pero no las barras finas
de arriba) y las imágenes no se recortan.</p>

<p>En un dibujo grande, el modo CAD lee los trazos de la página en segundo plano mientras usted no hace nada, poco a
poco para que la ventana siempre responda, así que el primer recuadro, lazo o comando empieza enseguida; el puntero
muestra un cursor de espera mientras un comando trabaja. Un recuadro de ventana toma una curva cuando la curva tal como se
dibuja queda dentro (sus puntos de control pueden sobresalir).</p>
<p>Lo que los comandos no hacen: el texto propio del dibujo se mueve (Mover) y se copia (Copiar, Matriz: como texto de
la página, cada palabra con su estilo, como lo copia Editar objetos), pero girarlo, escalarlo o
reflejarlo lo deja donde está y lo indica (Editar texto lo cambia). Los resaltados y otras marcas de texto se quedan sobre
sus palabras, así que solo se mueven y se copian. Una imagen o un sello reflejados se siguen leyendo al derecho, y los
cuadros de texto giran en cuartos de vuelta.</p>

<h2 id="select">Seleccionar y editar marcas</h2>
<h3 id="select-0">Herramienta Seleccionar (V)</h3>
<p>Arrastre sobre el texto para seleccionarlo, incluso a través del espacio entre
páginas (permanece resaltado; vea Copiar, cortar y pegar más abajo). Su puntero es la flecha, y el cursor de texto sobre
el texto que un arrastre selecciona (no en el modo del mouse CAD, donde el puntero sigue siendo la cruz o la flecha: allí el cursor de
texto solo aparece con las herramientas que trabajan con texto, Editar texto, Resaltar y las demás marcas de
texto, Redactar, y en el cuadro donde escribe). Haga clic en una marca para seleccionarla; luego arrástrela
para moverla, arrastre un controlador cuadrado para cambiar su tamaño o cambie su aspecto en el panel de propiedades.
En el modo del mouse <b>CAD</b>, Seleccionar funciona como en AutoCAD: ventanas azules y recuadros de captura verdes, un
lazo, clics que agregan a la selección, Shift para quitar, Escape para borrarla, y arrastrar no mueve nada (vea Modo
CAD).</p>
<ul>
<li>Con una herramienta de dibujo activa (rectángulo, línea, llamada, ...), hacer clic en una marca existente también la
selecciona, así que no tiene que volver a la flecha (no en el modo CAD, donde una herramienta de dibujo siempre dibuja, ni con
el Lápiz, que siempre dibuja: la escritura a mano cruza sus propios trazos; tome un trazo con Seleccionar). La <b>herramienta Mano</b> no: solo sirve para ver, como un lector. Su puntero es siempre una mano (la mano
cerrada mientras mueve la página, una mano que señala sobre un vínculo), y un arrastre en cualquier lugar mueve la página:
nunca selecciona texto, marcas ni objetos, un doble clic no edita nada (se abre un archivo adjunto a la página), y su menú
del clic derecho tiene Atrás, Adelante, Copiar (lo que ya está seleccionado) y Seleccionar. Un clic en un vínculo lo sigue,
también en una marca sobre un vínculo propio del PDF (un resaltado sobre una entrada de la tabla de contenido), y un clic
en un campo de formulario lo rellena. En el modo del mouse Estándar no hay Mano (da Seleccionar). Una marca convertida en
vínculo abre su vínculo con Ctrl+clic con cualquier otra herramienta (un clic normal con Seleccionar la selecciona); una
marca sobre un vínculo que ya traía el PDF se selecciona con Seleccionar: haga clic en el vínculo junto a la marca para
abrirlo.</li>
</ul>
<h3 id="select-2">Contornos y rellenos</h3>
<p>Un rectángulo, una elipse, una nube, un polígono o una medición de área
sin relleno se selecciona por su contorno (a unos pocos píxeles con cualquier zoom, o por la etiqueta
de un área), como en Bluebeam; uno con relleno, en cualquier punto de su interior. Así, con una herramienta de dibujo o de medición,
presionar dentro de una habitación delimitada con un Área o una nube dibuja allí (una Longitud a través de la
habitación, un Conteo, otra nube) en lugar de mover el contorno.</p>
<h3 id="select-3">Varias marcas</h3>
<p>Haga Ctrl+clic en cada una o arrastre un cuadro desde un espacio vacío con la herramienta
Seleccionar (Ctrl+arrastrar siempre dibuja un cuadro de selección). Ctrl+clic en una marca convertida en vínculo abre el
vínculo; en ese caso, arrastre un cuadro alrededor de ella. Arrastre cualquier marca seleccionada para moverlas todas;
Supr las elimina todas; los cambios en Propiedades se aplican a todas ellas. <b>En varias páginas:</b> lo seleccionado en una página sigue seleccionado (con un contorno azul de trazos) mientras agrega a la selección en otra; Supr lo elimina todo en un solo paso (un Deshacer lo devuelve todo), y los demás comandos (mover, las flechas, Copiar, Propiedades...) trabajan con lo seleccionado en la página en la que está. Un clic normal empieza de nuevo.</p>
<h3 id="select-4">Eliminar</h3>
<p>Supr o Retroceso, o haga clic con el botón derecho en la marca &gt; <b>Eliminar</b>.
<b>Editar el texto de un comentario:</b> haga doble clic en él, o haga clic con el botón derecho en él &gt; <b>Editar texto…</b>.
Las mediciones, los sellos, las leyendas y los marcadores de posición de firma muestran un texto generado a partir de lo que son, así que
no ofrecen Editar texto (para cambiar los valores de un sello para rellenar, haga doble clic en él); agregue una nota o un
cuadro de texto para comentarlos.
Si hace clic con el botón derecho en un texto resaltado que está seleccionado, el menú ofrece <b>Eliminar resaltado</b>.
En la Lista de marcas (F7), haga doble clic en una fila para editar su texto; haga clic con el botón derecho en una fila para
<b>Editar texto…</b> (cuando su texto se puede editar) y <b>Eliminar</b>, o presione Supr.
Eliminar una marca que tiene respuestas pregunta primero, y elimina con ella sus respuestas y
estados (un Ctrl+Z los recupera todos).</p>
<h3 id="select-5">Mover con las teclas de flecha</h3>
<p>Con marcas seleccionadas (o imágenes y formas seleccionadas con
Editar objetos), cada pulsación de una tecla de flecha las mueve 1 pt; <b>Shift+flecha</b> las mueve 10 pt y
<b>Ctrl+flecha</b> 0.1 pt, para ajustes finos. Una serie de pulsaciones se deshace con un solo Ctrl+Z. Las marcas ligadas al
texto (resaltados, subrayados, tachados) permanecen con su texto. Sin nada seleccionado, las flechas izquierda y
derecha pasan de página como siempre.</p>
<h3 id="select-6">Esc</h3>
<p>Borra la selección. Sin nada seleccionado, Esc suelta la herramienta que esté
elegida (un sello, una forma, una medición, Recortar...) y vuelve a su herramienta predeterminada: la Mano en el modo
del mouse Mano, Seleccionar en el modo Estándar, Editar objetos en el modo CAD. Funciona incluso justo después de que
un cuadro de diálogo o un clic en la barra de herramientas se haya llevado el foco del teclado.</p>


<h2 id="clipboard">Copiar, cortar y pegar</h2>
<h3 id="clipboard-0">Texto</h3>
<p>Con la herramienta Seleccionar, arrastre sobre el texto; la selección permanece resaltada.
Haga <b>doble clic</b> en una palabra para seleccionarla, y haga clic <b>una tercera vez</b> para seleccionar toda su línea.
El arrastre puede cruzar el espacio entre páginas, y las páginas intermedias se incluyen.
<b>Copiar</b> (Ctrl+C) lo coloca en el portapapeles, con una línea en blanco entre páginas;
<b>Cortar</b> (Ctrl+X) además quita esas letras
de la página (Deshacer las recupera); las líneas de arriba y de abajo conservan las suyas, incluso en
texto muy apretado. En una página con marcas de censura que aún no se han aplicado, Cortar deja el texto
donde está (cortar aplicaría las marcas): aplíquelas o quítelas primero. <b>Seleccionar todo el texto</b> (Ctrl+A) selecciona todo el texto
de la página. Esc o un clic en otro lugar borra la selección.</p>
<h3 id="clipboard-1">Menú contextual</h3>
<p>Haga clic con el botón derecho en la página para Cortar, Copiar, Pegar, Eliminar (para las
marcas seleccionadas) y Seleccionar todo el texto. Con texto seleccionado, también ofrece Resaltar, Subrayar, Tachar,
Comentar el texto… y Marcar para censura para ese texto. Hacer clic con el botón derecho en una marca la selecciona
primero.</p>
<h3 id="clipboard-2">Marcas</h3>
<p>Seleccione una o más marcas y luego Copiar o Cortar. <b>Pegar</b> (Ctrl+V) las coloca
donde está el mouse, en cualquier página o en otro documento abierto. Pegadas en una página girada de
otra manera (una página girada), se giran para que se vean como donde las copió; un cuadro de texto
se sigue leyendo derecho. Una marca que se corta y se pega conserva sus respuestas y sus estados de
revisión (con sus autores y fechas); una copia se pega sin ellos.</p>
<h3 id="clipboard-3">Duplicar</h3>
<p class="shortcut">Ctrl+D</p>
<p>Aparecen copias de las marcas seleccionadas ligeramente desplazadas, seleccionadas
para que pueda arrastrarlas a su lugar. En la lista de páginas, Ctrl+D duplica las páginas seleccionadas; con la
herramienta Editar objetos, el texto, las imágenes y las formas de la página seleccionados.</p>
<h3 id="clipboard-4">El texto propio de la página</h3>
<p class="where">herramienta Editar objetos o Editar texto</p>
<p>Seleccione texto (un clic) y use <b>Copiar</b> (Ctrl+C),
<b>Cortar</b> (Ctrl+X) o <b>Duplicar</b> (Ctrl+D), con las teclas, el menú Edición o el menú contextual.
<b>Pegar</b> (Ctrl+V) lo escribe en la página donde está el mouse, en cualquier página o en otro documento abierto,
como el texto nuevo escrito con Editar texto: con su fuente (incrustada con él, así que se ve igual donde el otro documento no la
tiene), su tamaño, su color, la negrita, la cursiva, el subrayado y el tachado, el ancho al que se ajusta y sus saltos
de línea. Cada pieza pegada es luego un solo bloque para Editar texto (vea <b>Editar el texto que agregó</b>). Los
otros programas reciben las palabras sin formato. También se copia el texto del PDF que no se agregó aquí: el texto
continuo se sigue ajustando a su ancho, las demás líneas conservan sus saltos de línea, alineadas a la izquierda.
Ctrl+Z deshace un pegado, un corte o un duplicado en un solo paso.</p>
<h3 id="clipboard-5">Las imágenes y formas propias de la página</h3>
<p class="where">herramienta Editar objetos, o la selección del modo del mouse
CAD</p>
<p>Selecciónelas, con texto también si quiere, y use <b>Copiar</b> (Ctrl+C) o <b>Cortar</b> (Ctrl+X);
<b>Pegar</b> (Ctrl+V) las coloca en la página donde está el mouse (su esquina superior izquierda allí), en cualquier
página, en una página girada de otra manera o en otro documento abierto, exactamente como se veían: colores, grosores
y guiones de las líneas, transparencia, imágenes con sus máscaras de transparencia, tramas, y un contorno de recorte
que les pertenece (una franja de imagen en su propia ventana, como la escribe "Imprimir a PDF") o bajo el que estaban
dibujadas. Vuelven a ser contenido propio de la página, así que Editar objetos las selecciona, las mueve, las copia y
las elimina como antes (un grupo sigue siendo un grupo). En el mismo documento, una imagen se guarda una sola vez por
muchas veces que se pegue, y el contenido pegado sigue en su capa. En otro documento, cada imagen se copia una sola vez
(al pegar de nuevo se usa otra vez), y el contenido queda sin capa (el otro documento no tiene esa capa: póngalo en una
con el panel Capas si lo necesita). En el modo CAD, las marcas seleccionadas con ellas también van. Los otros programas
reciben una imagen de lo copiado (no de un dibujo grande, que tardaría demasiado). Ctrl+Z deshace un pegado o un corte
en un solo paso.</p>
<h3 id="clipboard-6">Colores del dibujo y el texto propios de la página</h3>
<p class="where">herramienta Editar objetos, o la
selección del modo del mouse CAD</p>
<p>Seleccione formas o texto, haga clic con el botón derecho y
elija <b>Color de línea...</b> (el contorno de las formas seleccionadas), <b>Color de
relleno...</b> (el interior de las formas rellenas) o <b>Color del texto...</b> (el texto
seleccionado; cada palabra conserva su fuente, tamaño, negrita y cursiva). Cada uno es un solo
paso para todo lo seleccionado (Ctrl+Z lo deshace), y la selección se mantiene. Un comando
aparece en gris cuando nada de lo seleccionado lo tiene (Color de relleno para líneas sin
relleno, Color del texto sin texto); se ofrece primero el último color elegido para cada uno.
Las imágenes y los grupos conservan sus colores (Desagrupar primero para colorear las formas de
un grupo). Para colorear solo algunas palabras de una línea, use Editar texto y Color del texto
en Propiedades.</p>
<h3 id="clipboard-7">Imágenes y texto de otros programas</h3>
<p>Pegar coloca una imagen copiada (p. ej., una captura de pantalla)
como una marca de imagen, o un texto copiado como un cuadro de texto, donde está el mouse. Con la herramienta
Editar objetos, el texto copiado va a la propia página, con la fuente, el tamaño y el color de Editar texto para el texto
nuevo.</p>
<h3 id="clipboard-8">Páginas</h3>
<p>Desbloquee la lista de páginas (botón de bloqueo encima de las miniaturas), seleccione miniaturas
(Ctrl+clic agrega o quita una página, Shift+clic selecciona una serie de páginas) y luego haga clic con el botón derecho en cualquiera
de las páginas seleccionadas (toda la selección sigue seleccionada) o use el menú Páginas:
<b>Copiar páginas</b>, <b>Cortar páginas</b>, <b>Pegar páginas después de las seleccionadas</b>, <b>Duplicar páginas</b>
y <b>Eliminar páginas</b>. Con el foco en la lista de páginas, Ctrl+C, Ctrl+X, Ctrl+V y Ctrl+A actúan sobre
las páginas, y Supr (o Retroceso) elimina las páginas seleccionadas, después de preguntar. Las páginas
también se pueden pegar en otro documento abierto. Los vínculos de las páginas copiadas las acompañan: un vínculo a
otra página copiada lleva a su copia, y un vínculo a una página no copiada sigue funcionando en un duplicado
o al pegar en el mismo documento (en otro documento se omite).</p>


<h2 id="markup">Marcas de texto y comentarios</h2>
<p class="intro">Marque el texto de una página y deje comentarios. Son marcas: cualquiera puede
verlas, moverlas o responderlas en cualquier visor de PDF, hasta que se acoplan a la página.</p>
<p align="center"><img src="kz:page/markup"><br><span class="cap">Resaltado, subrayado, tachado,
una nota adhesiva y una llamada</span></p>
<h3 id="markup-highlight">Resaltado, Subrayado y Tachado</h3>
<p class="shortcut">Ctrl+Shift+H, Ctrl+Shift+U, Ctrl+Shift+X</p>
<p class="where">Pestaña Inicio, grupo Marcar texto; pestaña Marcas; Herramientas &gt; Marcas</p>
<ol>
<li>Elija <b>Resaltado</b>, <b>Subrayado</b> o <b>Tachado</b>.</li>
<li>Arrastre sobre el texto. La selección funciona letra por letra.</li>
</ol>
<p align="center"><img src="kz:ribbon/Home/Mark up text"></p>
<p class="tip">En la pestaña Inicio, Resaltado, Resaltado de área, Subrayado y Tachado comparten un
botón: muestra el último que usó, y los demás están en su flecha.</p>
<h3 id="markup-area">Resaltado de área</h3>
<p class="where">En la flecha de Resaltado, en las pestañas Inicio y Marcas; Herramientas &gt; Marcas</p>
<ol>
<li>Elija <b>Resaltado de área</b>.</li>
<li>Arrastre un recuadro sobre lo que quiere resaltar: una página escaneada, un plano, una tabla,
una imagen.</li>
</ol>
<p>Su color se mezcla con lo que hay debajo como la tinta de un marcador, así que el texto negro
sigue negro. Es un rectángulo sin borde: muévalo, cambie su tamaño, y cambie su color o su
opacidad en Propiedades.</p>
<h3 id="markup-comment">Comentario</h3>
<p class="shortcut">C</p>
<ol>
<li>Elija <b>Comentario</b>.</li>
<li>Seleccione el texto.</li>
<li>Escriba su comentario.</li>
</ol>
<p>El texto se marca (resaltado, subrayado, tachado o subrayado ondulado: elíjalo en Propiedades)
y el comentario se muestra en un cuadro a su lado.</p>
<p class="tip">Oculte los cuadros con Ver &gt; Mostrar cuadros de comentario.</p>
<h3 id="markup-note">Nota adhesiva</h3>
<p class="shortcut">N</p>
<ol>
<li>Elija <b>Nota</b>.</li>
<li>Haga clic donde debe ir y escriba.</li>
</ol>
<p class="tip">Comentario y Nota comparten un botón en las pestañas Inicio y Marcas: muestra el
último que usó, y el otro está en su flecha.</p>
<h3 id="markup-textbox">Cuadro de texto</h3>
<p class="shortcut">T</p>
<ol>
<li>Elija <b>Cuadro de texto</b>.</li>
<li>Arrastre un cuadro, o haga clic.</li>
<li>Escriba. Ctrl+Enter termina la escritura.</li>
</ol>
<p>Un cuadro de texto es un comentario (una marca): cualquiera puede moverlo, editarlo o eliminarlo
en cualquier visor de PDF hasta que se acopla. Su fuente puede ser Helvetica, Times o Courier
(Propiedades &gt; Fuente): son las fuentes que tiene todo visor de PDF, así que el comentario se ve
igual en todas partes. Las letras que esas fuentes no tienen (chino, japonés, coreano, árabe,
griego, ruso...) se toman de fuentes incluidas en la aplicación, todos sus caracteres.</p>
<p>Cada párrafo toma su dirección de su propio texto: uno en árabe, persa o hebreo se lee de
derecha a izquierda y se alinea a la derecha.</p>
<p class="tip">Para escribir texto que forme parte de la página, haga clic en un lugar vacío con
<b>Editar texto</b> (vea <a href="#edittext">Editar el texto propio del PDF</a>).</p>
<h3 id="markup-callout">Llamada</h3>
<p class="shortcut">K</p>
<ol>
<li>Elija <b>Llamada</b>.</li>
<li>Presione en el punto que señala.</li>
<li>Arrastre hasta donde va el texto.</li>
</ol>
<p class="tip">Cuadro de texto y Llamada comparten un botón en las pestañas Inicio y Marcas:
muestra el último que usó, y el otro está en su flecha.</p>
<h3 id="markup-leaders">Más líneas guía en una llamada</h3>
<p class="where">Como Add Leader de Bluebeam</p>
<ol>
<li>Seleccione la llamada.</li>
<li>Haga clic con el botón derecho donde deba apuntar otra línea guía y elija <b>Agregar línea
guía</b>.</li>
</ol>
<p>Con clic derecho en su cuadro, la nueva línea guía apunta lejos del cuadro, al lado opuesto de
la primera. Cada línea guía va al centro del lado más cercano del cuadro y lleva la punta de
flecha y el Tamaño de punta de flecha de la primera; arrastre el pinzamiento de su extremo para que
apunte a otro lugar. <b>Quitar línea guía</b> quita la línea guía agregada más cercana a donde hizo
clic con el botón derecho (la primera se queda).</p>
<p>Se dibujan en la propia llamada, así que otros visores de PDF las muestran; uno que vuelva a
dibujar la llamada a partir de sus ajustes muestra solo la primera.</p>
<h3 id="markup-fit">Los cuadros de texto y las llamadas se ajustan a su texto</h3>
<p>El cuadro mantiene su ancho y es tan alto como su texto, que se ajusta dentro, al crearlo, al
cambiar su texto o el tamaño de fuente y al arrastrar su lado para hacerlo más ancho o más angosto.
Arrastre su borde superior o inferior (o una esquina) para darle una altura propia: entonces
conserva ese cuadro.</p>
<ul>
<li><b>Ajustar cuadro al texto</b> (botón derecho) agranda o achica el cuadro alrededor de su
texto: tan alto como su texto y tan angosto como su línea más larga (las líneas se cortan donde se
cortaban), y hace que uno creado antes de esta versión, o con otro programa, siga a su texto desde
entonces.</li>
<li><b>Ajustar texto al cuadro</b> (botón derecho) hace lo contrario: el cuadro queda como está y
el texto se hace tan grande como quepa en él (su tamaño de fuente, a la décima de punto).</li>
</ul>
<p>Es la casilla <b>Ajustar el cuadro a su texto</b> de Propiedades, parte del estilo de la
herramienta (Establecer como predeterminado la guarda), activada al principio.</p>
<h3 id="markup-edit">Editar el texto de un cuadro de texto o una llamada</h3>
<p>Haga doble clic en él con Seleccionar, o clic con la herramienta Cuadro de texto o Llamada (que
sigue elegida después de dibujar uno; arrastrarlo lo mueve): su texto se abre para cambiarlo, y un
cuadro ajustado a su texto lo sigue.</p>
<h3 id="markup-dot">Punto numerado</h3>
<p class="shortcut">B</p>
<ol>
<li>Elija <b>Punto n.º</b>.</li>
<li>Haga clic en cada punto en orden: cada clic coloca un punto con el número siguiente (1, 2,
3...).</li>
</ol>
<p>Sirve para marcar puntos en orden, por ejemplo cotas en un plano. Mientras los coloca,
Propiedades muestra los ajustes de la herramienta, así que un cambio allí se aplica a los puntos
siguientes; para cambiar un punto, selecciónelo.</p>
<ul>
<li>En Propiedades elija <b>Relleno</b> o <b>Solo contorno</b>, el color, el tamaño y el grosor del
borde, y lo que <b>Muestra</b>: nada, su número, un texto, o el número y un texto.</li>
<li><b>Posición</b> los coloca a la derecha, debajo, a la izquierda o encima del punto; con ambos,
el texto va ahí y el número al otro lado. O marque <b>Número dentro del punto</b> (el punto crece
para contenerlo; en un punto relleno el color del texto pasa a blanco si era negro, y se puede
elegir cualquier color).</li>
<li>Cada punto nuevo toma el número siguiente al más alto del documento, y también las copias
(Duplicar, copiar y pegar) y los puntos de las páginas copiadas con Duplicar páginas, o con Copiar
páginas y Pegar páginas después de las seleccionadas (las páginas cortadas con Cortar páginas y
pegadas de nuevo conservan sus números); para cambiar el número de un punto, selecciónelo y fije
<b>Número</b>.</li>
<li>Si el punto muestra un texto, lo escribe después del clic (Cancelar no coloca nada); haga doble
clic en un punto para cambiarlo. Un punto ya colocado que pase a mostrar un texto en Propiedades
pide su texto si no tiene ninguno.</li>
<li>En las páginas giradas el número y el texto quedan derechos.</li>
</ul>
<p class="tip">Para contar elementos por grupo, con totales, use Conteo (vea
<a href="#measure">Medir</a>).</p>
<h3 id="markup-author">Nombre del autor</h3>
<p class="where">Editar &gt; Nombre del autor de las marcas</p>
<p>Se registra en sus marcas y se imprime en los sellos.</p>
<h3 id="markup-spelling">Revisar ortografía</h3>
<p class="where">Menú Editar, activado al principio</p>
<p>Mientras escribe un comentario, un cuadro de texto, un campo de formulario de varias líneas, o
con Editar texto, las palabras mal escritas se subrayan con una línea ondulada roja (inglés
estadounidense). Haga clic con el botón derecho en una para ver correcciones, o en <b>Agregar al
diccionario</b> para que deje de marcarse (sus palabras se recuerdan). Si el clic cae justo al lado
de la palabra, las correcciones son para la palabra donde está el cursor de texto.</p>
<p>Las abreviaturas en mayúsculas (HVAC) y los nombres con mayúsculas en medio (KanzonasPDF) no se
marcan. Haga clic de nuevo en Revisar ortografía para desactivarla.</p>

<h2 id="review">Revisar comentarios (menú Revisar)</h2>
<h3 id="review-0">Agregar</h3>
<p>La herramienta Comentario (C) marca texto y agrega un comentario a su lado; la herramienta Nota (N)
agrega una nota adhesiva en cualquier lugar.</p>
<h3 id="review-1">Comentario siguiente</h3>
<p>(Alt+Down) y <b>Comentario anterior</b> (Alt+Up) recorren cada
comentario y cada marca en orden de lectura, página por página, seleccionando cada uno. La barra de estado muestra
"Marca 3 de 12". Al llegar al final vuelve al principio.</p>
<h3 id="review-2">Lista de marcas</h3>
<p class="shortcut">F7</p>
<p>Todas las marcas en una tabla, empezando por la página 1 (haga clic en el encabezado de una columna
para ordenar por ella); filtre, haga clic para ir a una marca, exporte a CSV (en el orden mostrado; si el
archivo no se puede escribir, por ejemplo porque está abierto en Excel, un mensaje se lo indica). Hacer clic
en una marca bloqueada lleva hasta ella sin seleccionarla, y Eliminar en la lista no la quita: desbloquéela primero.</p>
<h3 id="review-3">Mostrar marcas</h3>
<p>Desmárquelo para ocultar todos los comentarios y las marcas y ver la página como si no tuviera
marcas. No se elimina nada; márquelo de nuevo para que vuelvan. <b>Mostrar cuadros de comentario</b>
oculta solo los cuadros amarillos junto al texto comentado.</p>
<h3 id="review-4">Responder...</h3>
<p class="where">menú Revisar, el menú del botón derecho de una marca o una fila de la Lista
de marcas</p>
<p>Responde a la marca seleccionada, o a una respuesta, con su nombre (Edición &gt; Nombre del
autor de las marcas...) y la fecha. Las respuestas se guardan de la forma estándar de PDF (una nota
"en respuesta a" la marca), así que Acrobat, PDF-XChange y Bluebeam las muestran como la misma
conversación, y las de ellos se ven aquí. Una respuesta nunca es un icono en la página: se ve en la
Lista de marcas, con sangría debajo de su marca, y encima del texto al abrir la marca (doble clic, o
Editar texto…). Al mover la marca se mueven sus respuestas; para cambiar o quitar una respuesta, haga
clic con el botón derecho en ella en la Lista de marcas &gt; <b>Editar respuesta...</b> o
<b>Eliminar respuesta</b> (las respuestas a ella también se eliminan).</p>
<h3 id="review-5">Establecer estado</h3>
<p>Aceptado, Rechazado, Cancelado, Completado o Sin estado, y una casilla
aparte, <b>Marcado</b> (una marca de verificación para su propio seguimiento), para las marcas
seleccionadas, desde el menú Revisar o los menús del botón derecho. Cada cambio se conserva, con quién
lo hizo y cuándo (se ve al abrir la marca), y el último es el estado de la marca. Los estados se guardan
como los guarda Acrobat, así que viajan con el archivo.</p>
<h3 id="review-6">Lista de marcas</h3>
<p>, conversaciones y estados: la columna Respuestas indica cuántas respuestas
tiene una marca; haga clic en ella para plegarlas o desplegarlas. La columna Estado muestra su estado
(con una marca de verificación si está marcada), y el segundo filtro muestra solo las marcas con un
estado (o sin estado, o marcadas, o sin marcar). El filtro de texto también encuentra una marca por las
palabras de sus respuestas. Al ordenar por cualquier columna, cada conversación queda debajo de su
marca.</p>
<h3 id="review-7">Exportar comentarios...</h3>
<p>Guarda los comentarios (las marcas con sus respuestas y estados) en
un archivo XFDF (el formato XML que leen Acrobat y otros programas; o FDF, su forma PDF), para
enviarlos sin el PDF completo. El botón <b>Exportar comentarios...</b> de la Lista de marcas exporta
solo las marcas que muestra (filtre primero). Las imágenes y los archivos adjuntos no se exportan: se
quedan en el PDF. <b>Importar comentarios...</b> agrega los comentarios de un archivo XFDF o FDF a otra
copia del documento, en las mismas páginas, como un solo paso para deshacer. Un comentario que ya está
en el documento (con el mismo nombre) se actualiza si cambió y se deja como está si no, así que los
comentarios que van y vienen no se acumulan, y las respuestas se unen a las marcas a las que
responden. Los comentarios de páginas que el documento no tiene se omiten, y un mensaje indica cuántos
se agregaron, actualizaron y omitieron, y por qué. Las notas escritas como texto enriquecido (como
las escribe Acrobat) conservan su texto y su formato en ambos sentidos. Un archivo de comentarios no
puede ejecutar nada: los vínculos, scripts y otras acciones que contenga se omiten, y no se lee un
archivo que declare entidades XML o que pase de 64 MB. Un comentario cuya posición o tamaño no es un
número utilizable (NaN, infinito, o más de 10 millones de puntos) se omite y se indica en el mensaje;
los demás se importan. Un sello de imagen de un archivo de comentarios se dibuja solo desde su propia
biblioteca de sellos, por su nombre, nunca desde otro lugar de su computadora o de la red.</p>
<h3 id="review-8">Resumir comentarios...</h3>
<p>Crea un PDF nuevo con todos los comentarios: su página, tipo,
autor, fecha, estado y texto, con sus respuestas con sangría debajo. Ordénelo por página (con la
miniatura de cada página junto a sus comentarios, como el resumen de Acrobat; desmarque Miniaturas de
las páginas para tener solo la lista), autor, fecha o tipo. Se abre en una pestaña nueva: imprímalo
(Ctrl+P) o guárdelo (Ctrl+S).</p>
<h3 id="review-9">Eliminar comentarios</h3>
<p>Los de todos, solo los suyos o solo los de una persona, en todas las páginas o en la
página actual. Deshacer los recupera.</p>
<h3 id="review-10">Acoplar comentarios</h3>
<p>Convierte los comentarios y las marcas en parte permanente de la página, mientras que los campos
de formulario siguen pudiendo rellenarse. (Documento &gt; Acoplar también acopla los campos de formulario). El texto de un cuadro de texto
o de una llamada acoplados, en cualquier idioma, se sigue copiando y buscando tal como se escribió. Las marcas de censura que
aún no se han aplicado nunca se acoplan: incrustadas, parecerían una censura con el
texto todavía debajo. Si hay alguna, pregunta primero: <b>Aplicarlas primero</b> (el Aplicar censuras
habitual, para todas las marcas del documento), <b>Dejarlas como marcas</b> (siguen siendo
marcas y el resto se acopla) o Cancelar. Las marcas pasan realmente
a ser dibujo de la página: ningún programa de PDF las ve ya como marcas. Los programas que editan el contenido
de la página (Editar PDF de Acrobat, Editar contenido de PDF-XChange, Editar objetos de KanzonasPDF) pueden seguir
moviendo ese dibujo, como pueden mover el resto de la página, y usted también (Editar objetos selecciona cada
marca acoplada como un grupo; Editar texto cambia su texto); acoplar no es un bloqueo (lo mismo ocurre
en Acrobat y Bluebeam). Sirve para enviar un archivo cuyas marcas todos ven e imprimen exactamente
como usted las hizo. Para que cualquier cambio posterior se pueda detectar, firme digitalmente el PDF con el bloqueo
contra cambios (certificar): los lectores de PDF que verifican las firmas (Acrobat, PDF-XChange, KanzonasPDF)
señalan entonces cualquier cambio posterior.</p>


<h2 id="shapes">Formas, líneas y el lápiz</h2>
<ul>
<li>Rectángulo (R), Elipse (E), Círculo (O), Nube (D), Máscara, Polígono (Y), Línea (L), Flecha (A),
Polilínea (Shift+L), Arco, Curva, Lápiz (P). Las formas comparten un botón de la barra de herramientas: haga clic en su flecha para elegir otra.
Son marcas; para dibujar en la propia página, use la pestaña Dibujo (vea Pestaña Dibujo).</li>
</ul>
<h3 id="shapes-1">Arco</h3>
<p class="where">como el ARCO de tres puntos de AutoCAD; en la pestaña CAD bajo la flecha de Círculo</p>
<p>Haga clic en el inicio, en
un punto por el que pasa el arco y luego en el final; el arco sigue al puntero antes del último clic. Arrastre sus tres puntos para
cambiar su forma.</p>
<h3 id="shapes-2">Curvar una línea o flecha</h3>
<p>Selecciónela y arrastre el rombo de su centro (en el modo CAD: clic en él, mover,
clic): se vuelve una curva suave que pasa por ese
punto; los extremos se quedan donde están y la punta de flecha sigue la curva. Lleve el rombo de vuelta a la línea recta para
enderezarla. La herramienta <b>Curva</b> dibuja una directamente: haga clic en el inicio, en el final y luego hasta donde se curva.</p>
<h3 id="shapes-3">Círculo</h3>
<p class="shortcut">O</p>
<p>Arrastre desde el centro hasta un punto del círculo. En el modo CAD, haga
clic en el centro y luego en un punto del círculo, o escriba el radio en la línea de comandos y
presione Enter (en la unidad de medida de la página, la que muestra Medir &gt; Establecer escala;
también vale 12'-6", y la coma decimal, 2,5; pulgadas sobre el papel si no hay escala). Crea una marca de elipse, así que
Propiedades, el borde de nube, mover y cambiar el tamaño funcionan como en una elipse.</p>
<h3 id="shapes-4">Máscara</h3>
<p>Arrastre un cuadro sobre lo que quiere ocultar; queda cubierto por un cuadro
blanco sin contorno (como la Cobertura de AutoCAD). En Propiedades puede cambiar su color de
relleno o darle un contorno (Sin borde vuelve a quitar el contorno). Oculta lo que hay debajo en pantalla y al imprimir, pero ese
contenido sigue en el archivo: use Censurar para eliminarlo de verdad.</p>
<h3 id="shapes-5">En el modo CAD</h3>
<p>Las herramientas que dibujan de un punto a otro (Línea, Flecha,
Rectángulo, Elipse, Círculo, Nube, Máscara, Cuadro de texto, Llamada, Longitud, Radio, Calibrar
cinta métrica, el cuadro del Borrador, Borrar contenido, Capturar área, Recortar páginas,
Vínculos, marcadores de posición de firma, leyendas) funcionan como en AutoCAD: haga clic donde empieza,
mueva el puntero (la forma lo sigue sin mantener el botón presionado) y haga clic donde termina.
Se ajusta, y Shift funciona, igual que al arrastrar; presionar, arrastrar y soltar es un clic y un
movimiento: la forma sigue al puntero hasta que haga clic donde termina. Un clic que tiembla un poco sigue siendo un clic. Esc o un clic derecho cancela la
forma que se está dibujando; acercar, alejar o desplazarse entre los dos clics no mueve su primer
punto. Un clic sobre una marca con el Borrador la sigue eliminando de inmediato, un clic sobre un
vínculo con la herramienta Vínculos lo sigue abriendo, y dos clics en el mismo lugar con Cuadro
de texto crean uno del tamaño predeterminado. Nota, Sello, Conteo, Punto numerado e Imagen se siguen colocando
con un clic. El <b>Lápiz</b> dibuja de un clic al siguiente: haga clic para empezar, mueva para dibujar (sin presionar
ningún botón) y haga clic para terminar; Escape descarta el trazo. <b>Resaltado</b> y las demás herramientas de texto (Subrayado, Tachado,
Censurar...) marcan desde un clic en la primera letra hasta un clic en la última. Los puntos de una <b>Cota</b> también son clics (en
los otros modos un arrastre da los dos primeros).</p>
<h3 id="shapes-6">Polígono / polilínea</h3>
<p>Haga clic en cada punto; doble clic o Enter para terminar, Retroceso para quitar el último
punto, Esc para cancelar.</p>
<ul>
<li>Con una herramienta de dibujo (salvo el Lápiz, que siempre dibuja), hacer clic en una marca existente la selecciona, y arrastrar mueve la marca o sus
puntos, sin cambiar de herramienta. <b>Shift+clic sobre una marca</b> empieza en cambio una nueva justo ahí
(para empezar una línea en el extremo de otra, por ejemplo): no se selecciona ni se mueve nada, y el
punto se ajusta al extremo o a la esquina de la marca cuando el ajuste está activado. El puntero muestra la cruz
de dibujo mientras se mantiene presionada Shift. <b>En el modo CAD</b> una herramienta de dibujo siempre dibuja, como en
AutoCAD, sin necesidad de Shift: un clic sobre una marca empieza la nueva ahí (ajustada a su extremo o esquina); seleccione
marcas con Editar objetos o Seleccionar.</li>
</ul>
<h3 id="shapes-8">Mantenga presionada Shift</h3>
<div>Mientras dibuja:
  <ul>
  <li>las líneas, las flechas, las mediciones y los segmentos de polilínea se ajustan a pasos de 45&deg; (horizontal,
  vertical o diagonal);</li>
  <li>los rectángulos, las elipses y las nubes se convierten en cuadrados y círculos perfectos.</li>
  </ul></div>
<h3 id="shapes-9">Mantenga presionada Shift al cambiar el tamaño</h3>
<p>Desde una esquina: los cuadrados y los círculos siguen siendo perfectos, y las demás
marcas conservan sus proporciones. Shift al arrastrar el extremo de una línea la mantiene en pasos de 45&deg;. Shift al arrastrar un vértice de un polígono, una polilínea o una medición mantiene rectos sus lados (0, 45 o 90&deg;): cerca de un punto donde ambos lados quedan rectos, se coloca allí (una esquina en ángulo recto); en otro lugar se desliza sobre el lado recto más cercano, que se alarga o se acorta.</p>
<h3 id="shapes-10">Borrador</h3>
<p class="shortcut">X</p>
<p>Haga clic en una marca para eliminarla, o arrastre un cuadro para eliminar todo lo que haya dentro.</p>
<h3 id="shapes-11">Borrar contenido</h3>
<p class="where">Shift+E; pestaña Inicio, menú Herramientas</p>
<p>Como el de Bluebeam,
arrastre un cuadro para eliminar de forma permanente el contenido propio de la página que hay dentro: texto, imágenes y líneas.
Las líneas y las curvas que cruzan el borde del cuadro se cortan allí, de modo que un muro que atraviesa el cuadro
conserva sus partes exteriores. Una forma con relleno que cruza el borde (un color sólido, un patrón de sombreado o un
degradado) conserva su parte exterior y pierde lo que estaba dentro del cuadro; una que está completamente dentro se
quita. Las marcas no se tocan (para ellas use el Borrador, que elimina una marca entera). Ctrl+Z
lo deshace. A diferencia de la censura, no deja ningún cuadro negro; para información confidencial use Censurar, que
también limpia las copias ocultas (Borrar contenido conserva en el archivo el contorno de un relleno cortado, oculto).</p>
<h3 id="shapes-12">Capturar área</h3>
<p class="where">Shift+P; pestaña Inicio, menú Herramientas</p>
<p>Como Snapshot de Bluebeam, arrastre un cuadro para
copiar esa zona, con las marcas incluidas. Ctrl+V en KanzonasPDF la pega del mismo tamaño, en cualquier página
o en otro documento, <b>dentro de la página misma</b> (contenido de la página, no una marca): <b>Editar
objetos</b> (Shift+O) la mueve, cambia de tamaño o elimina, y <b>Borrar contenido</b> borra en ella, como en el resto
de la página. Está hecha con el contenido <b>vectorial</b> original: las líneas y el texto se mantienen nítidos con
cualquier zoom y al imprimir. Una imagen dentro de ella, como una hoja escaneada, conserva solo sus píxeles dentro
del cuadro, a su propia resolución: una captura de un escaneo es tan nítida como el escaneo y solo tan grande como
la zona. Solo se conserva lo que está dentro del cuadro (el texto, las imágenes y las líneas de fuera se
quitan de la copia; una línea que cruza el borde se conserva entera, pero solo se ve la parte interior).
Pegada sobresaliendo del borde de la página, en el gris de al lado, entra como una marca de imagen (la página
misma no muestra nada fuera de su borde); muévala como cualquier marca. Una captura no tarda nada: sus imágenes
se recortan a la zona en segundo plano, listas antes de pegar (un pegado justo después de capturar un escaneo
grande espera un momento). Las capturas pegadas antes que vuelva a capturar se quedan tal cual dentro de la nueva
(las líneas siguen siendo líneas); tras muchas capturas de capturas de un mismo sitio, las que más contienen se
guardan como una imagen cada una, a su propia resolución, para que la página se siga dibujando rápido.
La captura también se pega como imagen en Word, Excel, el correo electrónico y otros programas.</p>


<h2 id="snap">Cuadrícula y ajuste</h2>
<h3 id="snap-0">Mostrar cuadrícula</h3>
<p>(menú Ver o barra de herramientas) dibuja una cuadrícula sobre la página. Solo está en pantalla:
no se guarda en el PDF ni se imprime con él.</p>
<h3 id="snap-1">Configuración de cuadrícula</h3>
<p class="where">menú Ver; en la cinta, en la flecha a la derecha de los interruptores de
ajuste</p>
<p>El espaciado en pulgadas, milímetros o puntos, medido en
el papel, y cada cuánto se dibuja una línea más oscura. Con el zoom muy alejado, solo se muestran las líneas
más oscuras.</p>
<h3 id="snap-2">Ajustar a la cuadrícula</h3>
<p>Los puntos que dibuja o arrastra saltan a la intersección de la cuadrícula más cercana.</p>
<h3 id="snap-3">Ajustar a objetos</h3>
<p>Los puntos saltan a las esquinas, los puntos medios de los bordes, los centros y
los extremos de línea de las marcas cercanas, a los extremos de línea, los puntos medios y las esquinas del propio dibujo (útil en planos de CAD), y a las esquinas, los puntos medios de los bordes y el centro de las imágenes de la página (también giradas), de modo que el punto base de un comando CAD puede ser la esquina de una imagen.</p>
<ul>
<li>Las opciones de ajuste están en el menú Ver y en la barra de herramientas, en el grupo <b>Cuadrícula y ajuste</b> de
la pestaña Ver de la cinta, en el grupo <b>Escala y ajuste</b> de la pestaña Medir y en el grupo <b>Ajuste</b> de la
pestaña Organizar, en Configuración de cuadrícula y en Preferencias &gt; Páginas y visualización.</li>
</ul>
<h3 id="snap-5">Ajustar a la página</h3>
<p>Los puntos saltan a las esquinas de la página, a los puntos medios de sus bordes y a su centro, y sobre sus bordes,
de modo que una marca se puede alinear exactamente con el borde o con el centro de la página.</p>
<ul>
<li>Un cuadrado rosa indica un ajuste a un objeto; un círculo verde, un ajuste a la página; una cruz azul, un ajuste a la cuadrícula.
Cuando hay varios activados, gana un objeto cercano, luego la página y luego la cuadrícula.</li>
<li>El ajuste funciona con formas, líneas, mediciones, polígonos, llamadas, cuadros de texto, sellos,
notas y conteos, y al mover o cambiar el tamaño de las marcas. El lápiz y las herramientas de marcas de
texto no se ajustan.</li>
</ul>
<h3 id="snap-8">Al arrastrar una marca o una imagen</h3>
<p>(también una imagen u otro elemento de la propia página, movido
con Editar objetos) se ajusta todo su cuadro: con Ajustar a la página, su borde izquierdo, su centro o su borde
derecho se alinean con el borde izquierdo, el centro o el borde derecho de la página, y su parte superior, su
centro o su parte inferior con los de la página, cada dirección por separado, y una guía verde discontinua
muestra con qué se alineó (suelte una imagen cerca del centro de la hoja y queda exactamente en el centro); con
Ajustar a objetos, una de sus esquinas, los puntos medios de sus bordes o su centro va a un punto de una marca
cercana o a un punto del propio dibujo (extremos y puntos medios de líneas, esquinas; para los elementos de la
página movidos con Editar objetos, no sus propios puntos donde estaban; con ambos activados, el más cercano);
con Ajustar a la cuadrícula, su esquina
superior izquierda va a la cuadrícula.</p>
<h3 id="snap-9">Mantenga presionada Alt</h3>
<p>Mientras dibuja o arrastra para colocar un punto libremente, sin ajuste.</p>


<h2 id="kinds">Marca o contenido de la página</h2>
<p>Lo que agrega a un PDF es de uno de dos tipos, y KanzonasPDF dice cuál en cada paso.</p>
<h3 id="kinds-0">Las marcas</h3>
<p>(anotaciones: resaltados, comentarios, notas, formas y líneas dibujadas con
las herramientas de la pestaña Marcas, sellos, mediciones) quedan <b>encima de la página</b>. Se
pueden mover, ocultar, eliminar, poner en capas o acoplar, y la página de debajo queda como
estaba; otros lectores de PDF las muestran como comentarios.</p>
<h3 id="kinds-1">El contenido de la página</h3>
<p>Es la propia página: su texto, sus líneas y sus imágenes.
<b>Editar texto</b> (también el texto nuevo), <b>Editar objetos</b>, la herramienta <b>Imagen</b>,
<b>Borrar contenido</b> y las herramientas de la pestaña <b>Dibujo</b> lo cambian. Lo que escriben forma parte de la página: todos los lectores
lo muestran y lo imprimen, y no se puede ocultar ni quitar como una marca.</p>
<h3 id="kinds-2">Cómo saberlo</h3>
<p>El panel de propiedades muestra una etiqueta sobre su título, <b>Marca:
encima de la página</b> (violeta) o <b>Contenido de la página: cambia la propia página</b>
(verde azulado), para lo seleccionado y para la herramienta que va a usar. La descripción de
cada herramienta empieza también por <b>Marca:</b> o <b>Contenido de la página:</b>.</p>
<h3 id="kinds-3">Resaltar texto de dos maneras</h3>
<p>La herramienta <b>Resaltar</b> (pestaña Marcas) agrega
una marca de resaltado sobre las palabras: se puede quitar, y un revisor la ve como un
comentario. <b>Fondo del texto</b> (Propiedades, o el botón <b>ab</b> sobre el cuadro al editar
texto) colorea el fondo de las palabras en la propia página, como un marcador sobre papel: forma
parte del estilo de cada palabra, así que se mueve y se reajusta con sus palabras, se imprime
siempre y no es un comentario. Lo mismo vale para el <b>Subrayado</b> y el <b>Tachado</b>: los de
la pestaña Marcas son marcas; los de Propiedades al editar texto cambian el propio texto.</p>
<h3 id="kinds-4">El texto de la página en Propiedades</h3>
<p>Seleccione texto con Editar objetos (o en el modo
CAD) y Propiedades muestra su <b>Fuente</b>, <b>Tamaño de fuente</b>, <b>Negrita</b>,
<b>Cursiva</b>, <b>Subrayado</b>, <b>Tachado</b>, <b>Color del texto</b> y <b>Fondo del texto</b>
(en blanco, o "varios", cuando el texto seleccionado es distinto). Un cambio va a todo: el texto
se vuelve a escribir en la página donde está, cada palabra conserva el resto de su estilo, en un
solo paso que Deshacer revierte, y sigue seleccionado. Un tamaño o una fuente nuevos vuelven a ajustar un
párrafo de varias líneas a su propio ancho, como Editar texto; una sola línea (una etiqueta), el texto de lado y los
bloques de texto que agregó se escriben donde están, con sus líneas separadas (o juntas) tanto como crece (o se achica)
el tamaño. El texto en un ángulo que no es un cuarto de vuelta (una marca de agua en diagonal) no lleva subrayado,
tachado ni fondo. Para cambiar palabras sueltas, edite el texto (Editar texto) y selecciónelas en el cuadro.</p>


<h2 id="drawing">Pestaña Dibujo: líneas y formas dibujadas en la página</h2>
<p>La pestaña <b>Dibujo</b> dibuja líneas y formas en la propia página, como su propio dibujo
vectorial, igual que las líneas de un programa de CAD forman parte de un plano trazado. Las formas
de la pestaña Marcas siguen siendo marcas, encima de la página (vea Marca o contenido de la
página).</p>
<h3 id="drawing-0">Herramientas</h3>
<p>Línea, Flecha, Polilínea, Polígono, Rectángulo, Elipse, Círculo, Arco,
Nube y Lápiz (también en Herramientas &gt; Dibujo). Se dibujan igual que las formas del mismo
nombre de la pestaña Marcas: arrastrando (en el modo CAD, clic, mover, clic); Polilínea y
Polígono con un clic en cada punto, doble clic o Enter para terminar; Arco con el inicio, un punto
por el que pasa y el final. Las vistas previas, el ajuste, Shift (pasos de 45&deg;, cuadrados y
círculos) y la línea de comandos de CAD funcionan igual. Una herramienta de Dibujo siempre
dibuja: un clic sobre una marca no la elige. En la línea de comandos de CAD, "rect" sigue siendo
el Rectángulo de la pestaña Marcas: escriba "drawing rect" (su nombre en inglés) para este.</p>
<h3 id="drawing-1">Estilo</h3>
<p>Con una herramienta de Dibujo elegida, el panel de propiedades muestra el
estilo de esa herramienta para las próximas formas: Color de línea, Relleno (y Sin borde, Sin
relleno), Grosor de línea, Estilo de línea, la Punta de flecha inicial y final y la Flecha
central de las líneas (ninguna, abierta o cerrada), Opacidad y Opacidad del relleno. Negro, de
1 pt, por omisión, como suelen ser las líneas de un dibujo; se guarda para la próxima vez,
aparte de los estilos de las herramientas de marcas. Una forma sin color de línea ni relleno no
dibuja nada.</p>
<h3 id="drawing-2">Su propia capa</h3>
<p>Todo lo que dibuja la pestaña Dibujo va a una capa del PDF,
<b>KanzonasPDF drawing</b>, creada la primera vez que dibuja. El panel Capas la muestra:
desmárquela para ocultar el dibujo, en pantalla y al imprimir, como hacen otros programas de PDF
que muestran capas. Si vuelve a dibujar mientras está oculta, se muestra de nuevo.</p>
<h3 id="drawing-3">Cómo distinguirlo de las marcas</h3>
<p>Su propia pestaña, su propia capa, la etiqueta de
Propiedades <b>Contenido de la página: cambia la propia página</b> para sus herramientas y para lo
que dibujaron, y una selección <b>naranja</b> cuando Editar objetos o el modo CAD lo seleccionan
(las demás líneas y formas de la página se ven en azul); Propiedades dice además que está en la
capa KanzonasPDF drawing.</p>
<h3 id="drawing-4">Cambiarlo después</h3>
<p>Es el propio dibujo de la página, así que <b>Editar objetos</b>
(también en la pestaña Dibujo) trabaja con él como con cualquier línea de la página: selecciónelo,
muévalo, cambie su tamaño, gírelo, elimínelo y cópielo; cambie su Color de línea, Color de
relleno, Grosor de línea, Estilo de línea y puntas de flecha en Propiedades; llévelo Al frente,
Adelante, Atrás o Al fondo; agrúpelo con las líneas del propio dibujo (cada una conserva su capa
dentro del grupo) y desagrúpelo. No aparece en la lista de marcas ni se puede acoplar: ya forma
parte de la página.</p>
<h3 id="drawing-5">Convertir en dibujo</h3>
<p class="where">pestaña Dibujo, Herramientas &gt; Dibujo, el menú del clic
derecho de una marca</p>
<p>Las marcas de formas y líneas seleccionadas (rectángulos, elipses,
círculos, nubes, polígonos, líneas, flechas, polilíneas, arcos y trazos de lápiz) pasan a ser
dibujo de la página en la capa KanzonasPDF drawing, con el mismo aspecto exacto, y dejan de ser
marcas. Las mediciones, notas, sellos, cuadros de texto, llamadas y resaltados siguen siendo
marcas.</p>
<h3 id="drawing-6">Deshacer</h3>
<p>Cada forma dibujada es un paso, y también cada Convertir en dibujo. Guardar
los conserva, y el archivo abierto de nuevo los tiene en su capa.</p>


<h2 id="properties">Colores, bordes y estilos (Panel de propiedades)</h2>
<ul>
<li>Con una herramienta activa, el panel de propiedades (F6) define el <b>estilo predeterminado</b> de esa herramienta, que se guarda
para la próxima vez. Con una marca seleccionada, cambia <b>esa marca</b>. El título del panel dice cuál:
<b>Seleccionado: Rectángulo</b> sobre una franja azul (la marca de la página), o <b>Rectángulo: estilo
predeterminado</b> sobre una franja ámbar (las próximas que haga con la herramienta).</li>
</ul>
<h3 id="properties-1">Lo que acaba de dibujar queda seleccionado</h3>
<p>, con su herramienta aún elegida: cambie enseguida su color,
grosor u opacidad en Propiedades, y arrastre de nuevo para dibujar la siguiente (que pasa a ser la seleccionada).
Haga clic en un lugar vacío o pulse Esc para deseleccionarla; Propiedades vuelve entonces a definir el estilo de la
herramienta. (En el modo CAD, como en AutoCAD, lo que dibuja no queda seleccionado.)</p>
<h3 id="properties-2">Establecer como predeterminado</h3>
<p class="where">clic con el botón derecho en una marca</p>
<p>Su estilo pasa a ser el estilo
predeterminado de su herramienta, para las próximas que haga con ella (como Set as Default de Bluebeam).</p>
<ul>
<li>El control <b>Opacidad</b> se aplica al soltarlo, al hacer clic en su guía o al pulsar las flechas del teclado
sobre él. Las marcas de imagen, también las capturas pegadas en el gris junto a una página, admiten una
opacidad.</li>
</ul>
<h3 id="properties-4">Opacidad del relleno</h3>
<p class="where">cuadros de texto, llamadas, rectángulos, elipses, polígonos, nubes, Área,
Perímetro y Volumen</p>
<p>Cuán sólido es el relleno, de 100 (sólido) a 0 (ninguno), mientras el contorno y el
texto conservan la <b>Opacidad</b>; el relleno se dibuja con ambas a la vez (una opacidad del relleno de 50 en
una marca con opacidad 50 queda sólida en una cuarta parte). Se dibuja en la propia marca, así que otros
visores de PDF también la muestran.</p>
<ul>
<li>Color de línea, relleno (o <b>Sin relleno</b>), <b>Sin borde</b> para cuadros y formas, color del texto,
grosor de línea, tamaño de fuente, puntas de flecha, borde de nube, opacidad.</li>
</ul>
<h3 id="properties-6">Tamaño de punta de flecha</h3>
<p class="where">líneas, flechas, polilíneas, arcos, curvas, llamadas y cotas</p>
<p>Sus puntas de
flecha y otros extremos de línea, y su flecha central, del 25% al 500% del tamaño que da su grosor de línea (100%), para
que una línea fina pueda tener puntas grandes. Otros programas PDF conocen sus extremos; uno que vuelva a dibujar la marca
a partir de sus ajustes los dibuja al tamaño habitual.</p>
<h3 id="properties-7">Elegir un color</h3>
<p>Cada botón y orden de color (Propiedades, <b>Color de línea...</b>,
<b>Color de relleno...</b> y <b>Color del texto...</b> de Editar objetos, el cuadro de edición de texto,
<b>Color del marcador...</b>, Marca de agua, Fondo, Procesamiento por lotes) abre la misma ventana de color. Encima del selector
de color habitual tiene dos filas de muestras: <b>Recientes</b>, los últimos 12 colores que eligió en cualquier
parte de KanzonasPDF, el más reciente primero (se conservan al reiniciar), y <b>En este documento</b>, los colores
que usan las marcas del documento abierto (sus colores de línea, relleno y texto), el más usado primero. Haga clic
en una muestra para elegir su color; apunte a ella para ver su valor (#rrggbb). Cualquier color que elija, desde
una muestra o desde el selector, pasa al principio de Recientes. Una fila aparece solo cuando tiene colores (sin
documento abierto: sin la fila En este documento).</p>
<ul>
<li>Líneas (Línea, Flecha, Polilínea, Arco, Curva): <b>Punta de flecha inicial</b> y <b>Punta de flecha final</b>,
cada una de su propio tipo (abierta, cerrada, invertida, círculo, cuadrado, rombo, barra o ninguna), para que una línea
pueda apuntar en ambos sentidos; <b>Flecha central</b> (abierta o cerrada), a mitad de la línea, en el sentido en que se dibujó;
y <b>Estilo de línea</b>: continua, discontinua, punteada o raya y punto, con rayas tan largas como ancha es la línea.
Cuando un extremo es cerrado (relleno), un círculo, cuadrado o rombo en el otro extremo también se rellena: una línea PDF
tiene un solo color de relleno para sus extremos. La flecha central se dibuja en la propia marca, porque PDF no tiene punta
de flecha central: KanzonasPDF la conserva, pero otro programa que vuelva a dibujar la marca a partir de sus ajustes muestra
la línea sin ella.</li>
</ul>
<h3 id="properties-9">Restablecer valores predeterminados</h3>
<p>Devuelve una herramienta a su estilo original.</p>
<h3 id="properties-10">Caja de herramientas</h3>
<p class="where">F8, o la pestaña Ver</p>
<p>Sus estilos de marca favoritos, a un clic de distancia. F8
o el botón lo abre y, cuando está visible, lo vuelve a cerrar (si está detrás de la pestaña
Propiedades, pasa al frente). Haga clic en una entrada y luego
dibuje: obtiene esa herramienta con ese color y ese tamaño, y la configuración normal de la herramienta se queda como
estaba. Empieza con algunas entradas listas para usar (nube de revisión roja, resaltado amarillo y verde,
flecha roja, rectángulo azul, cuadro de texto rojo, llamada amarilla, sellos APROBADO y RECHAZADO); cámbieles el nombre
o elimínelas (clic con el botón derecho). Para guardar las suyas: dibuje una marca y aplíquele un estilo, selecciónela y haga clic en
<b>Agregar</b>. <b>Más</b> &gt; Agregar las herramientas iniciales recupera las entradas listas para usar; Exportar caja de herramientas /
Importar caja de herramientas comparte un cofre con otras personas.</p>


<h2 id="rotate">Girar marcas</h2>
<ul>
<li>Seleccione una forma y arrastre el <b>controlador redondo</b> que está encima de ella (en el modo CAD: clic en él,
mover, clic). Mantenga presionada Shift para pasos de 15&deg;.</li>
<li>O escriba un ángulo en <b>Rotación</b> en el panel de propiedades (en sentido antihorario).</li>
<li>Los cuadros de texto y las llamadas giran en pasos de 90&deg; (una limitación de los cuadros de texto de PDF).</li>
</ul>

<h2 id="arrange">Alinear, distribuir y orden de apilamiento (Organizar)</h2>
<ul>
<li>Seleccione dos o más elementos y luego use la barra de herramientas o el menú <b>Organizar</b>: Alinear a la izquierda,
Alinear al centro (horizontalmente), Alinear a la derecha, Alinear arriba, Alinear al medio (verticalmente), Alinear abajo.
Los elementos pueden ser de cualquier tipo y estar mezclados: marcas, y las líneas, formas, imágenes y texto propios de la
página seleccionados con Editar objetos o con un cuadro de selección del modo CAD. El texto de la página solo se mueve (su
cuadro conserva su tamaño). Todo el cambio se deshace con un solo Ctrl+Z.</li>
</ul>
<h3 id="arrange-1">Alinear respecto a</h3>
<p>Alinear con la primera seleccionada (el valor predeterminado), Alinear con la última seleccionada,
Alinear con toda la selección o Alinear con la página. Elíjalo en la lista desplegable de la barra de herramientas o en Organizar &gt;
Alinear respecto a. La primera y la última siguen el orden en que seleccionó los elementos, tanto marcas como objetos
propios de la página. La primera marca seleccionada tiene un contorno más grueso.</p>
<h3 id="arrange-2">Distribuir horizontalmente</h3>
<p>/ <b>Distribuir verticalmente</b> (tres o más): espacios iguales;
las dos de los extremos no se mueven.</p>
<h3 id="arrange-3">Traer al frente</h3>
<p>(Ctrl+Shift+]), <b>Traer adelante</b> (Ctrl+]),
<b>Enviar atrás</b> (Ctrl+[), <b>Enviar al fondo</b> (Ctrl+Shift+[). Con imágenes o formas de
la propia página seleccionadas (herramienta Editar objetos), estos comandos cambian, en su lugar, el orden de esos objetos en la página
(vea Editar las imágenes, formas y texto propios del PDF).</p>
<h3 id="arrange-4">Agrupar</h3>
<p>(Ctrl+Shift+G; menú Organizar, el grupo Grupo de la pestaña Organizar, o el menú del botón derecho)
hace de las marcas seleccionadas un grupo: un clic en cualquiera las selecciona todas, así que se mueven, se copian,
cambian de estilo (Propiedades) y se eliminan juntas, y sus copias también son un grupo. <b>Desagrupar</b>
(Ctrl+Alt+G) las vuelve a separar. Agrupar grupos que ya estaban agrupados entre ellas forma un grupo más grande.
Alinear y Distribuir mueven un grupo como un solo elemento, así que sus marcas mantienen su lugar en él.
Es el grupo del estándar PDF (una marca "en respuesta a" la primera, del tipo Grupo), así que Acrobat también las
mantiene juntas; en otros programas quedan como marcas separadas.
Con líneas, formas, imágenes y texto del propio dibujo de la página seleccionados (herramienta Editar objetos, o
el modo CAD), <b>Agrupar</b> los convierte en un grupo de dibujo, del tipo en que los programas CAD exportan los
bloques: un clic en cualquier parte, también en su texto, lo selecciona entero, y se mueve, se copia y se elimina
como un solo objeto; Desagrupar lo vuelve a separar y deja sus piezas seleccionadas. Se dibuja donde estaba la última
de ellas, así que lo que se dibujaba entre ellas queda debajo. Su texto se escribe de nuevo dentro de él con su propia
fuente, tamaño y color, como al mover texto; se puede seguir buscando y copiando. Editar texto lo sigue cambiando, pero
una línea cambiada así sale del grupo (vuelva a agruparla, o desagrupe primero y agrupe después). Los objetos
de capas distintas pueden ser un mismo grupo: cada uno conserva su capa dentro de él, así que al desactivar una capa en
el panel Capas se siguen ocultando solo los objetos de esa capa. No pueden serlo los objetos dibujados con recortes
distintos (recortados a áreas distintas), ni las partes de una página etiquetada que pertenecen a etiquetas
distintas. Las marcas y los objetos propios de la página no pueden ser un mismo grupo (un PDF los mantiene separados): con ambos
seleccionados, Agrupar queda en gris y su información sobre herramientas dice por qué. Un grupo seleccionado se
muestra como un solo recuadro, y Propiedades lo nombra con lo que contiene, por ejemplo
<b>Seleccionado: Grupo (31 objetos)</b> (contando también los objetos de los grupos que hay dentro). En un dibujo
grande, agrupar y mover un grupo es rápido: se hace a partir de los objetos ya leídos.</p>
<h3 id="arrange-5">Voltear horizontalmente</h3>
<p>/ <b>Voltear verticalmente</b> (menú Organizar, el grupo Grupo, o el menú del botón
derecho) reflejan la selección de izquierda a derecha o de arriba abajo por su centro, tal como se ve la página; un
grupo se voltea como uno solo (cada parte a su lugar reflejado), y los objetos propios de la página seleccionados con
Editar objetos también se voltean. Simetría del modo CAD hace lo mismo respecto a cualquier línea en la que haga clic.
El texto se sigue leyendo al derecho.</p>


<h2 id="objects">Panel Objetos y bloqueo</h2>
<h3 id="objects-0">Panel Objetos</h3>
<p class="where">Ver &gt; Panel de objetos, o su icono en la franja de paneles</p>
<p>Todas las marcas de la
página actual, de delante (arriba en la lista) hacia atrás. Haga clic en una fila para seleccionar esa marca incluso
cuando está completamente tapada por otras; Ctrl/Shift+clic selecciona varias. Al frente, Subir, Bajar
y Al fondo cambian el orden de apilamiento.</p>
<h3 id="objects-1">Columna Bloquear</h3>
<p class="where">Organizar &gt; <b>Bloquear lo seleccionado</b> (Ctrl+L)</p>
<p>Una marca bloqueada se comporta
como si fuera parte de la página. No se puede hacer clic en ella, moverla, seleccionarla ni borrarla, y arrastrar
sobre ella inicia en cambio un cuadro de selección o una marca nueva. Desmarque Bloquear (u Organizar &gt;
<b>Desbloquear todas las marcas</b>) para volver a editarla. El bloqueo es el indicador estándar "bloqueado" de PDF, así que
Acrobat y PDF-XChange también lo respetan.</p>
<h3 id="objects-2">Columna Mostrar</h3>
<p>Oculta una sola marca (sigue en el archivo; desmarcar Mostrar marcas en el
menú Revisar las oculta todas).</p>
<ul>
<li>La última fila, <b>Contenido de la página</b>, es el propio PDF original. Su texto y su dibujo no son
objetos separados que pueda elegir (un plano de CAD puede contener más de 100,000 trozos de línea); use Editar
texto para su texto y la pestaña Capas para las capas de CAD.</li>
</ul>

<h2 id="stamps">Sellos</h2>
<ul>
<li>Herramienta Sello (M): elija un sello en Propiedades (Aprobado, Borrador, ... o escriba su propio texto)
y luego haga clic para colocarlo.</li>
</ul>
<h3 id="stamps-1">Agregar mi nombre</h3>
<p>Y <b>Agregar la fecha</b> son casillas separadas. Cambiarlas en un
sello ya colocado lo vuelve a dibujar (una fecha agregada de nuevo muestra la fecha de hoy).</p>
<h3 id="stamps-2">Agregar sello de imagen…</h3>
<p>Agrega su propia imagen (PNG/JPG) a la lista de sellos. Un sello
muestra como máximo 200 caracteres de su texto, y un sello para rellenar como máximo 20 filas.</p>
<h3 id="stamps-3">Sellos para rellenar</h3>
<p><b>Para rellenar: OC n.º / Fecha de pedido</b> y <b>Para rellenar: Solicitud n.º / Fecha
de envío</b> en la lista de sellos. Al hacer clic para colocar uno, un cuadro pide el número y la
fecha (la fecha empieza siendo la de hoy, en el formato de fecha de Preferencias &gt; Usted). Haga doble clic en uno ya
colocado para cambiar lo que dice; cambia de tamaño para ajustarse. Su texto de comentario (en la Lista de marcas, en su CSV
y en otros programas de PDF) se lee como "OC n.º OC-4471, Fecha de pedido 26/10/2026".</p>


<h2 id="legends">Leyendas</h2>
<h3 id="legends-0">Leyenda</h3>
<p>(pestaña Marcas, Herramientas &gt; Marcas &gt; Leyenda; en la pestaña CAD bajo la flecha de
Sello), como en Bluebeam: haga clic donde va su esquina superior izquierda, o arrastre un cuadro
para fijar su ancho (el texto toma el tamaño que cabe). Coloca un cuadro que lista los tipos de
marcas usados: cada fila tiene una pequeña muestra dibujada con el estilo de esa marca (color,
grosor de línea, relleno, nube, punta de flecha...), su etiqueta (el nombre de la herramienta, o el
asunto de la marca cuando lo tiene, como suelen tenerlo las marcas de Bluebeam; el nombre del grupo
de un conteo; la palabra de un sello) y cuántas hay. Las marcas de un mismo tipo con estilos
distintos (nubes rojas y nubes azules) tienen una fila cada una. Las mediciones muestran además su
longitud, área o volumen total, en las unidades de la página (Medir &gt; Establecer escala).</p>
<h3 id="legends-1">Se actualiza sola</h3>
<p>Cuando se agregan, cambian o eliminan marcas, como parte del mismo
cambio: Ctrl+Z deshace la marca y la actualización de la leyenda juntas, y Rehacer vuelve a poner
ambas. Nunca se cuenta a sí misma ni a otra leyenda, ni a las marcas ocultas, las marcas de censura,
los marcadores de posición de firma, ni las respuestas y estados de revisión de un hilo de
comentarios (son parte de la marca a la que responden). Aplicar censuras la vuelve a dibujar con las marcas que
quedan (vea Censura).</p>
<h3 id="legends-2">Opciones</h3>
<p class="where">panel Propiedades: elíjalas antes de colocarla, con la herramienta Leyenda
elegida, o en una leyenda seleccionada</p>
<p><b>Título</b> (Leyenda al principio; vacío para ninguno),
<b>Marcas de</b> <b>Esta página</b> o <b>Todo el documento</b> (todas las páginas, con los totales
en las unidades de esta página), <b>Mostrar la cantidad</b>, <b>Mostrar los totales de las
mediciones</b>, <b>Tamaño del texto</b>, <b>Borde</b> y su color, el relleno y el color del
texto.</p>
<ul>
<li>Se mueve, cambia de tamaño (el texto crece o se achica con el cuadro), se copia, se bloquea y se
deshace como cualquier marca. Es una marca de sello estándar con su propia apariencia, así que otros
programas de PDF la muestran e imprimen tal como se ve aquí, y Acoplar comentarios la vuelve parte
de la página.</li>
</ul>

<h2 id="images">Imágenes y archivos adjuntos (videos y más)</h2>
<h3 id="images-0">Herramienta Imagen</h3>
<p>Arrastre un cuadro y elija una imagen (PNG, JPEG, BMP, GIF, TIFF) o un dibujo SVG. Se
ajusta dentro del cuadro conservando sus proporciones; si solo hace clic, se coloca con su tamaño natural. Un SVG entra
con sus propias líneas, formas y texto, nítido con cualquier zoom, como un solo grupo en <b>Editar objetos</b> (Desagrupar
lo separa en sus formas); una imagen que el SVG solo enlaza, en otro archivo, se deja fuera.
La imagen se incrusta en el PDF con su calidad y su tamaño de archivo originales y pasa a formar parte de
la propia página, como Agregar imagen de Acrobat: los visores de PDF no pueden moverla ni eliminarla. Muévala, cambie su tamaño,
gírela o elimínela con <b>Editar objetos</b> (Shift+O), como en Acrobat y PDF-XChange. Para una
imagen que siga siendo una marca movible, use <b>Agregar sello de imagen…</b> con la herramienta Sello. Las firmas,
las iniciales y las fechas colocadas forman parte de la página de la misma manera.</p>
<h3 id="images-1">Herramienta Adjuntar archivo</h3>
<p>Haga clic donde debe ir el icono del clip y elija cualquier archivo, como
un video, una hoja de cálculo o una foto. El archivo se incrusta dentro del PDF, así que viaja con él.
<b>Haga doble clic en el icono</b> para abrir el archivo en el programa que Windows usa para él (los videos se reproducen
en su reproductor de video habitual). Adobe Acrobat, Bluebeam y PDF-XChange también pueden abrirlos.</p>
<ul>
<li>Los videos no se reproducen dentro de la página: eso solo funciona en unos pocos lectores de PDF, así que adjuntar
es la forma fiable de enviar un video con un PDF. Los archivos grandes hacen que el PDF crezca otro tanto
(se le advierte por encima de 50 MB).</li>
</ul>
<h3 id="images-3">Archivos adjuntos</h3>
<p class="where">menú Documento</p>
<p>Todos los archivos adjuntos a este PDF, incluidos los que agregaron
otros programas. Abrir, Guardar como, Ir a su página o Eliminar.</p>
<ul>
<li>Por su seguridad, Abrir pregunta primero y solo abre documentos, imágenes, sonido,
video y dibujos comunes (PDF, texto, Word/Excel/PowerPoint sin macros, imágenes, MP3/MP4,
DWG/DXF...). Todo lo demás, incluidos programas, scripts, páginas web y archivos de Office con
macros, no se abre: use Guardar como y ábralo usted mismo si confía en él. Las copias abiertas se
marcan como descargadas de internet, de modo que Windows y Office las tratan con la misma
precaución.</li>
</ul>

<h2 id="editobjects">Editar las imágenes, formas y texto propios del PDF</h2>
<ul>
<li>Herramienta Editar objetos (Shift+O; pestaña Inicio, menú Herramientas), como Editar contenido de Bluebeam: actúa sobre
las imágenes (logotipos, fotos, escaneos) y las formas vectoriales (líneas, rectángulos, círculos, curvas,
zonas con relleno, trazos de CAD) que forman parte de la propia página, no sobre las marcas (en el modo del mouse CAD también toma
las marcas dibujadas encima: vea Modo CAD). Coloque el puntero sobre un objeto
para verlo contorneado; haga clic para seleccionarlo. Las líneas se detectan a unos pocos píxeles; una forma con relleno
se detecta en cualquier punto de su interior.</li>
</ul>
<h3 id="editobjects-1">Texto</h3>
<p>El texto propio de la página (el texto que agregó y el texto del PDF) se selecciona
párrafo a párrafo: haga clic en una palabra para seleccionar su párrafo; todo lo que agregó de una
vez se selecciona junto. Un cuadro de selección toma texto solo cuando no contiene imágenes ni formas
(así, un cuadro alrededor de un detalle de un dibujo selecciona sus trazos, no sus rótulos); Ctrl+clic agrega texto
a una selección. En el modo del mouse <b>CAD</b>, la selección funciona como en AutoCAD: una ventana azul (de izquierda a
derecha) toma las líneas, el texto, las imágenes y las marcas que quedan completamente dentro, un recuadro de captura verde (de derecha
a izquierda) todo lo que toca, texto y trazos juntos; los clics, los recuadros y los lazos agregan a la selección, Shift
quita, Escape la borra, y los comandos de la pestaña CAD la cambian (vea Modo CAD). Presione <b>Supr</b> (o Retroceso) o haga clic con el botón derecho &gt; <b>Eliminar</b> para quitarlo;
arrástrelo para moverlo (los resaltados y otras marcas que tenga encima se mueven con él). Copiar, Cortar, Pegar y
Duplicar (Ctrl+C, Ctrl+X, Ctrl+V, Ctrl+D) lo copian con sus estilos como texto de la página, también a otra página o
a otro documento (vea Copiar, cortar y pegar). Aquí el texto no se redimensiona,
no se gira ni se reordena en la pila: cambie sus palabras, su fuente y su tamaño con Editar texto. Las imágenes y las líneas
que tiene debajo se quedan. Si otro texto se superpone tanto que algunas de sus letras también desaparecerían,
KanzonasPDF pregunta primero. El texto invisible (la capa de texto reconocido de un escáner) no se selecciona.</p>
<h3 id="editobjects-2">Grupos</h3>
<p>Un grupo de dibujo que la página coloca como una sola pieza (las marcas y los sellos acoplados
se convierten en esto, y algunos programas exportan un dibujo entero como uno solo) se selecciona, se mueve, se redimensiona,
se gira, se elimina y se reordena en la pila como un solo objeto, como en Acrobat y PDF-XChange. Un grupo que
ocupa toda la página no se selecciona con un clic (eso tomaría la hoja cada vez que hiciera clic en
papel en blanco): arrastre un cuadro de selección alrededor de la página para seleccionarlo.
Botón derecho &gt; <b>Agrupar</b> (Ctrl+Shift+G) hace de las líneas, formas, imágenes, texto y grupos
seleccionados un solo grupo (vea Alinear, distribuir y orden de apilamiento). Un clic en el texto de un grupo
selecciona el grupo.
Haga clic con el botón derecho en un grupo &gt; <b>Desagrupar</b> para separarlo: se ve igual, pero sus formas e
imágenes pasan a ser objetos separados que puede seleccionar uno por uno, y su texto se puede cambiar con
Editar texto. Un grupo que solo contiene otro grupo (como lo escriben muchos programas) se separa
de una vez; un grupo con grupos dentro sigue teniéndolos después de un Desagrupar.</p>
<h3 id="editobjects-3">Varios a la vez</h3>
<p>Ctrl+clic agrega o quita un objeto, o arrastre un cuadro desde un espacio vacío
para seleccionar todo lo que esté completamente dentro de él (Ctrl+arrastrar agrega a la selección). En los dibujos de CAD, una
"forma" suele ser muchas líneas separadas, así que un cuadro es la manera más rápida de tomarla. <b>En varias páginas:</b> lo seleccionado en una página sigue seleccionado (con un contorno azul de trazos) mientras agrega a la selección en otra; Supr lo elimina todo en un solo paso (un Deshacer lo devuelve todo), y los demás comandos (mover, las flechas, Copiar, Propiedades...) trabajan con lo seleccionado en la página en la que está. Un clic normal empieza de nuevo.</p>
<ul>
<li>Arrastre la selección para moverla. Las formas siguen al puntero (no son un cuadro vacío),
y el texto se mueve tal cual y deja vacío su lugar anterior, para que no parezca copiado mientras lo arrastra;
la página en sí solo cambia cuando suelta el botón, así que un grupo grande se sigue arrastrando con rapidez. Si
la suelta sobre otra página, se mueve allí (su contorno muestra dónde queda); las marcas arrastradas con Seleccionar
hacen lo mismo.
Arrastre un controlador de esquina para cambiar su tamaño conservando sus proporciones
(mantenga presionada Shift para estirarla libremente), o un controlador lateral para hacerla más ancha o más alta. Cambiar el tamaño de una forma también
cambia la escala del grosor de sus líneas (en el modo CAD se hace clic en un controlador, se mueve y se vuelve a hacer
clic: vea Modo CAD). <b>Gírela</b> arrastrando el <b>controlador redondo</b> que tiene encima: gira
alrededor de su centro, el ángulo aparece en la barra de estado y Shift la gira en pasos de 15&deg;. Para girarla un ángulo
exacto, haga clic con el botón derecho &gt; <b>Girar un ángulo...</b> y escriba los grados (en sentido contrario a las agujas
del reloj, como la Rotación de una marca; -90 la gira un cuarto en el sentido de las agujas del reloj). El panel
<b>Propiedades</b> también lo muestra: una imagen o un grupo muestra su <b>Rotación</b> (escriba un ángulo y gira hasta él); las
líneas y formas, o varios objetos, no guardan un ángulo propio, así que muestra <b>Girar</b> (muestra cuánto han girado desde que
los seleccionó: escriba un número, o súbalo o bájelo con las flechas, de 5&deg; en 5&deg;, y giran la diferencia;
una selección nueva empieza en 0). El texto se mueve, no se
gira, así que una selección con texto no tiene controlador redondo (Girar del modo CAD también deja el texto donde está).</li>
</ul>
<h3 id="editobjects-5">Grosor de línea</h3>
<p>En el panel <b>Propiedades</b>: con líneas o formas con contorno
seleccionadas (Editar objetos, o el modo CAD), muestra su grosor tal como se dibuja en la página, en puntos (en blanco
si son distintos). Escriba un grosor y pulse Intro, o súbalo o bájelo con las flechas, y se dibujan con ese grosor, cada cambio
un paso que Deshacer revierte; el
resto de la página queda como estaba. Es el grosor en la página, sea cual sea la escala a la que se dibuja una línea
en el dibujo. Para ver cada línea fina un rato sin cambiar el archivo, use Ver &gt; Mostrar
grosores de línea.</p>
<ul>
<li>Junto a él, para la misma selección: <b>Color de línea</b> (líneas y contornos) y <b>Color de relleno</b>
(formas rellenas), tal como los tiene el dibujo; <b>Estilo de línea</b> (continua, discontinua, punteada, raya y punto);
y, para las líneas (rectas, polilíneas y curvas, no formas cerradas), <b>Punta de flecha inicial</b>, <b>Punta de flecha
final</b> y <b>Flecha central</b>: ninguna, abierta o cerrada (un triángulo de contorno). Las puntas de flecha pasan a
formar parte de la línea: se mueven, giran y cambian de color con ella, y tienen su mismo grosor. <b>Tamaño de punta
de flecha</b> las hace del 25% al 500% del tamaño que da el grosor de la línea (100%); se mantiene cuando cambian el
grosor, el Estilo de línea o las puntas de flecha. Cada cambio es un paso que Deshacer revierte; elegir ninguna las
quita de nuevo. En una línea discontinua o punteada se dibujan continuas. Las herramientas Línea, Flecha, Polilínea y
Arco de la pestaña Dibujo también tienen Tamaño de punta de flecha.</li>
<li>Supr (o Retroceso) elimina la selección. Haga clic con el botón derecho para Cortar, Copiar, Pegar y Duplicar,
Desagrupar (grupos), Girar en el sentido de las agujas del reloj, Girar
en sentido contrario a las agujas del reloj, Girar un ángulo..., los comandos de orden de apilamiento y Eliminar, y, para una sola imagen, Copiar imagen
(Ctrl+V la pega como una marca de imagen) y Guardar imagen como…. Esc anula la selección.</li>
</ul>
<h3 id="editobjects-8">Duplicar</h3>
<p>(Ctrl+D) coloca copias del texto, las imágenes y las formas seleccionados un poco más abajo y a la
derecha en la misma página, seleccionadas, para que pueda arrastrarlas a su lugar. <b>Copiar</b> (Ctrl+C),
<b>Cortar</b> (Ctrl+X) y <b>Pegar</b> (Ctrl+V) las llevan a otra página o a otro documento (vea Copiar, cortar y
pegar).</p>
<h3 id="editobjects-9">Orden de apilamiento</h3>
<p>Cuando los objetos propios de la página se tapan entre sí, seleccione uno y use
<b>Traer al frente</b> (Ctrl+Shift+]), <b>Traer adelante</b> (Ctrl+]), <b>Enviar atrás</b>
(Ctrl+[) o <b>Enviar al fondo</b> (Ctrl+Shift+[), desde el menú contextual u Organizar. Al frente y
al fondo significan delante o detrás de todo lo que hay en la página, incluido el texto de la página; adelante y
atrás lo mueven más allá del siguiente objeto con el que se superpone. El objeto conserva sus colores, su estilo de línea y su
transparencia. Si estaba recortado por un contorno de recorte donde estaba, deja de estarlo donde
queda.</p>
<ul>
<li>Solo cambian los objetos seleccionados: mover, cambiar el tamaño y girar conservan su lugar en el
orden de dibujo (el texto impreso sobre una imagen sigue encima), sus colores y sus estilos de línea, y
las imágenes no se vuelven a comprimir, así que la calidad no baja. Ctrl+Z deshace cada cambio.</li>
<li>Los objetos dentro de un objeto agrupado (un XObject de formulario; use primero Desagrupar) y los contornos de
recorte no se pueden seleccionar con esta herramienta. En los dibujos muy grandes, el primer clic en una página
tarda un momento mientras se lee la página.</li>
</ul>

<h2 id="edittext">Editar el texto propio del PDF</h2>
<h3 id="edittext-0">Texto nuevo</h3>
<p class="where">la herramienta <b>Editar texto</b>, Ctrl+E, pestaña Inicio: una sola herramienta cambia el
texto de la página y le agrega texto, así que no hay que cambiar entre dos</p>
<p><b>haga clic en un lugar vacío</b>
y escriba (Enter termina, Shift+Enter empieza una línea nueva; un clic en otro lugar también termina). El texto se
escribe en la propia página, como Agregar texto de Acrobat: los visores de PDF no pueden cambiarlo, y Editar texto lo
cambia más adelante. Cuando hay texto seleccionado, un clic en un lugar vacío solo quita la selección; haga clic de
nuevo para escribir allí. Con Editar texto elegido y ningún texto abierto, Propiedades muestra <b>Texto nuevo</b>:
elija allí su fuente (cualquier fuente instalada, además de Negrita y Cursiva), su tamaño y su color. El
<b>Tamaño de fuente</b> y la <b>Fuente</b> también se pueden cambiar mientras escribe: cambian las palabras
seleccionadas en el cuadro, o todas cuando no hay ninguna seleccionada, y se ven de inmediato; el texto siguiente vuelve
a empezar con la fuente y el tamaño de Texto nuevo. (Antes era una herramienta aparte,
Agregar texto, Shift+T.)
Los botones de estilo sobre el cuadro dan estilo a palabras sueltas, como en Editar texto (vea <b>Negrita, cursiva,
subrayado y color para palabras sueltas</b> más abajo). El cuadro es tan ancho como lo que escribe, y crece y
se estrecha con ello, y es transparente: las líneas, el texto y las marcas de la página que hay debajo se ven, para que
pueda alinear las palabras con ellos (también el cuadro de Editar texto, que quita de la página bajo el cuadro el texto
que se está editando mientras escribe). El texto que se escribe ampliado (más abajo) va en un cuadro blanco, igual que el
de Editar texto en un plano tan pesado que tarda un momento en dibujarse (allí, el texto arrastrado con Editar objetos
se mueve como su contorno y se queda en su sitio hasta que suelta el botón). Arrastre un controlador lateral del cuadro para hacerlo más
estrecho, y las palabras se ajustan a su ancho. Solo se guardan en el archivo las letras que se usan.
<br><b>Texto pequeño con la vista alejada</b> (un plano visto entero): el texto que sería demasiado pequeño para leerse
con ese zoom, nuevo o editado, se escribe ampliado en un cuadro justo debajo de su lugar, y una vista
previa a su tamaño real, con un contorno discontinuo fino, muestra exactamente dónde va. Arrastre el cuadro para
mover el texto; la vista previa lo sigue. El texto
nuevo se recuerda como un solo bloque: Editar texto lo vuelve a abrir entero (vea <b>Editar el texto que
agregó</b> más abajo).</p>
<h3 id="edittext-1">Seleccionar, mover y copiar texto con Editar texto</h3>
<p class="where">como los cuadros de texto de PowerPoint</p>
<p>Un
<b>clic</b> en el texto lo selecciona como una sola pieza, su párrafo o todo lo que agregó de una vez,
con un contorno alrededor, y Propiedades muestra su fuente, su tamaño y su estilo (cambiados allí, cambian el texto
seleccionado). <b>Presione sobre él y arrastre</b> para moverlo: el propio texto sigue al puntero y su lugar anterior
queda vacío. <b>Copiar</b> (Ctrl+C), <b>Cortar</b> (Ctrl+X), <b>Pegar</b> (Ctrl+V, donde está el mouse),
<b>Duplicar</b> (Ctrl+D) y <b>Eliminar</b> funcionan con él como en Editar objetos (vea Copiar, cortar y pegar),
también desde el menú contextual. Ctrl+clic agrega texto a la selección, un recuadro arrastrado desde un espacio vacío
selecciona el texto que queda dentro, y Escape o un clic en un espacio vacío la quita (sin nada seleccionado, un clic allí escribe
texto nuevo, arriba). Un <b>doble clic</b> abre el
texto para escribir en él (vea más abajo); clic con el botón derecho &gt; <b>Editar texto</b> hace lo mismo.</p>
<h3 id="edittext-2">Editar el texto que agregó</h3>
<p>Con la herramienta Editar texto, haga doble clic en cualquier línea del texto que
agregó (o que pegó con Editar objetos): se abre entero, en un cuadro del ancho al que se ajustan sus palabras
(tan ancho como sus líneas cuando no se ajustaban), con sus saltos de línea (Shift+Enter) y cada palabra con su
propio estilo, el cursor en la palabra en la que hizo clic. Presione Enter y se vuelve a escribir como un solo bloque
desde donde empezaba, ajustado al mismo ancho: editarlo una y otra vez, guardar y volver a abrir el archivo no lo
mueven. Arrastre un controlador lateral para cambiar el ancho, o el contorno para moverlo. Alt+doble clic sigue editando
una línea. El texto agregado con KanzonasPDF 1.9 o anterior, o con otros programas, se edita como antes (un párrafo
o una línea). Movido con Editar objetos, sigue siendo un solo bloque; una censura aplicada sobre algunas de sus
palabras convierte el resto en texto normal de la página.</p>
<h3 id="edittext-3">Cambiar la fuente o el tamaño de una línea</h3>
<p>Con la herramienta Editar texto, haga doble clic en la línea: Propiedades
muestra el estilo del texto donde está el cursor (o haga un solo clic, y Propiedades lo cambia todo). Cambie allí el <b>Tamaño de fuente</b>, la <b>Negrita</b> o la
<b>Cursiva</b> y se aplica a las palabras seleccionadas en el cuadro (siguen seleccionadas), o a todo su texto
cuando no hay nada seleccionado; presione Enter, cambiando el texto o no. Una fuente elegida allí se aplica a toda
la línea. La elección se aplica solo a esa línea: la siguiente línea que
abra vuelve a conservar su propia fuente y su propio tamaño (Mantener la fuente de la línea / Mantener el tamaño de la línea). (Elegidos
antes de abrir una línea, una fuente o un tamaño son los de Texto nuevo, para el texto que agregue.)</p>
<h3 id="edittext-4">Eliminar texto</h3>
<p>Con la herramienta Editar texto, haga clic en el texto y presione Supr (o clic con el botón derecho &gt; <b>Eliminar</b>), o
selecciónelo con la herramienta Editar objetos y presione Supr (vea más arriba). Desaparece todo el párrafo, todas
las líneas que agregó de una vez; las imágenes y las líneas que tiene debajo se quedan. Ctrl+Z lo recupera.</p>
<h3 id="edittext-5">Editar un párrafo</h3>
<p>Con la herramienta Editar texto (Ctrl+E), el contorno discontinuo bajo el
puntero muestra lo que edita un doble clic: un párrafo entero o una línea (mantenga presionada Alt para una línea).
Haga doble clic en cualquier lugar de un párrafo: el párrafo entero se abre en un cuadro de su ancho con el cursor en la palabra en la que hizo clic, y a medida que
escribe, las palabras se reajustan, como en Word. Presione Enter y el párrafo se vuelve a escribir con su fuente, su tamaño,
su color y su interlineado, y conserva su alineación (izquierda, derecha, centrada o justificada) y una
primera línea con sangría o con sangría francesa (la de un párrafo numerado). Una palabra dividida con un guion al final de una línea se vuelve a unir cuando el diccionario
conoce la palabra entera (spe-/cification); una palabra compuesta con guion (self-/consolidating) conserva su
guion. El número o la viñeta de un elemento de lista se queda donde está y su texto se vuelve a escribir.
Shift+Enter empieza un párrafo nuevo. Arrastre un controlador lateral para hacerlo más ancho o más estrecho, o el
contorno para moverlo (los vínculos que tiene encima se mueven con él; los resaltados y subrayados dibujados en la página se quedan
donde estaban, ya que las palabras se han movido dentro del párrafo). Un párrafo que se alarga crece
hacia abajo; no empuja hacia abajo lo que tiene debajo, así que si ahora se superpone a otro texto o pasa del
borde inferior de la página, la barra de estado lo indica (Ctrl+Z lo deshace). Cada palabra conserva su propio estilo
durante la edición y el reajuste: su fuente, su tamaño, la negrita, la cursiva, el color, el subrayado y el
tachado. El cuadro los muestra como en la página.</p>
<h3 id="edittext-6">Negrita, cursiva, subrayado y color para palabras sueltas</h3>
<p>Mientras edita (un párrafo, una
línea, o texto nuevo), seleccione palabras y use los botones sobre el cuadro:
<b>Negrita</b> (Ctrl+B), <b>Cursiva</b> (Ctrl+I), <b>Subrayado</b> (Ctrl+U),
<b>Tachado</b>, <b>Color del texto</b>, <b>Fondo del texto</b> (ab: las palabras resaltadas en la propia
página, vea <a href="#kinds">Marca o contenido de la página</a>), y <b>Texto más grande</b> (Ctrl+]) / <b>Texto más
pequeño</b> (Ctrl+[), de un punto en un punto (una línea con palabras más grandes baja lo que
necesitan, para que no se monten sobre la de arriba). Presione de nuevo un botón para quitar el estilo; un estilo que tienen todas las
palabras seleccionadas se ve presionado. Sin nada seleccionado, el botón fija el estilo de lo que escriba a
continuación. La <b>Negrita</b>, la <b>Cursiva</b>, el <b>Subrayado</b>, el <b>Tachado</b>, el <b>Tamaño de
fuente</b>, el <b>Color del texto</b> y el <b>Fondo del texto</b> (y, para el texto nuevo, la <b>Fuente</b>) de Propiedades hacen lo mismo mientras el cuadro está abierto: cambian las palabras seleccionadas, que
siguen seleccionadas, o todo el texto del cuadro cuando no hay nada seleccionado, y Propiedades muestra el estilo de
las palabras seleccionadas. No cambian los ajustes propios de la herramienta para el texto siguiente. El texto escrito junto a una palabra toma
el estilo de esa palabra; el texto escrito en un cuadro vacío toma el estilo principal del párrafo.
<br>La negrita y la cursiva conservan la fuente de la línea. Se usa la negrita o la cursiva real de la misma familia
cuando está incrustada en el PDF o instalada en esta computadora (Arial Bold para Arial, Times New Roman Italic
para Times New Roman...); cuando ninguno la tiene, la misma fuente se dibuja más gruesa (negrita) o
inclinada (cursiva), como hace Word con una fuente sin negrita ni cursiva. Solo los caracteres que la fuente
no puede escribir de ningún modo pasan a otra fuente, palabra por palabra. Quitar la negrita a una palabra escrita en una
fuente negrita requiere el estilo normal de esa fuente (incrustado o instalado); sin él la palabra sigue
en negrita.
<br>Los subrayados y las líneas de tachado se dibujan en la página en el color de las palabras, una línea
por cada línea de texto, y se mueven y se reajustan con sus palabras cuando se vuelve a editar el párrafo. Una
línea fina dibujada justo debajo (o a través) de una serie de palabras y tan larga como ellas, como escribe los subrayados
la exportación a PDF de Word, se lee como su subrayado; una línea más larga, el borde de una tabla o
la raya de un cuadro de rótulo se quedan donde están.</p>
<h3 id="edittext-7">Qué cuenta como párrafo</h3>
<p>Líneas de un mismo tamaño, una debajo de otra con un interlineado
uniforme, alineadas por un lado (o centradas), que se ajustan como texto continuo. Termina en su
última línea corta, de modo que los pasos numerados y los párrafos sin espacio entre ellos son cada uno
independientes; una línea que empieza con un número o una viñeta ("2.", "(b)", "1.Turn", una viñeta con símbolo)
empieza uno nuevo. Todo lo demás se
edita línea por línea: las líneas sueltas; los rótulos de dibujos, los cuadros de rótulo y el texto de las cotas; las celdas de tablas
y cuadros; una columna junto a otra columna; un título (su tamaño es distinto del texto
que tiene debajo); los elementos de lista, cada uno por separado (también una lista de elementos de una línea cuyas viñetas están
dibujadas, donde cada línea es una oración independiente); el texto escaneado y el texto de lado, y las páginas
giradas.</p>
<h3 id="edittext-8">Editar una línea</h3>
<p>Haga <b>Alt+doble clic</b> en una línea para editar solo esa línea, incluso dentro de un
párrafo. <b>Presione sobre el texto y arrastre</b> para moverlo (su párrafo, como lo selecciona un clic; su texto y su fuente se quedan como están,
también el estilo y el subrayado de cada palabra).
Al editar una línea, el cursor va donde
hizo clic, y la línea recibe un contorno discontinuo con controladores, como un objeto seleccionado. Escriba el
cambio; arrastre el contorno para mover el texto, o arrastre un controlador para cambiar el ancho al que se ajusta
el texto (las letras conservan su tamaño). Presione Enter (o haga clic en otro lugar)
para terminar, Shift+Enter para empezar una línea nueva, Esc para cancelar. Guardar, cerrar el documento,
Deshacer o un cambio de página también terminan una edición en curso, así que el texto escrito nunca se pierde.
El texto de lado (girado en la página, o en una página girada) se abre en un cuadro vertical sobre el
centro de la línea para que sea fácil escribir, con el cursor donde hizo clic a lo largo de la línea; el texto
sigue girado en la página cuando termina.</p>
<ul>
<li>Los resaltados, subrayados, tachados, comentarios y notas adhesivas de esa línea se mueven con ella.</li>
<li>Las palabras que la página dibuja invisibles (las palabras de una capa de OCR en una línea, una palabra
oculta) siguen invisibles cuando su línea o su párrafo se edita, se arrastra, se cambia con Reemplazar texto o
se mueve con un dibujo; el cuadro las muestra tenues. Las palabras semitransparentes conservan su opacidad.</li>
<li>Se usa la fuente original cuando está incrustada o instalada y tiene todos los caracteres que
escribió; si no, la fuente estándar más parecida o, para los caracteres que estas no pueden escribir (griego como
&Omega; &Delta;, símbolos, chino y otras escrituras), una fuente Unicode integrada. Solo se guardan las letras
que se usan, así que los archivos siguen siendo pequeños. La barra de estado le indica qué fuente se usó. Si ninguna
fuente tiene un símbolo que escribió o que venía del PDF (un signo menos, un signo de diámetro, un
espacio estrecho invisible...), se prueba una fuente instalada más amplia como Segoe UI, y luego se usa un carácter parecido
(- para el signo menos, &Oslash; para el signo de diámetro, un espacio normal para uno
invisible). Las casillas y viñetas de un documento de Word en Wingdings siguen siendo lo que son: se escriben en
Wingdings si está instalada, o como el mismo símbolo en otra fuente (&#10065; para su casilla), nunca como la letra
con que Word las guarda (una "q"). Los caracteres que no se pueden escribir de ninguna manera, como los emojis, se indican en un mensaje, y
no se cambia nada. Una línea de una
página que todavía tiene marcas de censura sin aplicar no se puede editar hasta que las aplique o las quite.</li>
</ul>
<h3 id="edittext-12">Árabe, persa, urdu y hebreo</h3>
<p>(texto que se escribe de derecha a izquierda) se editan,
mueven y añaden como cualquier otro texto: las letras se unen como las une el idioma, y cada
párrafo toma su dirección de su primera letra que la tiene. Un párrafo en persa se lee de derecha a
izquierda y se alinea a la derecha; uno en inglés con algunas palabras en árabe se lee de izquierda
a derecha, con las palabras árabes en su propio orden. Para cambiar la dirección de un párrafo, haga
clic derecho en él mientras edita y marque o desmarque <b>De derecha a izquierda</b> (el menú lo
muestra solo para texto con esas letras). Ese texto se copia y Buscar lo encuentra tal como lo escribió.</p>
<h3 id="edittext-13">Páginas escaneadas</h3>
<p class="where">una imagen del papel con texto reconocido encima, del OCR de su
escáner o de Reconocer texto</p>
<p>Editar texto, Buscar y reemplazar y mover una línea también cambian la
imagen. Las palabras antiguas se cubren con el color del papel, y el texto nuevo se escribe
de modo que coincida con el escaneo: KanzonasPDF dibuja las palabras antiguas en cada fuente estándar y en las fuentes
instaladas habituales (Arial, Calibri, Times New Roman, Courier New y otras), normal, negrita y
cursiva, las compara con las letras escaneadas y usa la más parecida, con el tamaño y sobre
la línea base que encajan, en el color de tinta del escaneo (gris, azul...). El editor se abre con esa fuente
y ese tamaño, y la barra de estado indica con qué se igualó ("Se igualó el escaneo: Helvetica Bold,
11 pt"). Una fuente o un tamaño elegidos en Propiedades siguen teniendo prioridad. Las líneas de formulario bajo el texto y
el texto de las líneas de arriba y de abajo se quedan como están, y una casilla de verificación con la que empieza el texto del escaneo
se queda en la imagen mientras el texto nuevo siga empezando con ella. El
tipo de letra escaneado no se puede identificar a partir de una imagen, así que el resultado es la fuente disponible más parecida;
si el texto reconocido no coincide con las letras (el OCR las leyó mal), se usa Helvetica con
el tamaño de las letras, y la barra de estado lo indica. La línea nueva es texto real: la búsqueda, la copia y Editar
texto funcionan con ella, y editarla de nuevo conserva su fuente.</p>


<h2 id="measure">Medir</h2>
<ul>
<li>Primero defina la escala del dibujo: Medir &gt; <b>Establecer escala</b> (escalas predefinidas como 1/4" = 1'-0",
1:100), o <b>Calibrar cinta métrica</b> (Calibrar en la cinta): arrastre a lo largo de una dimensión conocida y escriba su longitud
real. KanzonasPDF lee las notas de escala escritas en el plano (SCALE: 1/4" = 1'-0", 1" = 20',
1:50, NTS, en el cuadro de rótulo o debajo de los títulos de los detalles): Establecer escala las ofrece como <b>Escala
escrita en el plano</b>, que queda elegida automáticamente cuando el cuadro de rótulo tiene una, y la barra de estado
menciona lo que dice el plano mientras no haya ninguna escala definida. La escala de una página va con ella:
las copias hechas con Duplicar páginas, Copiar páginas y Pegar, Extraer páginas, Insertar páginas desde archivo y
Combinar archivos la conservan.</li>
<li>La escala de la página actual está siempre a la vista: en letra grande debajo de "Establecer escala" en el
grupo <b>Escala de la página</b> de la pestaña Medir (1/4" = 1'-0", 1:100...) y en negrita a la derecha de la barra de estado. Una página
sin escala muestra ahí <b>Sin escala</b> en rojo, y sus medidas están en tamaño de papel
(pulgadas sobre el plano). Haga clic en cualquiera de las dos para abrir Establecer escala; ambas siguen la página en la que está y
cambian en cuanto se establece, se calibra o se deshace una escala. La primera medición en una página sin
escala (una vez por página) también muestra un aviso encima de la página que lo indica, con un botón
<b>Establecer escala...</b>; desaparece cuando la página recibe una escala, o con su botón de cerrar. Conteo y Ángulo
no dependen de la escala y no muestran el aviso.</li>
</ul>
<h3 id="measure-2">Mostrar barra de escala</h3>
<p class="where">menú Ver, menú Medir, el pequeño icono junto a "Establecer escala" en el
grupo Escala de la página de la pestaña Medir, y
Preferencias &gt; Páginas y visualización</p>
<p>Dibuja una escala gráfica en la esquina inferior izquierda de cada página
que tiene escala: segmentos alternos negros y blancos con números redondos en las unidades del dibujo
(0 5' 10' 15' 20' para pies y pulgadas, 0 1 2 3 4 m para metros; los milímetros pasan a
metros en tramos largos). Elige una longitud adecuada al zoom, así que mantiene un tamaño útil al
acercar y alejar, y está sobre un fondo propio para que se lea en dibujos claros y oscuros
(oscuro en el modo nocturno). Es solo en pantalla: nunca se imprime, se exporta ni se guarda en el
archivo. Su elección se recuerda.</p>
<h3 id="measure-3">Leer escalas de los cuadros de rótulo</h3>
<p class="where">menú Medir, pestaña Medir</p>
<p>Para todo un juego de una vez,
cada página recibe la escala que indica su propio cuadro de rótulo; las páginas marcadas como sin escala o sin
nota se dejan como están y se enumeran. Confíe, pero compruebe: un plano impreso a tamaño reducido (un
24x36 en papel de 11x17) sigue indicando su escala original, y nada en la página lo advierte. Mida
una dimensión conocida después de leer las escalas, y use Calibrar cinta métrica si no coincide.</p>
<h3 id="measure-4">Longitud</h3>
<p>(Shift+M), <b>Longitud de polilínea</b>, <b>Área</b> con perímetro (Shift+A) y
<b>Conteo</b> (Shift+C, con grupos con nombre, más abajo). Los valores se actualizan cuando edita la marca
o cambia la escala.</p>
<h3 id="measure-5">Área de muro desde una longitud</h3>
<p>Longitud y Longitud de polilínea tienen una <b>Altura</b> en
Propiedades, en la unidad de la escala de la página (pies cuando la escala está en pies y pulgadas), "ninguno" al
principio. Con una altura, la medición muestra también el área del muro (longitud &times; altura: "Área de muro
120.00 sq ft"), para paneles de yeso, pintura, aislamiento o mampostería, y el Resumen de mediciones y la medición
en Excel la muestran como un <b>Área de muro</b> propia junto a la longitud. Defínala antes de dibujar para las
siguientes longitudes, o seleccione una longitud y cámbiela allí.</p>
<h3 id="measure-6">Bajadas y subidas en recorridos</h3>
<p>Para tubo, cable y tubería, una Longitud de polilínea puede contar
los tramos verticales que el plano no muestra. Selecciónela, haga clic derecho cerca de uno de sus puntos &gt;
<b>Agregar bajada o subida...</b> y escriba la longitud vertical (12'-6", o un número en la unidad de la página).
Cada una se nombra en su punto ("Bajada 10.00 ft"), la medición muestra su total con ellas ("27.00 ft, incluidas
2 bajadas, 12.00 ft"), y el Resumen de mediciones, la medición en Excel y las leyendas cuentan el total. Haga clic
derecho de nuevo cerca del punto para <b>Cambiar esta bajada...</b> o <b>Quitar esta bajada</b>. Se quedan en sus
puntos cuando el recorrido se mueve, se copia o se gira, y Establecer como predeterminado no las pasa a las
siguientes Longitudes de polilínea.</p>
<h3 id="measure-7">Conteo</h3>
<p class="shortcut">Shift+C</p>
<p>Haga clic en cada elemento; cada clic pone un marcador con el siguiente número
de su grupo. Prepárelo en Propiedades antes de hacer clic, con la herramienta Conteo elegida:
<b>Grupo</b> (elija uno de los grupos del documento o escriba un nombre, como Detectores de humo: los
marcadores de un grupo se numeran juntos y se suman juntos en el Resumen de mediciones y en las leyendas),
<b>Nuevo conteo</b> (el siguiente grupo, Conteo 2 en adelante, cuyo primer marcador es el 1, en un color que
ningún grupo del documento tiene todavía; cámbielo si quiere),
<b>Mantener los números en orden</b> (activado salvo que lo desactive: al eliminar un marcador, o al pasarlo
a otro grupo, los demás de su grupo se numeran de nuevo 1, 2, 3..., en todas las páginas, en un solo paso
de deshacer; desactivado, el hueco queda y el siguiente marcador toma el número siguiente al más alto) y
<b>Capa</b> (la capa en la que van los marcadores: Según la pestaña Capas, Sin capa, una de las capas del
documento o Nueva capa...). Al elegir un grupo que el documento ya tiene, los siguientes marcadores toman la capa,
el color, el tamaño del texto y la opacidad de sus marcadores, así que una lista a la que vuelve se ve igual.
Propiedades muestra también el grupo y el número del siguiente marcador y, cuando los números del grupo tienen
huecos o repetidos (un marcador eliminado con Mantener los números en orden desactivado o en otro visor de PDF, un
número escrito dos veces, un archivo anterior a la 1.15.9), dice cuáles ("Números de Conteo 1 que faltan: 4, 9;
repetidos: 3"), con <b>Renumerar</b> al lado para numerar el grupo de nuevo 1, 2, 3... (Ctrl+Z lo deshace). Los
marcadores que pone no quedan
seleccionados, así que Propiedades sigue mostrando todo esto mientras hace clic. Para cambiar uno, haga
clic en él con Seleccionar: su Grupo (toma el siguiente número del grupo nuevo), <b>Número</b> (con Mantener
los números en orden activado, los demás de su grupo suben o bajan para hacerle lugar), Capa, color y
tamaño. Clic derecho en un marcador &gt; <b>Renumerar el grupo</b> numera su grupo de nuevo 1, 2, 3...
sin huecos. Un marcador de Conteo copiado con Duplicar (Ctrl+D) o con copiar y pegar toma el siguiente
número de su grupo, y también los marcadores de las páginas copiadas con Duplicar páginas, o con Copiar
páginas y Pegar páginas después de las seleccionadas (las páginas cortadas con Cortar páginas y pegadas de
nuevo conservan sus números, igual que las páginas de otro documento cuyos grupos este no tiene). Un marcador seleccionado muestra un recuadro discontinuo alrededor de él y de su número
(trazos azules sobre blanco, para que se vea también sobre un marcador azul).</p>
<h3 id="measure-8">Buscar similares</h3>
<p>(pestaña Medir, grupo "Más", y el menú Medir), como VisualSearch de Bluebeam:
cuenta un símbolo por usted. Elija Buscar similares y arrastre un cuadro ajustado alrededor de un símbolo (una
luminaria, un enchufe, un rociador). Elija dónde buscar (<b>Esta página</b> o <b>Todas las páginas</b>), el grupo
de Conteo en que <b>Contar como</b> (se ofrece uno nuevo, o elija uno del documento), la <b>Sensibilidad</b> (80% al
principio; menos encuentra más, y más que no son iguales) y si buscarlo <b>También girado</b> en cuartos de vuelta, y
luego <b>Buscar</b>. KanzonasPDF mira cada página tal como se dibuja, sin sus marcas, una página a la vez (una
ventana muestra cuánto lleva, y <b>Detener</b> lo detiene: entonces no se pone nada), y pone un marcador de Conteo
en cada coincidencia, numerado desde el número más alto del grupo, como un solo paso. <b>Revíselos antes de
quedárselos</b>: borre los que no sean el símbolo, o presione Ctrl+Z para quitarlos todos. Un símbolo en que el
grupo ya tiene un marcador no se cuenta dos veces, así que puede buscar de nuevo con otra sensibilidad. Funciona
también con planos escaneados; un cuadro sin nada no encuentra nada. Compara imágenes, así que un símbolo dibujado
a otro tamaño no se encuentra.</p>
<h3 id="measure-9">Cota</h3>
<p>(Shift+D; pestaña Medir, grupo "Más", el menú Medir y el botón Medir de la pestaña CAD),
como la Cota de Bluebeam y la cota alineada de AutoCAD: haga clic en los dos puntos que va a medir, luego
mueva el puntero y haga clic donde va la línea de cota (en el modo del mouse Estándar también puede
arrastrar del primer punto al segundo y luego hacer clic). Dibuja dos líneas de extensión desde los
puntos, una línea de cota con puntas de flecha entre ellas y la longitud sobre la línea, en la escala y la
unidad de la página, igual que mide Longitud; el texto se lee derecho también en páginas giradas. Escape
cancela. Arrastre sus pinzamientos para cambiarla: los dos puntos medidos (se vuelve a medir) o el
pinzamiento en el medio de la línea de cota (más cerca o más lejos de los puntos). El color y el ancho de
línea, la <b>Punta de flecha</b> (cerrada, abierta, barra oblicua, punto o ninguno) y el tamaño del texto
están en Propiedades. Es una línea de cota PDF estándar, así que otros visores de PDF también la
muestran.</p>
<ul>
<li>Más mediciones (pestaña Medir, grupo "Más", y menú Medir):
<b>Ángulo</b>: haga clic en un extremo, en el vértice y luego en el otro extremo; muestra el ángulo en grados.
<b>Radio</b>: arrastre desde el centro de un círculo hasta su borde; dibuja el círculo y muestra el
radio (R) y el diámetro (&Oslash;).
<b>Perímetro</b>: haga clic en las esquinas, haga doble clic o presione Enter; muestra la distancia alrededor.
<b>Volumen</b>: haga clic en las esquinas del área, haga doble clic o presione Enter; muestra el área
&times; la profundidad. Defina la <b>Profundidad</b> en el panel de propiedades, en la unidad de la escala de la página (pies
cuando la escala está en pies y pulgadas); cambiarla actualiza la medición seleccionada.</li>
</ul>
<h3 id="measure-11">Recorte</h3>
<p class="where">pestaña Medir, grupo "Más", y el menú Medir</p>
<p>Quita una abertura de un Área o un
Volumen, como el hueco de una escalera de un piso, ventanas y puertas de un muro o una columna de una losa.
Seleccione el Área o el Volumen (o haga clic derecho en él &gt; <b>Agregar recorte</b>), elija Recorte, haga clic
en las esquinas de la abertura y haga doble clic o presione Enter; dibuje los que necesite, y cada uno va a esa
medición. Sin nada seleccionado, un recorte va al Área o Volumen en que se dibuja. La medición muestra entonces su
área <b>neta</b> (o volumen neto), con una línea que dice qué se quitó de qué ("2 recortes de 1,200 sq ft"), y el
Resumen de mediciones y las leyendas suman los valores netos. Los recortes dibujados unos sobre otros o fuera del
borde de la medición se quitan una sola vez, y solo donde la cubren. Un contorno que se cruza a sí mismo (una esquina
arrastrada sobre otro lado) mide todo lo que rellena. Un recorte es parte de su medición: se mueve,
se copia, se voltea, se deshace y se guarda con ella, y el relleno de la medición lo deja vacío. Para devolverlo,
haga clic derecho dentro de él &gt; <b>Quitar este recorte</b>, o <b>Quitar todos los recortes</b>. Otros visores
de PDF muestran la medición con sus aberturas y su valor neto en su comentario (uno que vuelve a dibujar las marcas
desde cero la muestra sin ellas).</p>
<h3 id="measure-12">Resumen de mediciones</h3>
<p>(pestaña Medir, menú Medir) suma todo: cada tipo de medición y cada
grupo de Recuento, con las páginas en que está, cuántas hay y el total (las áreas y los volúmenes netos de sus
recortes). <b>Exportar CSV...</b> guarda esa tabla. <b>Exportar Excel...</b> guarda toda la medición como un
libro de Excel (.xlsx), el comienzo de un presupuesto de cantidades, con cuatro hojas: <b>Resumen</b> (la misma
tabla); <b>Por plano</b> (cada página, nombrada por su etiqueta de página si la tiene, con sus mediciones por tipo
y grupo de Recuento, sus cantidades y unidades, y un subtotal de cada unidad); <b>Por espacio</b> (lo mismo para
cada Espacio, en todos los planos, y lo que no está en ningún espacio); y <b>Elementos</b> (cada medición en su
propia fila: plano, espacio, tipo, grupo, asunto, cantidad y unidad, con filtros, para una tabla dinámica o su
propio presupuesto). Los subtotales son fórmulas, así que una cantidad que cambie en Excel los cambia. Los nombres
del PDF (espacios, grupos, asuntos) se escriben como texto, nunca como fórmulas.</p>
<h3 id="measure-13">Una cantidad por conteo, y desperdicio</h3>
<p>Con la herramienta Conteo elegida (o un marcador
seleccionado), <b>Cantidades y desperdicio...</b> en Propiedades define lo que representa cada elemento contado
de su grupo: una lista de artículos, cada uno con su cantidad por conteo y su unidad (cada aparato = 2 Caja ud + 1
Latiguillo ud), y un porcentaje de <b>Desperdicio / extra</b> para el grupo. Las Longitudes, Longitudes de
polilínea, Áreas, Perímetros y Volúmenes tienen su propio <b>Desperdicio / extra</b> en Propiedades. El Resumen
de mediciones y la medición en Excel muestran entonces los conteos, una fila por artículo con su cantidad
resultante (8 Caja ud para 4 aparatos) y una columna <b>Con desperdicio</b> con el desperdicio sumado. La
configuración de un grupo se guarda en el PDF, y Ctrl+Z deshace un cambio en ella.</p>
<h3 id="measure-14">Pendiente para áreas de cubierta</h3>
<p>Un Área tiene una <b>Pendiente</b> en Propiedades: escriba la
pendiente de una cubierta como subida a recorrido (6:12, 6/12) o en grados (30&deg;) y presione Enter. El área que
muestra, suma y exporta es entonces el área inclinada, calculada a partir de su área en planta (neta de sus
recortes): la etiqueta dice ambas ("Inclinada 1,341.64 sq ft", "En planta 1,200.00 sq ft a 6:12"). Déjela vacía para
un área plana.</p>
<h3 id="measure-15">Espacio</h3>
<p>(pestaña Medir, grupo "Más", el menú Medir y el botón Medir de la pestaña
CAD), como los Espacios de Bluebeam: un área con nombre de un plano (una habitación, una zona,
un nivel). Haga clic en cada esquina, doble clic o pulse Enter, y escriba su nombre (se ofrece
Espacio 1, Espacio 2...). Es un polígono azul transparente con su nombre escrito dentro en
pantalla; el color, el contorno y la transparencia están en Propiedades, y sus pinzamientos
mueven sus esquinas como los de un polígono. Haga clic en su contorno para seleccionarlo: al
pulsar dentro se dibuja o se selecciona lo que hay en la habitación. Para cambiarle el nombre,
clic derecho en él &gt;
<b>Cambiar el nombre del espacio...</b>. Cada marca cuyo centro está dentro de un espacio está
en ese espacio (en el más pequeño donde se superponen): la lista de marcas lo muestra en su
columna <b>Espacio</b> y, cuando el documento tiene espacios, tiene una lista para mostrar las
marcas de un espacio (con Tipo en Conteo, su conteo aparece arriba, como "12 de 40"). Mueva
una marca hacia dentro o fuera y su espacio la sigue. Otros programas de PDF muestran un
espacio como un polígono con su nombre como comentario.</p>


<h2 id="pages">Páginas</h2>
<h3 id="pages-0">Girar página a la izquierda / Girar página a la derecha</h3>
<p>Ctrl+Shift+Minus / Ctrl+Shift+Plus.</p>
<h3 id="pages-1">Recortar páginas</h3>
<p class="where">menú Páginas, pestaña Páginas, menú Herramientas</p>
<p>Arrastre un cuadro alrededor de lo que desea conservar (se ajusta como las formas: con
<b>Ajustar a la página</b> activado, a las esquinas y bordes de la página) y luego
elija <b>Esta página</b> o <b>Todas las páginas</b> (en las demás páginas, el mismo cuadro se mide desde su
esquina superior izquierda). Solo cambia la zona visible; no se elimina nada, así que <b>Quitar recorte...</b>
(menú Páginas, pestaña Páginas) vuelve a mostrar la página entera, en esta página o en todas. Ctrl+Z deshace
cualquiera de los dos. Las marcas se quedan donde están en la página, también al editarlas después.</p>
<h3 id="pages-2">Agregar espacio alrededor de la página...</h3>
<p class="where">menú Páginas, pestaña Páginas</p>
<p>Agranda la página por los lados
que elija, tal como se muestra: escriba cuánto agregar a la <b>Izquierda</b>, <b>Arriba</b>, a la <b>Derecha</b> y
<b>Abajo</b> (en pulgadas, milímetros o puntos) y elija las páginas (la actual, todas o una lista como 1-3, 5). El
dibujo, las marcas, los vínculos y los campos de formulario se quedan exactamente donde están en la página; el espacio
nuevo es página en blanco. Es página real: lo que ponga ahí (comentarios, u otros planos pegados con Capturar área para
formar un solo plano combinado) se ve en cualquier programa de PDF y se imprime. Ctrl+Z lo deshace; <b>Recortar
páginas</b> vuelve a quitar el espacio. Una página puede medir como máximo 200 pulgadas por lado (el límite de PDF).</p>
<h3 id="pages-3">Tamaño de la lista de páginas</h3>
<p>Arrastre el borde del panel Páginas para hacerlo más ancho o más estrecho: las
miniaturas crecen y se reducen con él, dibujadas nítidas en su nuevo tamaño (hasta 600 píxeles de ancho; tan estrechas como quiera, cuando el botón de bloqueo indica solo Bloqueado / Desbloqueado). Las pestañas que no caben
se desplazan lateralmente.</p>
<h3 id="pages-4">Bloqueo del orden de las páginas</h3>
<p>El botón de bloqueo encima de las miniaturas (bloqueado de forma predeterminada) protege
el orden de las páginas: mientras está bloqueado, nada mueve, agrega ni quita páginas, ya sea arrastrando,
con el menú Páginas, con la cinta o con un método abreviado (Mover página hacia arriba / hacia abajo, Eliminar páginas, Insertar páginas, Insertar
página en blanco, Cortar, Pegar y Duplicar páginas). Usar uno de ellos pregunta si desea desbloquear primero.
Copiar páginas, girar y extraer funcionan mientras está bloqueado.</p>
<h3 id="pages-5">Reordenar</h3>
<p>Desbloquee la lista de páginas y arrastre las miniaturas (varias páginas seleccionadas se mueven
juntas, y Ctrl+Z deshace todo el arrastre). Para llevar una página a un lugar que no se ve, manténgala
cerca de la parte de arriba o de abajo de la lista, o justo por encima o por debajo de ella: la lista se
desplaza, más rápido cuanto más lejos vaya. O use Mover página hacia arriba / Mover página hacia abajo
(Ctrl+Shift+Up / Down; en la pestaña Páginas, en la flecha del grupo Ordenar).</p>
<h3 id="pages-6">Combinar archivos</h3>
<p class="where">Archivo &gt; Combinar archivos..., o pestaña Páginas &gt; Combinar</p>
<p>Crea un
PDF nuevo a partir de varios. Agregue los PDF (Agregar archivos…, o suéltelos en la lista desde el Explorador); el
documento abierto ya está en la lista. Arrástrelos, o use Subir / Bajar / Ordenar por nombre, para
definir el orden, de arriba abajo. Con "Agregar un marcador para cada archivo" marcado, cada archivo recibe un
marcador con su nombre y conserva sus propios marcadores debajo (cada uno sigue llevando a su lugar de la
página, con su propio estilo). Haga clic en Combinar…, elija un nombre,
y el PDF combinado se abre. Los archivos protegidos con contraseña piden su contraseña. Los archivos originales
no se modifican, y el PDF nuevo no puede reemplazar a ninguno de ellos.</p>
<ul>
<li>Combinar archivos también acepta imágenes (JPG, PNG, TIFF, BMP, GIF, WebP): cada una se convierte en una página.
<b>Crear PDF desde imágenes...</b> (menú Archivo, pestaña Páginas &gt; grupo Crear) empieza con imágenes: elíjalas, póngalas
en orden y haga clic en Crear…. Con "Poner cada imagen en una página Carta" marcado (el valor
predeterminado), cada imagen se ajusta en una página Carta girada según convenga (horizontal para las imágenes
anchas); desmárquelo para que cada página tenga el tamaño propio de la imagen. Las fotos del teléfono salen derechas,
las fotos JPEG no se vuelven a comprimir (sin pérdida de calidad), y cada página de un escaneo TIFF de varias páginas
se convierte en una página. Marque "Hacer las imágenes buscables (reconocer texto, OCR)" (aquí y en Combinar
archivos) para imágenes de texto, como escaneos y fotos de documentos hechas con el teléfono: al abrirse el PDF,
se reconoce el texto de las páginas hechas a partir de imágenes, como hace Reconocer texto (OCR), y el PDF se
guarda con él, así que sus palabras se pueden buscar y seleccionar (las páginas de PDF que se agregan quedan como
están). La elección se recuerda.</li>
</ul>
<h3 id="pages-8">Insertar páginas desde archivo</h3>
<p>(menú Páginas, pestaña Páginas) inserta archivos PDF e imágenes (JPG, PNG,
TIFF, BMP, GIF, WebP; elija varios a la vez), en el orden elegido, después de la página actual, al
final o al principio, como un solo paso de deshacer. Cada imagen se convierte en una página del tamaño de la página
anterior, girada según convenga a la imagen. Sin nada abierto, crea con ellos un PDF nuevo, sin
guardar.</p>
<h3 id="pages-9">Reemplazar páginas</h3>
<p>(menú Páginas; pestaña Páginas, en la flecha junto a Extraer) pone una
nueva revisión de los planos en lugar de los anteriores y conserva todo lo que se les agregó (Reemplazar páginas de
Acrobat, la sustitución de hojas de Bluebeam). Elija el PDF de la nueva revisión y luego indique las páginas por
número (las páginas 3-5 de este documento reemplazadas por las páginas 1-3 del archivo nuevo, emparejadas en orden) o
elija <b>Emparejar planos por número de plano</b>: los números de plano se leen en los cuadros de rótulo de
ambos archivos (como los lee Vincular referencias a planos) y cada página de este documento se empareja con la página del
archivo nuevo que tiene el mismo número. Revise la lista antes de hacer clic en Reemplazar: corrija un emparejamiento
escribiendo la página del archivo nuevo en "Reemplazada por la página", o déjela vacía para dejar esa página como está.
Las páginas sin pareja se dejan como están, y los planos del archivo nuevo que no corresponden a ninguna página se
enumeran debajo de la lista, para que lo sepa. Solo cambia el dibujo de la página (su contenido, sus cuadros de página
y su rotación): la página misma se queda, así que sus marcas, vínculos, campos de formulario, escala y marcadores se
quedan, y los marcadores y vínculos de otras páginas siguen llevando a ella. Cuando una página nueva tiene otro
tamaño, elija si las marcas se <b>escalan a la página nueva</b> (con su texto y sus grosores de línea; estiradas si sus proporciones difieren; una escala
pareja ajusta también la escala de medición de la página y su nombre: 1/4" = 1'-0" pasa a 1/2" = 1'-0" en
una hoja del doble de tamaño) o se <b>mantienen en el mismo lugar</b>, medido desde la
esquina superior izquierda. Las mediciones se vuelven a medir cuando cambia lo que miden (la página nueva trae
su propia escala, o las marcas se estiraron o escalaron en una página sin escala). Un marcador a un lugar de la
página lleva al mismo lugar del dibujo nuevo, como se colocan las marcas. Una página de tabla de contenido que
se reemplaza es desde entonces una página común. Los subrayados y el texto de los vínculos hechos con KanzonasPDF se vuelven a dibujar en
el dibujo nuevo; un vínculo sobre palabras que no están en el mismo lugar en el dibujo nuevo (una referencia a un
plano que se movió) se queda donde estaba y se informa, para que pueda revisarlo. Los encabezados, pies de página,
marcas de agua, fondos y ediciones de texto escritos en el dibujo anterior se van con él. Las capas de los dibujos
nuevos se suman a las capas del documento (pestaña Capas), activadas o desactivadas como en el archivo nuevo. Las
marcas de las páginas del
archivo nuevo no se traen, y el archivo nuevo no se modifica. Ctrl+Z deshace todo el reemplazo en un solo paso. Un
documento protegido contra cambios lo rechaza.</p>
<ul>
<li>Menú Páginas: Insertar página en blanco después de la actual (del mismo tamaño que la página actual), Extraer
páginas a un archivo nuevo (a un archivo nuevo, no al propio documento), Eliminar páginas (las páginas seleccionadas en
la lista de páginas, o la página actual; pregunta primero, y Ctrl+Z las recupera). Un marcador a una
página eliminada lleva entonces a la página siguiente (o a la última página).</li>
</ul>
<h3 id="pages-11">Panel Capas</h3>
<p class="where">Ver &gt; Panel de capas</p>
<p>Muestre u oculte las capas de CAD / de contenido opcional. <b>Marcas en capas</b> (como en
Bluebeam): <b>Nueva capa...</b> agrega una capa al documento, y <b>Las marcas nuevas van en</b> elige la capa en la que van
las marcas que dibuja (Sin capa: ninguna). Para poner en una capa marcas ya dibujadas, selecciónelas y haga clic con el
botón derecho &gt; <b>Capa</b> &gt; una capa, Sin capa o Nueva capa.... Una marca en una capa oculta no se dibuja y no se puede
hacer clic en ella; sigue en el archivo. Las marcas a las que cambia el estilo, que mueve o que copia siguen en su capa.
Las capas son las del propio PDF, así que Acrobat y otros programas con capas también muestran y ocultan las marcas con
ellas. La lista de marcas tiene una columna Capa y, cuando el documento tiene capas, una lista para mostrar las marcas de
una capa.</p>
<h3 id="pages-12">Pestaña Marcadores</h3>
<p>Agregue, cambie el nombre, reordene y aplique sangría a los marcadores,
créelos a partir de los títulos e inserte una tabla de contenido (vea Marcadores y tabla de contenido).</p>
<h3 id="pages-13">Vincular referencias a planos</h3>
<p class="where">menú Páginas; pestaña Páginas, en la flecha del grupo Documento</p>
<p>Para un juego de planos trazado sin
hipervínculos. KanzonasPDF lee el número y el título de cada plano en su cuadro de rótulo (el
valor que sigue a un rótulo SHEET, SHEET NO o DWG NO, o el número con aspecto de número de plano más grande de la
zona del cuadro de rótulo) y los muestra para que los corrija. Luego, cada globo de llamada, nota o línea de índice
que nombra uno de esos planos (3/A-501, SEE A-201; A101 y A-101 cuentan como el mismo) se convierte en un
vínculo a esa página; un número que no es una página de este documento, pero que figura en el nombre de un PDF de la misma
carpeta (A-501 Details.pdf), se vincula a ese archivo. Las palabras que ya tienen un vínculo no se tocan,
así que los propios hipervínculos de AutoCAD se quedan y ejecutarlo dos veces no agrega nada. Opciones: un rectángulo azul delgado
alrededor de los vínculos (desactivado de forma predeterminada, para mantener limpios los dibujos) y marcadores con el número
y el título de cada plano. Ctrl+Z lo deshace todo.</p>


<h2 id="sets">Conjuntos: varios PDF como uno solo</h2>
<p>Como los Conjuntos (Sets) de Bluebeam: un juego de planos guardado como un PDF por plano (o
los planos y las especificaciones de un proyecto) que se recorre como un solo documento, sin
combinar los archivos. Cada PDF queda como está, y las marcas se guardan en el archivo en el que
se dibujan.</p>
<h3 id="sets-0">Nuevo conjunto...</h3>
<p class="where">menú Archivo; pestaña Páginas, bajo la flecha del grupo Crear; o el
botón Conjunto del panel <b>Conjuntos</b></p>
<p>Elija los PDF y luego dónde guardar el conjunto. Un
conjunto es un pequeño archivo propio (.kzset) que enumera los PDF; los que están en su carpeta
o por debajo se guardan por su lugar junto a él, de modo que la carpeta se puede mover o
compartir con el conjunto dentro. <b>Abrir conjunto...</b> abre uno (también
arrastrar un archivo .kzset a la ventana).</p>
<ul>
<li>El panel <b>Conjuntos</b> (Ver &gt; Panel de conjuntos, y un icono de la franja de
paneles) muestra cada archivo con sus páginas debajo. En las páginas de tamaño de plano (11x17 y
mayores) el número y el título del plano se leen del cajetín (SHEET NO, SHEET TITLE), así que se
muestra A-101 FLOOR PLAN; las demás páginas, por su etiqueta o número de página. Un archivo que
no se encuentra se muestra en gris. Escriba en <b>Filtrar planos</b> para buscar un plano por su
número o título.</li>
<li>Haga clic en un plano para abrir su archivo en esa página. <b>&#9654;</b> (Plano siguiente) y
<b>&#9664;</b> (Plano anterior) avanzan página a página a través de los archivos: después de la
última página de un archivo viene la primera del siguiente. Un archivo que abrió el conjunto se
cierra de nuevo al pasar a otro archivo, salvo que lo haya cambiado, así que recorrer un
conjunto de 60 planos no deja 60 pestañas.</li>
<li>Clic derecho en un archivo del panel para <b>Subir</b>, <b>Bajar</b> o <b>Quitar del
conjunto</b>; el botón Conjunto tiene <b>Agregar archivos...</b>, <b>Cambiar el nombre del
conjunto...</b>, <b>Cerrar conjunto</b> y <b>Combinar en un PDF...</b> (Combinar archivos con
los archivos del conjunto, en su orden). Un cambio en el conjunto se guarda en su archivo al
momento.</li>
</ul>

<h2 id="bookmarks">Marcadores y tabla de contenido</h2>
<p>Los marcadores (el esquema del PDF) aparecen en el panel <b>Marcadores</b> (F9 lo abre y lo cierra). Haga clic en
uno para ir a su lugar. Los botones sobre la lista agregan un marcador a la página actual (+),
cambian el nombre, eliminan, suben y bajan, y aplican sangría (lo convierten en secundario del de
arriba) o la reducen. El botón <b>⋯</b>, un clic derecho en la lista y <b>Documento &gt;
Herramientas de marcadores</b> tienen el resto. Cada cambio es un paso de deshacer (Ctrl+Z), y al
editar un marcador los demás conservan su lugar, su zoom y su estilo.</p>
<h3 id="bookmarks-0">Agregar marcador en la vista actual</h3>
<p class="where">Ctrl+B, cuando no está editando texto</p>
<p>Un
marcador al lugar que muestra la ventana, después del marcador seleccionado. Con texto
seleccionado, el marcador lleva a ese texto y recibe su nombre.</p>
<h3 id="bookmarks-1">Llevar el destino del marcador a la vista actual</h3>
<p>El marcador seleccionado ahora
lleva al lugar que muestra la ventana (su nombre y su estilo se quedan).</p>
<h3 id="bookmarks-2">Ordenar los marcadores por página</h3>
<p>(en el orden de las páginas y, dentro de una
página, de arriba abajo) u <b>Ordenar los marcadores por nombre</b> (los números en orden
numérico: A-2 antes de A-10). Los secundarios de cada marcador se mueven con él y también se
ordenan.</p>
<h3 id="bookmarks-3">Expandir todos los marcadores</h3>
<p>Y <b>Contraer todos los marcadores</b> abren o pliegan
toda la lista (solo en el panel; el documento no cambia).</p>
<h3 id="bookmarks-4">Marcador en negrita (sí/no)</h3>
<p>, <b>Marcador en cursiva (sí/no)</b> y <b>Color del
marcador...</b> dan estilo al marcador seleccionado. Se guardan en el PDF, así que Acrobat y otros
lectores también los muestran.</p>

<p><b>Crear marcadores a partir del documento.</b> Tres comandos encuentran los marcadores por
usted. Cada uno lee las páginas con una barra de progreso (Cancelar lo detiene) y luego muestra lo
que encontró como un árbol para revisarlo antes de que cambie nada: desmarque lo que no deba ser
un marcador, haga doble clic en un nombre para cambiarlo, seleccione marcadores y haga clic en
<b>Subir de nivel</b> o <b>Bajar de nivel</b>, y elija cuántos <b>Niveles</b> conservar (de 1 a
3). Al hacer clic en un marcador ahí se ve su lugar en la página. Marque <b>Nombres en mayúsculas
con mayúscula inicial en cada palabra</b> para escribir PLANTA DEL PRIMER PISO como Planta del
Primer Piso. Cuando el documento ya tiene marcadores, elija si los nuevos los reemplazan o van
después de ellos. <b>Crear marcadores</b> los crea todos como un solo paso de deshacer.</p>
<h3 id="bookmarks-5">Crear marcadores a partir de los títulos...</h3>
<p>Encuentra los títulos por su aspecto:
texto claramente más grande que el del cuerpo, líneas en negrita solas en su renglón y títulos
numerados (1.2 Alcance, SECTION 08 71 00, PART 2 - PRODUCTS, Capítulo 3). Los niveles son los
mismos en todo el documento: el texto más grande es un nivel más alto, luego la negrita, luego la
numeración (SECTION sobre PART sobre 1.1 sobre 1.1.1); la ventana dice qué aspecto quedó en qué
nivel. Se omiten los encabezados, los pies de página y los números de página que se repiten página
tras página, y también las líneas de una página de tabla de contenido. Una sola línea más grande
que todo lo demás al principio (el título del documento) aparece desmarcada. Es rápido incluso en
documentos largos (uno o dos segundos para 500 páginas).</p>
<h3 id="bookmarks-6">Marcadores desde la estructura etiquetada...</h3>
<p>Es para PDF etiquetados (la mayoría de
los PDF guardados desde Word y los PDF accesibles): sus títulos están marcados de H1 a H6, así que
los marcadores son exactamente los títulos y niveles del documento. En un PDF sin etiquetas lo
avisa.</p>
<h3 id="bookmarks-7">Marcadores desde los números de plano...</h3>
<p>Es para juegos de planos: un marcador para
cada plano, con su número y su título (A-101  PLANTA DEL PRIMER PISO), leídos de los cuadros de
rótulo como los lee Vincular referencias a planos. Marque <b>Agrupar los planos por
disciplina</b> para ponerlos bajo G - General, A - Arquitectura, S - Estructural, M - Mecánica,
etc. (las letras del National CAD Standard de EE. UU.).</p>

<p><b>Insertar tabla de contenido...</b> (menú Documento, menú Páginas o el botón ⋯ del panel
Marcadores) agrega páginas que listan los marcadores: un título, cada marcador con una línea de
puntos y su número de página, los niveles con sangría y en letra más pequeña, y cada línea un
vínculo a su página. El texto se escribe con fuentes incrustadas en las páginas, así que la tabla
se ve igual en cualquier lector y pasa la comprobación de Guardar como PDF/A, y cada título es un
solo bloque de texto que <b>Editar texto</b> abre completo (ajustado como estaba). Elija el título,
cuántos niveles listar, dónde va (al principio del documento
o antes de la página actual) y el tamaño de página (el de la página que la sigue, Carta o A4). Los
números de página son los de las páginas después de insertar las nuevas. Ejecútelo de nuevo después
de cambiar los marcadores y elija <b>En lugar de la tabla de contenido creada antes</b>: las
páginas viejas se reemplazan por nuevas, en vez de agregar otra tabla. No se listan los marcadores
que llevan a una página web o a otro archivo, y los títulos de las propias páginas de la tabla
nunca se convierten en marcadores. El vínculo de cada línea va descrito para los lectores de
pantalla ("Resultados, página 4") y las líneas de puntos se marcan como decoración; en un
documento etiquetado, la tabla se etiqueta como tal (una tabla de contenido con un elemento por
línea, cada uno un vínculo con las palabras de la línea y su número de página). Es un solo paso de
deshacer, y pide desbloquear el orden de las páginas cuando la lista de páginas está bloqueada.</p>

<h2 id="scan">Escanear</h2>
<p><b>Escanear...</b> (menú Archivo, pestaña Páginas &gt; grupo Crear, o la paleta de comandos)
escanea páginas desde un escáner, o una impresora que escanea, a un PDF. Se comunica con la
mayoría de las impresoras de red sin instalar sus controladores, de cualquiera de estas formas:</p>
<h3 id="scan-0">eSCL (AirScan)</h3>
<p>El escaneo sin controladores de las impresoras Mopria y Apple
AirPrint (la mayoría de las impresoras fabricadas en los últimos diez años). Se encuentran solas
en la red.</p>
<h3 id="scan-1">WSD</h3>
<p class="where">Web Services on Devices</p>
<p>El escaneo en red de Microsoft, que ofrecen muchas
impresoras (Dell, Brother, Canon, Epson, HP, Kyocera, Xerox...). Se encuentran solas; en muchas
impresoras primero hay que activarlo en la página web de la impresora (WSD en Habilitar,
Enable).</p>
<h3 id="scan-2">WIA</h3>
<p class="where">Windows</p>
<p>Los escáneres que el propio Windows conoce, incluidos los escáneres
USB y los que tienen instalado el controlador del fabricante.</p>
<h3 id="scan-3">SANE</h3>
<p class="where">Linux</p>
<p>Los escáneres que conoce el comando scanimage (instale el paquete
sane-utils; sane-airscan le agrega los escáneres de red sin controladores).</p>
<ul>
<li>En macOS, por ahora eSCL y WSD (allí aún no se admiten escáneres USB). El primer
escaneo pide permitir que KanzonasPDF encuentre dispositivos en su red local: elija <b>Permitir</b>
(para cambiarlo después: Ajustes del Sistema &gt; Privacidad y seguridad &gt; Red local).</li>
</ul>
<p>Para escanear:</p>
<ul>
<li>La ventana muestra una vez cada impresora y escáner que encontró, con su dirección. Junto a
uno encontrado de varias formas, una lista desplegable muestra las formas de llegar a él: Red:
AirScan (eSCL), Red: Windows (WSD), Controlador de Windows (WIA), Controlador de Linux (SANE).
<b>(recomendado)</b> marca la mejor: la forma por la que pasó su último escaneo; si no, AirScan,
luego WSD y luego el controlador. Si una forma no funciona, elija otra allí (un error también
lo dice). Una impresora encontrada de una sola forma muestra esa forma. Elija uno; el último
escáner usado aparece y queda elegido. <b>Actualizar</b> busca de nuevo.</li>
</ul>
<h3 id="scan-6">Agregar por dirección...</h3>
<p>Cuando su impresora no aparece (el Wi-Fi de invitados,
algunos routers y las subredes distintas bloquean la búsqueda), escriba su dirección IP, que se
ve en su panel o en su informe de configuración de red (por ejemplo 192.168.1.20). KanzonasPDF
prueba primero eSCL y luego WSD.</p>
<ul>
<li>Elija el <b>Origen</b> (Cama plana (vidrio), Alimentador de documentos o Alimentador de
documentos, ambas caras, si el escáner los tiene), el <b>Color</b> (Color, Escala de grises,
Blanco y negro), la <b>Resolución</b> (la que ofrece el escáner; 300 ppp va bien para
documentos y para el OCR) y el <b>Tamaño de página</b> (Carta, Oficio, A4 o lo más grande que
permita el escáner). Se recuerdan para la próxima vez.</li>
<li>Haga clic en <b>Escanear</b>. La ventana muestra el avance (tras unos segundos en una página, también cuánto tiempo
lleva: una página a 600 ppp en color puede tardar unos minutos) y <b>Cancelar</b> lo detiene.
Desde el alimentador de documentos se escanean todas las páginas que tenga. Luego <b>Escanear
más páginas</b> agrega más (ponga la página siguiente en el vidrio, o el siguiente montón en el
alimentador) y <b>Listo</b> las pone todas en un PDF.</li>
</ul>
<h3 id="scan-9">Iniciar el escaneo en la impresora</h3>
<p class="where">impresoras WSD</p>
<p>Mientras la ventana muestra una
impresora WSD, KanzonasPDF le pide que muestre esta computadora como destino de escaneo
("KanzonasPDF - " y el nombre de la computadora). En el panel de la impresora elija Escanear,
luego Escanear a computadora (WSD), elija ese nombre y presione Iniciar: las páginas llegan a la
ventana, con la configuración de la ventana (elija allí el origen primero). Windows pregunta una
vez si permite que KanzonasPDF use redes privadas: permítalo, o la impresora no puede llegar a
la ventana. La impresora olvida esta computadora cuando se cierra la ventana.</p>
<h3 id="scan-10">Poner las páginas en</h3>
<p><b>Un documento nuevo</b> (una pestaña sin guardar; Guardar
pregunta dónde guardarlo) o <b>Este documento, después de la página actual</b> (Ctrl+Z las
quita todas de nuevo en un paso). Marque <b>Hacer las páginas buscables</b> para ejecutar
Reconocer texto (OCR) en las páginas nuevas.</p>
<h3 id="scan-11">Vigilar una carpeta...</h3>
<p>Es para una impresora que solo puede escanear a una carpeta
de red (Escanear a carpeta de red, SMB) o a FTP: elija la carpeta a la que escanea; cada PDF o
imagen nuevo (JPEG, PNG, TIFF) que llega allí mientras la ventana está abierta se agrega como
páginas escaneadas, una vez que deja de crecer y parece terminado (un archivo que sigue sin terminar
durante un minuto se indica como incompleto). Los vínculos a archivos de otros lugares no se toman. Un PDF
(de la carpeta o del escáner) trae solo el dibujo y el texto de sus páginas, sin vínculos, campos de
formulario ni comentarios.
Haga clic en Listo cuando estén todos.</p>

<p>Cuando no funciona, la ventana dice por qué con palabras sencillas, y qué probar:</p>
<h3 id="scan-12">No se encontraron escáneres</h3>
<p>La computadora y la impresora deben estar en la misma
red (no en un Wi-Fi de invitados); pruebe Agregar por dirección con la dirección IP de la
impresora. Si Windows pregunta si permite que KanzonasPDF use redes privadas, permítalo: así
vuelven las respuestas de las impresoras.</p>
<h3 id="scan-13">El escaneo WSD está desactivado</h3>
<p>Abra la página web de la impresora (escriba http://
y su dirección IP en un navegador web), busque WSD (suele estar en Red, Protocolos o
Servicios), póngalo en Habilitar (Enable), guarde y haga clic en Actualizar.</p>
<h3 id="scan-14">El escáner no acepta un escaneo desde la computadora</h3>
<p>Algunas impresoras solo
escanean cuando el escaneo se inicia en su propio panel: deje abierta la ventana Escanear con la
impresora elegida y, en la impresora, elija Escanear a computadora (WSD) y el nombre de esta
computadora.</p>
<h3 id="scan-15">Una Dell E525w, o una impresora parecida</h3>
<p>Active WSD en su página web (arriba) y
pruebe las dos formas: haga clic en Escanear en KanzonasPDF (iniciado desde la computadora); si
la impresora no lo acepta, inicie el escaneo en el panel de la impresora con Escanear a
computadora (WSD) y el nombre de esta computadora (iniciado desde la impresora). Si ninguna
funciona, use Copiar detalles.</p>
<h3 id="scan-16">Copiar detalles</h3>
<p>Copia lo que se encontró y las respuestas del propio escáner (nada
personal; los números de serie se omiten). Si su escáner sigue sin funcionar, péguelos en un
issue en la página de GitHub de KanzonasPDF para que se pueda admitir.</p>
<ul>
<li>Seguridad: KanzonasPDF solo se comunica con el escáner que usted elige (o la dirección que
escribe), lee sus respuestas con límites estrictos de tamaño y de tiempo, y no envía nada a
ningún otro lugar. Los escáneres de red usan sus propios certificados autofirmados para HTTPS;
cada uno se acepta solo para su escáner. Un archivo escaneado (un TIFF de varias páginas, por
ejemplo) puede tener como máximo 6.000 megapíxeles en total, muy por encima de 100 páginas Carta en
color a 600 ppp: escanee menos páginas cada vez, o con una resolución más baja.</li>
</ul>

<h2 id="printprod">Producción de impresión (pestaña Imprimir)</h2>
<p>Lo que necesita una hoja antes de ir a un trazador o a una imprenta. La pestaña <b>Imprimir</b> tiene estos
comandos junto a Imprimir y Recortar; también están en <b>Páginas &gt; Producción de impresión</b>.</p>
<h3 id="printprod-0">Establecer cuadros de página</h3>
<p>Además del cuadro de recorte (lo que se muestra), una página PDF puede tener un
<b>cuadro de recorte final</b> (el tamaño terminado, donde se corta la hoja), un <b>cuadro de sangrado</b> (hasta dónde
llega el dibujo más allá del recorte final, para que no se vea un borde blanco después de cortar) y un <b>cuadro de
arte</b> (el contenido significativo). Para cada uno elija Dejar como está, Establecer o Quitar; un cuadro se establece
por sus márgenes hacia dentro desde la página tal como se muestra (los márgenes positivos van hacia dentro), en puntos,
pulgadas o milímetros, en todas las páginas, la página actual o una lista de páginas. Un cuadro tiene que quedar dentro
de toda la hoja de la página (su cuadro de medios), y el cuadro de sangrado tiene que contener el cuadro de recorte final:
si no, lo indica y no cambia nada. Ctrl+Z lo deshace.</p>
<h3 id="printprod-1">Mostrar cuadros de página</h3>
<p>(también en el menú Ver) delinea los cuadros que tiene una página: recorte final en
verde, sangrado en rojo, arte en azul, cada uno con su nombre en una esquina (Recorte final, Sangrado, Arte; solo en
pantalla).</p>
<h3 id="printprod-2">Corregir líneas finas</h3>
<p>Las líneas dibujadas más finas que un grosor que elija (0,25 pt de forma
predeterminada; incluido un grosor de 0, que significa «lo más fino que puede dibujar el dispositivo», a menudo demasiado
tenue en un trazador) se dibujan con el grosor que elija, en todas las páginas, la página actual o una lista de páginas.
Funciona en el dibujo propio de la página y en los grupos de dibujo que coloca (un grupo que también colocan otras páginas
ensancha sus líneas allí también); todo lo demás de cada línea queda igual. Las marcas conservan sus propios grosores.
Ctrl+Z lo deshace.</p>
<h3 id="printprod-3">Revisar para imprimir</h3>
<p>Enumera lo que suele fallar en la imprenta, por tipo, cada cosa con su página (haga
doble clic en una línea para ir allí): fuentes no incrustadas (la imprenta pone otra), imágenes de menos de 150 píxeles
por pulgada a su tamaño impreso, imágenes en colores RGB (una prensa de cuatricromía las convierte), tamaños de hoja
mezclados, páginas sin cuadro de recorte final o sin sangrado más allá de él, y líneas más finas que 0,25 pt (con un botón
para Corregir líneas finas). Es una revisión rápida de problemas comunes, no una verificación previa según una norma de
impresión como PDF/X.</p>
<h3 id="printprod-4">Marcas de corte</h3>
<p class="where">en la ventana Imprimir</p>
<p>Marcas en las esquinas del cuadro de recorte final de cada página,
por fuera de él, y el dibujo impreso hasta el cuadro de sangrado; una página sin cuadro de recorte final se marca en sus
bordes. Están solo en el papel: el archivo no cambia. El cuadro de recorte final, con espacio para las marcas, se ajusta
al papel (Ajustar al papel o Tamaño real, como se elija allí).</p>


<h2 id="forms">Formularios</h2>
<h3 id="forms-0">Rellenar</h3>
<p>Con Seleccionar o Mano, haga clic en un campo. Los botones de opción con el mismo nombre de
grupo son excluyentes: elegir uno desmarca los demás de su grupo. Se respeta la longitud máxima de un campo; una lista
desplegable que lo permite también acepta un valor escrito (Escribir un valor...). KanzonasPDF nunca ejecuta el
JavaScript de un formulario: reconoce los cálculos, formatos y comprobaciones estándar que escribe Acrobat y los hace
por sí mismo (vea abajo); cualquier otro script se conserva en el archivo pero no se ejecuta, así que lo que calcularía
no se actualiza (revíselo, o rellene ese formulario en Acrobat Reader).</p>
<h3 id="forms-1">Campo de formulario siguiente</h3>
<p>(Tab) y <b>Campo de formulario anterior</b> (Shift+Tab), en el menú Formularios:
recorren los campos en el orden de tabulación de la página (si no se cambió con Establecer el orden de tabulación...:
página por página, de arriba abajo, de izquierda a derecha tal como se muestra la página, también en una página
girada). El campo actual recibe un contorno naranja; un campo de texto se abre para escribir (Tab avanza, Shift+Tab
retrocede); en una casilla de verificación, un botón de opción, una lista desplegable o un campo de firma o de iniciales, presione
<b>Espacio</b> o <b>Enter</b> para rellenarlo. Esc borra el contorno. Tab recorre los
campos con Seleccionar o la Mano aun después de un clic en un botón de la barra de herramientas o de la cinta.</p>
<h3 id="forms-2">Resaltar campos de formulario</h3>
<p>(menú Ver o Formularios, activado de forma predeterminada) sombrea de azul cada campo que se puede rellenar
con un contorno azul; los campos obligatorios reciben un contorno rojo. El sombreado solo se ve en pantalla.</p>
<h3 id="forms-3">Crear</h3>
<p>Menú Formularios: campo de texto, casilla de verificación, botón de opción, lista desplegable, campo de firma,
campo de iniciales. Haga <b>clic</b> sobre lo que el formulario tiene impreso para la respuesta y el campo toma
su tamaño: una casilla de verificación o un botón de opción sobre un cuadradito impreso o un carácter de casilla (también
las casillas de Word), un campo de texto, lista desplegable, firma o iniciales sobre una línea en blanco (dibujada o
escrita con guiones bajos: el campo se apoya en ella, a todo su largo, sin pasar del espacio que hay encima) o en un
cuadro o una celda de tabla vacíos. Mientras señala, un cuadro verde discontinuo muestra lo que crearía un clic. Donde no
hay nada impreso, un clic crea un campo del tamaño de siempre, y <b>arrastrando</b> se crea siempre uno exactamente del
tamaño arrastrado. Un <b>campo de iniciales</b> funciona como un campo de firma: quien rellena el
formulario hace clic en él para poner allí sus iniciales guardadas. Haga doble clic en un campo (con una herramienta de
formulario), o haga clic derecho en él, para abrir sus Propiedades del campo. Un campo recién colocado queda seleccionado: <b>Supr</b> lo vuelve a quitar. Con la herramienta Seleccionar, un clic selecciona un campo de firma o de iniciales (Supr lo quita) y un doble clic lo firma; la Mano firma con un clic. Un campo se firma una vez: firmarlo de nuevo pregunta si reemplazar la firma (o las iniciales) que tiene; Sí quita la anterior y pone la nueva (un Deshacer devuelve la anterior), No lo deja como está. Editar objetos y el modo de mouse CAD también seleccionan un campo con un clic (antes que el texto o el dibujo de la página debajo de él: el campo está encima), y un recuadro de selección (Seleccionar, Editar objetos, o un recuadro de ventana o de captura CAD o un lazo) toma los campos que abarca junto con lo demás (un recuadro o lazo CAD los resalta mientras se dibuja, como lo demás que toma): Supr los quita todos. <b>Ctrl+clic</b> en otro campo (con una herramienta de formulario, Editar
objetos o el modo de mouse CAD) lo selecciona también, o lo saca de la selección; luego
<b>Alinear</b> y <b>Distribuir</b> (Organizar) alinean los campos seleccionados. <b>Copiar</b>
(Ctrl+C) y <b>Pegar</b> (Ctrl+V) crean campos nuevos de los mismos tipos y ajustes donde está el
puntero, cada uno con un nombre propio (un botón de opción pegado se une a su grupo); <b>Cortar</b>
(Ctrl+X) quita los campos. Para <b>eliminar un campo</b>, haga clic derecho en él &gt; <b>Eliminar campo</b> (con cualquier herramienta, también un campo de firma), o selecciónelo con una herramienta de formulario y presione Supr. En la pestaña Formularios de la cinta, el grupo
<b>Formularios inteligentes</b> tiene Detectar campos, Propiedades del campo, Orden de tabulación y Revisar obligatorios (los
comandos de abajo).</p>
<h3 id="forms-4">Detectar campos de formulario...</h3>
<p>(menú Formularios, o clic derecho en la página con una herramienta de
formulario) encuentra dónde van los campos en un formulario plano: un PDF sin campos, o uno escaneado después de
Reconocer texto (OCR). Busca líneas en blanco después de una etiqueta ("Nombre: ____", dibujadas o escritas con guiones
bajos) o con su etiqueta debajo, cuadros y celdas de tabla vacíos junto a una etiqueta o bajo un encabezado de columna
(Cant. 1, Cant. 2, ...), cuadros con una etiqueta pequeña dentro, y cuadraditos con una etiqueta al lado (casillas de
verificación, también las de un formulario hecho en Word, que son letras de la fuente Wingdings), y líneas sin
etiqueta propia justo debajo de una línea que recibió un campo (la segunda línea de una dirección, las líneas bajo
"Describa..."), que reciben el nombre de esta; una etiqueta "Firma" o "Iniciales" crea un campo de firma o de iniciales, y una etiqueta "Fecha" un campo
de fecha. Cada campo recibe el nombre de su etiqueta. Antes de cambiar nada, una lista muestra lo encontrado (cada uno
también en la página como un cuadro naranja discontinuo): desmarque lo que no quiera (Seleccionar todo / No
seleccionar nada), cambie un nombre o un tipo, y <b>Crear campos</b> los crea en un solo paso (Ctrl+Z lo deshace). Es
prudente antes que entusiasta: una línea o un cuadro sin etiqueta cerca, el texto subrayado (también un encabezado), las líneas entre párrafos y
el borde de la página se dejan como están, así que agregue con las herramientas de arriba cualquier campo que no haya
encontrado.</p>
<h3 id="forms-5">Propiedades del campo...</h3>
<p>(menú Formularios, o clic derecho en un campo; seleccione antes el campo con una
herramienta de formulario, o llegue a él con Tab). <i>General:</i> nombre, información sobre herramientas (se muestra
al dejar el puntero sobre el campo), Obligatorio, Solo lectura, las opciones de una lista desplegable y su Posición en
el orden de tabulación. <i>Formato</i> (campos de texto): Número (decimales, estilo de separador como 1,234.56 o
1.234,56, un símbolo de moneda antes o después del número, números negativos con un signo menos o entre paréntesis),
Porcentaje (un número escrito es un porcentaje: 25 o 25% se muestra como 25.00%, y 0.5 como 0.50%; el valor se
guarda como fracción, 0.25, así que los cálculos de porcentaje de Acrobat siguen funcionando; Acrobat mostraría un 25
sin más como 2500.00%), Fecha (un formato como dd/mm/yyyy: d
día, m mes, mmm Jan, mmmm January (los meses en inglés, como en Acrobat), yy o yyyy año) o Especial (código postal ZIP, código ZIP+4, número de teléfono, número
de Seguro Social). El valor se guarda sin formato (1234.5) y se muestra con formato ($1,234.50). <i>Validar:</i> un
rango en el que debe estar el valor (Desde / Hasta; en un campo de porcentaje, de la fracción guardada: de 0 a 1 para
0% a 100%, como en Acrobat). <i>Calcular:</i> el valor del campo es la Suma, el Producto, el
Promedio, el Mínimo o el Máximo de los campos que marque, o una Fórmula como <b>Precio * Cant + Envío</b> (nombres de
campos, números, + - * / y paréntesis; un nombre con espacios lleva una barra invertida antes de cada espacio:
Artículo\\ 1; hasta 50 paréntesis o signos uno dentro de otro y 250 términos seguidos; una fórmula más larga
en un formulario de otro origen se muestra como Cálculo personalizado (no se ejecuta)). Cada cambio es un solo
paso para deshacer.</p>
<h3 id="forms-6">Campos calculados</h3>
<p>Se calculan en cuanto se rellena un campo que usan (Enter, Tab o un clic en otro lugar),
cada uno después de los campos que usa, así que un subtotal alimenta un total; un campo vacío cuenta como 0 y una
división entre cero deja vacío el resultado. Al eliminar un campo (o su página), los campos que lo usaban se calculan
de nuevo sin él. En un campo calculado no se escribe. KanzonasPDF los calcula con su propio
lector de fórmulas, y los guarda como lo hace Acrobat (sus llamadas estándar AFSimple_Calculate y la notación de campo
simplificada, con el orden de cálculo del formulario), así que Acrobat y otros lectores también los calculan; un
formulario hecho en Acrobat con esos cálculos se calcula aquí de la misma manera. Cualquier otro script de cálculo se
muestra en Propiedades del campo como Cálculo personalizado (no se ejecuta).</p>
<h3 id="forms-7">Comprobación de lo escrito</h3>
<p>Un campo de número, porcentaje, teléfono, código postal o Seguro Social solo
acepta los caracteres que corresponden mientras escribe. Un valor que no se ajusta al formato del campo (una fecha que
no existe, un teléfono con pocos dígitos) o a su rango se rechaza: un mensaje dice por qué, el campo conserva su valor
anterior y se abre otra vez con lo que escribió, para corregirlo. Los formatos y las comprobaciones se guardan como los
estándar de Acrobat (AFNumber_Format, AFDate_FormatEx, AFRange_Validate y similares), así que otros lectores también
los aplican.</p>
<h3 id="forms-8">Campos obligatorios</h3>
<p>Al Guardar e Imprimir, los campos obligatorios que siguen vacíos se marcan en rojo y se
nombran en un aviso en la parte superior del documento (Ir al primero lo lleva allí); el archivo se guarda o se imprime
de todos modos. <b>Comprobar campos obligatorios</b> (menú Formularios) hace lo mismo en cualquier momento; rellenar un
campo marcado le quita la marca.</p>
<h3 id="forms-9">Establecer el orden de tabulación...</h3>
<p class="where">menú Formularios, o clic derecho con una herramienta de formulario</p>
<p>El
orden en que Tab recorre los campos de una página: Por filas, Por columnas (para esta página o todas) o Manual:
arrastre los campos en la lista, o use Subir y Bajar. Se guarda en la página, así que otros lectores también lo siguen;
Posición en el orden de tabulación, en Propiedades del campo, mueve un solo campo.</p>


<h2 id="sign">Proteger: firmas, contraseñas, censura</h2>
<p>Todo lo de esta sección está en el menú <b>Proteger</b>.</p>
<h3 id="sign-0">Firma / iniciales manuscritas</h3>
<p>Firmar (G) o Iniciales (I); luego haga clic para colocar su firma
o sus iniciales. La primera vez se le pide que las configure (dibújelas o cargue una imagen de ellas, con un
PIN opcional); para reemplazarlas más adelante, use Archivo &gt; Preferencias &gt; Usted &gt; Configurar mi firma... / Configurar mis
iniciales.... Para elegir el tamaño, <b>arrastre un cuadro</b> en lugar de hacer clic: se colocan con el ancho que
arrastre (la altura sigue sus proporciones). El tamaño que se usa con un clic se define en Archivo &gt;
Preferencias &gt; Usted (2 pulgadas para una firma y 0.75 pulgadas para las iniciales al principio). Después, la
herramienta propia del modo del mouse (Mano, Seleccionar, o Editar objetos en el modo CAD) vuelve a estar activa, para que no
coloque una segunda por accidente. Como cualquier imagen de la página, una firma colocada se puede mover o eliminar con Editar
objetos (o con Ctrl+Z justo después de colocarla).</p>
<h3 id="sign-1">Fecha</h3>
<p class="where">Ctrl+;, pestaña y menú Proteger</p>
<p>Haga clic para escribir allí la fecha de hoy, por ejemplo
junto a una firma o en el propio campo de fecha de un documento. Poner la fecha en un campo de formulario (y firmar un
campo de firma o de iniciales) funciona en un formulario protegido que permite rellenar campos de formulario y
firmar. Es independiente de la firma, para que un formulario
que ya imprime una fecha no tenga dos. El formato (como 10/08/2026 u October 08, 2026)
se define en Archivo &gt; Preferencias &gt; Usted.</p>
<h3 id="sign-2">Firma o iniciales en varias páginas</h3>
<p>Ponga sus iniciales (o su firma) en todas las páginas,
en todas excepto la primera o la última, o en las páginas que indique, en el mismo lugar que la última que colocó
o en una esquina.</p>
<h3 id="sign-3">Firmando como</h3>
<p class="where">menú y pestaña Proteger</p>
<p>Cuando más de una persona firma en esta computadora
(por ejemplo, usted y su cónyuge), cada una tiene su propia firma, iniciales y PIN. Firmando como muestra
a todos: elija quién firma ahora, y Firmar, Iniciales, los campos de firma, Firma o iniciales en varias páginas
y los marcadores de posición usan los de esa persona. <b>Agregar una persona...</b> pide un nombre y firma
como ella; su firma y sus iniciales se configuran la primera vez que firme. <b>Personas y sus firmas...</b>
abre Archivo &gt; Preferencias &gt; Usted. El botón de la pestaña Proteger muestra el nombre de quien
firma. El PIN de cada persona se pide una vez cada vez que se inicia la aplicación.</p>
<h3 id="sign-4">Agregar marcador de posición de firma</h3>
<p>Arrastre cuadros donde deben ir las firmas o las iniciales
(elija cuál en Propiedades). <b>Aplicar todos los marcadores de posición de firma</b> rellena luego cada uno
con su firma o sus iniciales guardadas y la fecha.</p>
<h3 id="sign-5">Firmar digitalmente con certificado</h3>
<div>, con un bloqueo opcional contra cambios (certificar).
Elija de dónde proviene el certificado:
<ul>
<li><b>Certificado almacenado en Windows</b> (solo en Windows; no aparece en Linux ni en macOS): la lista muestra los certificados de firma de su
almacén Personal de Windows, los mismos que usan Adobe Acrobat y PDF-XChange Editor (abra
certmgr.msc &gt; Personal &gt; Certificados para verlos). Windows realiza la firma, así que
también funcionan los certificados cuya clave no se puede copiar, las tarjetas inteligentes y los tokens USB; Windows pide
el PIN cuando la clave lo necesita. Para agregar allí un .pfx/.p12, haga doble clic en él. KanzonasPDF
recuerda el certificado que usó por última vez.</li>
<li><b>Mi certificado personal</b>: uno que KanzonasPDF crea para usted la primera vez. Solo firma
documentos. No es una entidad de certificación y no puede emitir otros certificados.</li>
<li><b>Archivo de certificado</b>: un archivo .pfx/.p12 de una entidad de certificación o de su empresa,
con su contraseña.</li>
</ul> Los archivos firmados se abren como de solo lectura para que
la firma siga siendo válida (un archivo cuyos campos de firma están todos vacíos no está firmado y se abre
normalmente). <b>Detalles de la firma digital</b> muestra quién firmó y si la firma sigue
siendo válida. <b>Borrar todas las firmas digitales</b> las quita (los campos vacíos se quedan).</div>
<h3 id="sign-6">Agregar sello de tiempo al documento</h3>
<p>Obtiene un sello de tiempo de confianza de un servidor de hora gratuito de internet,
que demuestra que el archivo existía, sin cambios, en ese momento. Se guarda como una copia nueva.</p>
<h3 id="sign-7">Censura</h3>
<p>La herramienta Censurar (Shift+R) o Buscar y censurar marcan zonas. Las marcas de censura
se pueden seleccionar, mover y redimensionar; <b>Aplicar las censuras seleccionadas</b> aplica solo las
seleccionadas, y Aplicar censuras las aplica todas. Aplicar quita, no solo cubre: el texto, las imágenes
y los trazos que están debajo de una marca, y cualquier <b>campo de formulario o marca</b> con el que se superponga una marca (guardan su
propia copia del texto). Un campo quitado no deja nada de sí en el archivo, y un campo calculado que lo usaba se calcula
de nuevo sin él (contado como vacío), así que un total no revela un precio censurado; un campo calculado censurado no se
vuelve a calcular a partir de los campos que quedan. Un trazado vectorial que toca una marca se quita más allá del cuadro, incluida
la parte que queda fuera de él. Una página censurada también pierde su miniatura y la copia privada de la página
que algunos programas (Illustrator) guardan en el archivo, y un fragmento etiquetado (las palabras guardadas otra vez como
ActualText, para leerlas y copiarlas) que una marca cubre aunque sea en parte pierde esa copia de sus palabras. Aplicar elimina los metadatos, los archivos adjuntos, el texto oculto, los scripts
y los datos privados de esos programas, a menos que
lo desactive en la confirmación (la casilla empieza marcada). <b>Buscar y censurar</b> marca el texto de las
páginas también donde lo tiene una capa oculta o donde la página está recortada, y lo encuentra donde no
puede ir un cuadro: campos
de formulario (valores, opciones de lista, información sobre herramientas y nombres, también de campos que no están en ninguna página),
vínculos (direcciones web y de correo electrónico), notas
de marcas (también su texto con formato), títulos y direcciones web de marcadores, propiedades del documento (también las propias de un
programa), el texto alternativo de los PDF etiquetados, las notas de
vínculos, las etiquetas de página, los nombres de capas, los nombres de destinos y el título que recuerda una tabla de contenido. Al aplicar, los campos, los vínculos, los sellos y los
archivos adjuntos que lo contienen se eliminan (y un formulario XFA que lo contiene: sus campos normales se conservan), y en las notas y los comentarios (que se quedan), los marcadores
y las propiedades (y en esos otros lugares) se reemplaza por [redacted]. Si el texto solo está en esos lugares, Buscar y censurar dice dónde lo encontró (los
campos, las notas, los vínculos, los marcadores y las propiedades, y en cuántos lugares más del archivo,
como nombres de capas, direcciones web, datos de formularios y texto alternativo) y ofrece quitarlo de
inmediato. Una <b>leyenda</b> se vuelve a dibujar con las marcas que quedan, en el mismo paso: sus
filas ya no muestran lo censurado, y en su título el texto se reemplaza por [redacted] (un cuadro
dibujado sobre una leyenda la quita). Revise el resultado antes de compartirlo; Deshacer funciona hasta que cierra el archivo.</p>
<h3 id="sign-8">Sanear documento</h3>
<p>Quita los datos ocultos que elija: información del documento (con los datos
privados que algunos programas, como Illustrator, guardan en el archivo), scripts,
archivos adjuntos, texto oculto, vínculos, comentarios, <b>comentarios y marcas fuera de la página</b> (guardados en el
espacio de trabajo: solo KanzonasPDF los muestra, así que vienen marcados para quitarse), datos de formularios (con un
formulario XFA, que guarda los datos otra vez; sus campos normales se conservan), miniaturas. Los scripts incluyen los de otras acciones (multimedia), los vínculos javascript: y los scripts de un formulario XFA
(los campos normales del formulario se conservan).</p>
<h3 id="sign-9">Propiedades de seguridad (contraseñas y permisos)</h3>
<div>Cifrado AES-256. Si pulsa Aceptar sin marcar ninguna
casilla en un documento protegido, se le pregunta antes de quitar su protección.
  <ul>
  <li><i>Contraseña de apertura:</i> nadie puede leer el archivo sin ella. Es una protección real; si
  la olvida, el archivo no se puede recuperar.</li>
  <li><i>Contraseña de permisos:</i> elija lo que pueden hacer los demás (imprimir, copiar, comentar, rellenar formularios,
  cambiar el contenido, cambiar las páginas). Acrobat, PDF-XChange, Bluebeam y esta aplicación la respetan, pero
  algunas herramientas gratuitas la ignoran, así que no confíe en ella para proteger secretos.</li>
  <li><i>Formularios rellenados:</i> cuando <b>Rellenar campos de formulario y firmar</b> no está permitido, los
  campos del formulario también pasan a ser de solo lectura de inmediato (Ctrl+Z lo deshace), lo cual respeta todo lector de PDF,
  incluidos los navegadores web, de modo que las respuestas no se pueden cambiar. En un formulario ya rellenado,
  o cuando protege un documento que acaba de firmar, esta casilla empieza desmarcada; márquela para entregar
  un formulario para que otras personas lo rellenen. Volver a permitir el rellenado de formularios, o Quitar seguridad, desbloquea
  los campos bloqueados de esta manera (los campos que ya eran de solo lectura antes lo siguen siendo). KanzonasPDF tampoco
  rellena los campos de solo lectura.</li>
  <li><i>Directivas:</i> guarde su configuración habitual como una directiva con nombre (las contraseñas nunca se guardan).</li>
  </ul>
  Los cambios surten efecto al guardar. Todavía no se pueden agregar firmas digitales ni sellos de tiempo a un
  PDF protegido con contraseña: quite la seguridad, firme la versión final y no agregue una
  contraseña después (eso invalidaría la firma). <b>Quitar seguridad</b> elimina la protección (necesita la
  contraseña de permisos). <b>Desbloquear con contraseña</b> le permite editar un archivo restringido y
  acepta la contraseña de permisos de un archivo que ya le permite editar, para poder cambiar su
  protección; Propiedades de seguridad y Quitar seguridad piden primero esa contraseña cuando el
  archivo tiene una. Un archivo protegido contra cambios se abre sin mensaje (el título de la
  ventana dice [protegido] y la barra de estado explica por qué); al intentar cambiarlo se explica y se indica
  Desbloquear con contraseña.</div>
<h3 id="sign-10">Guardar conserva la protección</h3>
<p>Un archivo protegido con contraseña sigue protegido cuando guarda
sus cambios, exactamente como estaba: el mismo cifrado, la misma contraseña de apertura, la misma contraseña
de permisos y las mismas restricciones, aunque usted no conozca la contraseña de permisos. (Solo en el caso
poco común de que la protección no pueda conservarse, KanzonasPDF pide las contraseñas originales.) Use
Propiedades de seguridad (la protección nueva usa AES-256) o Quitar seguridad para cambiar la protección a
propósito.</p>
<h3 id="sign-11">Guardar conserva las firmas</h3>
<p>Un archivo con firma digital que no ha modificado se guarda como una
copia exacta (Guardar o Guardar como), así que sus firmas siguen siendo válidas. Solo después de "Editar de todos modos" guardar
lo modifica, y entonces la firma deja de validarse.</p>


<h2 id="audit-fixes">Protección del documento y edición segura</h2>
<p>Aplicar censuras quita cualquier trazado vectorial que toque una marca, incluso la parte de ese
trazado que queda fuera del cuadro. Al aplicarlas también se eliminan los metadatos, los archivos
adjuntos, el texto oculto y los scripts, a menos que desactive esa opción. Revise el resultado antes de compartirlo. Buscar y censurar
reemplaza el texto por [redacted] en las notas y los comentarios (se vuelven a escribir, de modo que no queda ninguna copia del
texto en su apariencia ni en sus datos privados) y quita por completo los sellos, las imágenes y
los archivos adjuntos que lo contienen, incluidos los datos privados y las apariencias de los sellos.</p>
<p>Al guardar cambios en un PDF que ya está protegido, se conserva su propia protección exactamente como estaba: la
misma contraseña de apertura, la misma contraseña de permisos y los mismos permisos, sin que se necesite ninguna contraseña. Así, un formulario
bloqueado con una contraseña de permisos que usted no conoce se puede rellenar y guardar igualmente, y sigue
bloqueado. (Solo en el caso poco frecuente de que la protección no se pueda conservar, KanzonasPDF le pide
las contraseñas originales; si la solicitud falla o se cancela, el archivo existente queda intacto).
Buscar y censurar solo examina el texto de las marcas que las personas ven (comentarios, etiquetas de sellos,
nombres y fechas), no sus colores ni sus formas, de modo que censurar una palabra como "fill" no
elimina marcas que no tienen relación con ella. Los documentos protegidos recientemente se excluyen de las copias de seguridad automáticas,
y una copia de recuperación existente se elimina cuando se agrega la protección. Cada copia de recuperación tiene
su propia identidad única, incluso en el caso de archivos con el mismo nombre.</p>
<p><b>Imprimir</b> (menú Archivo, barra de herramientas, Ctrl+P) abre la ventana de impresión de KanzonasPDF con una vista previa
de cada hoja tal como se imprimirá: elija la impresora y las copias, qué páginas (Todas, Página actual
o una lista como 1-3, 5), la orientación (Automática gira cada hoja para ajustarla a su página), el tamaño
(Ajustar al papel, o Tamaño real, que solo reduce las páginas demasiado grandes), si se imprimen las marcas
y los campos de formulario, <b>Líneas finas oscuras</b> (activado salvo que lo desactive: cada línea se imprime con al
menos 0,15 pt de grosor y sólida, para que las líneas finas de los planos no salgan tenues ni cortadas; desactivado,
las líneas se imprimen exactamente tan finas como son), las <b>Marcas de corte</b> (vea Producción de impresión) y
<b>Marcas fuera de las páginas</b> (solo se ofrece cuando una página tiene marcas junto a ella, en el gris):
<b>Dejarlas fuera</b> (solo se imprime la página, como en cualquier programa de PDF), <b>En la misma hoja</b> (la hoja
abarca la página y lo que está junto a ella, así que la página se imprime más pequeña) o <b>En una hoja extra después de
la página</b> (la página se imprime a su tamaño, así que un plano conserva su escala, y la hoja siguiente la muestra
tenue con lo que está junto a ella en su lugar). <b>Papel</b> muestra los tamaños de papel de la impresora (sin impresora, los tamaños de oficina y los de planos ANSI y Arquitectura); <b>Configurar página…</b> define los márgenes. Cada documento recuerda con qué se imprimió la última vez (impresora, papel, copias, páginas y lo demás) y abre la ventana Imprimir con ello. Use las flechas
debajo de la vista previa para ver cada hoja. Las páginas se imprimen con la resolución de la impresora, hasta 600 ppp,
y se procesan por franjas, de modo que incluso los planos grandes se imprimen nítidos sin usar mucha memoria.
Las marcas y los campos de formulario siguen su propia opción de impresión, como en Acrobat: una hecha para verse
solo en pantalla no se imprime, y una hecha para imprimirse sin verse en pantalla sí. Mientras imprime, una
pequeña ventana indica en qué página va; <b>Cancelar</b> allí detiene el trabajo.</p>
<p>Copiar, extraer y exportar requieren el permiso de copia, y también Combinar archivos e
Insertar páginas desde archivo para cada PDF del que toman páginas: un PDF que no permite copiar se
rechaza, a menos que escriba su contraseña de permisos (de propietario) cuando se le pida. Imprimir requiere el permiso de
impresión y usa como máximo 150 ppp cuando la impresión de alta calidad está prohibida. Rellenar formularios
y agregar marcas respetan sus permisos por separado: firmar un campo de formulario o ponerle la fecha solo necesita
<b>Rellenar campos de formulario y firmar</b>, mientras que colocar una firma o la fecha en cualquier otro lugar
de la página modifica la página. Un formulario que solo tiene campos de firma vacíos no está firmado, así que se abre
para rellenarlo aunque esté protegido. Acoplar las páginas seleccionadas conserva las
etiquetas de página, los vínculos salientes (y lo que une un vínculo a su subrayado y a sus palabras) y la
calibración del dibujo. Acoplar deja como marcas las marcas de censura que aún no se han aplicado. La exportación a Excel escribe el texto del PDF como texto
literal en las celdas, incluido el texto que comienza con un signo igual. El OCR desactiva la telemetría de ONNX Runtime
antes de crear las sesiones de reconocimiento.</p>
<h2 id="document">Herramientas de documento</h2>
<h3 id="document-0">Reconocer texto (OCR)</h3>
<p>Hace que las páginas escaneadas se puedan buscar y seleccionar (lee
inglés y chino; el chino queda en la página como chino, así que Buscar lo encuentra). Elija las
<b>páginas</b> (Todas, la página actual o una lista como 1-3, 7), si desea <b>omitir las páginas que
ya contienen texto</b> (activado de forma predeterminada, para que el texto no se duplique) y la <b>precisión</b>:
<b>Rápida</b> (150 ppp) para escaneos limpios con texto de tamaño normal; <b>Normal</b> (300 ppp);
<b>Alta</b> (400 ppp, y revisa todas las orientaciones, para letra pequeña, escaneos de mala calidad y
páginas de lado o al revés; la más lenta); o <b>Automática</b> (el valor predeterminado), que lee cada
página rápido y la vuelve a procesar con resolución Alta solo cuando el texto salió pequeño o poco claro.
Una precisión mayor tarda más, y nunca procesa un escaneo con más nitidez de la
que se escaneó (eso solo agrega desenfoque), así que en un escaneo de 200 ppp Normal y Alta leen a 200 ppp.
Su elección se recuerda. Una página se lee de a un mosaico por vez, cada uno dibujado solo cuando se lee,
así que incluso un plano de 42 x 30 pulgadas en Alta necesita más o menos la misma memoria que una página carta; la
memoria que usó el OCR vuelve al sistema cuando termina, y la del propio motor de OCR (unos 45 MB) dos minutos
después de la última página que leyó. Con cualquier precisión, una página escaneada al revés se detecta y se lee
girada a la posición correcta, y las líneas que están al revés o en vertical en la página reciben su texto
donde están sus letras, de modo que Buscar, así como Buscar y censurar, abarcan las palabras correctas. Editar texto cambia
luego las palabras del escaneo con una fuente que coincide (vea Editar el texto propio del PDF).</p>
<h3 id="document-1">Censura</h3>
<p>La herramienta Censurar (marcar texto o área) (Shift+R) o Buscar y censurar
marcan zonas; Aplicar censuras quita de forma permanente lo que hay debajo. Un trazado vectorial que
toca una marca se quita más allá del cuadro. Al aplicarlas se eliminan los metadatos, los archivos adjuntos, el texto oculto
y los scripts, a menos que desactive esa opción. Revise el resultado antes de compartirlo.</p>
<h3 id="document-2">Encabezado y pie de página, números de página, Bates</h3>
<p>, <b>Marca de agua</b>,
<b>Comprimir (guardar una copia más pequeña)</b>, <b>Comparar documentos</b>, <b>Acoplar</b> (convertir las marcas en parte de la página).
Un encabezado, pie de página o marca de agua puede estar en cualquier idioma: árabe, persa o hebreo (escritos de derecha a
izquierda, con las letras unidas), chino, griego, ruso...; sus fuentes se incrustan en el PDF, y su
texto se copia y se busca tal como se escribió. Lo mismo vale para los nombres y notas que Comparar
documentos escribe en sus páginas y en su resumen.
La copia más pequeña conserva la protección con contraseña del documento (contraseña de apertura, permisos), o la
protección definida en Propiedades de seguridad y aún no guardada. Comprimir pregunta la calidad de imagen:
<b>Misma calidad (imágenes sin reducir)</b> conserva los píxeles de cada imagen tal como están, y las
otras tres (150, 100 y 72 ppp) bajan a esa resolución las imágenes más nítidas. Todas las opciones
recortan cada imagen a la parte que se ve: una imagen que se muestra solo en parte (una hoja escaneada
pegada en un recuadro, como podían serlo las capturas pegadas con versiones anteriores de KanzonasPDF) conserva solo los
píxeles del recuadro, copiados exactamente, así que la copia es más pequeña y se dibuja más rápido. Una
imagen que también usa una marca o un patrón se deja entera. Al terminar, el mensaje muestra los tamaños
antes y después y en qué se van los bytes de la copia: imágenes (las más grandes, con su tamaño en
píxeles y su resolución), fuentes, el dibujo y el texto de las páginas, adjuntos y todo lo demás, y
pregunta si abrir ahora la copia más pequeña.</p>
<h3 id="document-3">Guardar como PDF/A</h3>
<p class="where">Archivo &gt; <b>Guardar como PDF/A...</b></p>
<p>Guarda una copia de archivo
que cumple PDF/A-2b (ISO 19005-2, nivel B), la norma para conservar un documento legible y con el
mismo aspecto durante décadas, que a menudo piden los tribunales, las oficinas de gobierno y los
archivos. En la copia: todas las fuentes están incrustadas (una fuente estándar que no lo está, como
Helvetica, Times, Courier, Symbol y ZapfDingbats, o Arial, Times New Roman y Courier New, que se
muestran con ellas, se incrusta a partir de las copias propias de KanzonasPDF, las mismas fuentes
con que las muestra, así que el texto se ve y mide exactamente igual que antes); los colores
quedan definidos por un perfil de color (una intención de salida sRGB, y un perfil CMYK para los
colores CMYK); los metadatos dicen que es PDF/A, con el título, el autor, el asunto y las palabras
clave iguales en las propiedades del documento y en los metadatos XMP; no hay JavaScript ni
acciones que abran un programa, reproduzcan contenido multimedia o se ejecuten solas (los vínculos a
páginas y direcciones web se conservan); cada comentario y marca tiene su propia apariencia y está
configurado para imprimirse, y los ocultos se quitan (PDF/A muestra todas las anotaciones, así que
uno oculto aparecería); los campos de formulario quedan dibujados (en lugar de dejarlos al visor) y
pierden sus acciones; la configuración de capas recibe un nombre; las funciones de transferencia,
los modos de fusión desconocidos, el suavizado de imágenes ampliadas, la compresión LZW (también
la de las imágenes escritas dentro del contenido de una página) y las versiones de PDF posteriores a 1.7 se reemplazan por lo que PDF/A permite, sin cambiar el aspecto
de las páginas. Los <b>archivos adjuntos</b> se conservan: si todos son a su vez archivos PDF/A,
la copia es PDF/A-2b; si no, es PDF/A-3b, la parte de la norma que permite cualquier archivo
adjunto (cada uno queda entonces registrado como archivo asociado al documento, con su tipo).
Las <b>firmas digitales</b> se quitan (los campos quedan, vacíos): la copia es un archivo nuevo, en
el que no podrían ser válidas; firme la copia si necesita una firma. Un documento <b>protegido con
contraseña</b> no se puede guardar como PDF/A (un archivo de archivo debe abrirse sin contraseña):
quite primero su seguridad (Proteger &gt; Quitar seguridad). El nombre propuesto es el del
documento con _PDFA añadido. Como después de Guardar como, la pestaña muestra luego la copia (los
cambios sin guardar están en ella; el archivo original queda como estaba), y una ventana indica lo
que se cambió y enumera lo que no se pudo corregir, cada cosa con su página.</p>
<h3 id="document-4">Revisar PDF/A</h3>
<p>(Archivo &gt; <b>Revisar PDF/A...</b>) enumera lo que impide que el
documento, tal como está ahora, sea PDF/A, por tipo, cada cosa con su página (haga doble clic en
una línea para ir allí) y si Guardar como PDF/A lo corrige; un botón allí lo guarda como PDF/A.
Lo que no se puede corregir: una fuente que no está incrustada y no es una de las fuentes estándar
(vuelva a crear el PDF con sus fuentes incrustadas), una fuente estándar cuyos anchos de carácter
en el archivo difieren de los de la fuente estándar, una página de más de 200 pulgadas o de menos
de 3 puntos, PostScript, partes guardadas en otros archivos, una compresión poco común, un texto de
más de 32.767 bytes (un comentario muy largo) o instrucciones de dibujo anidadas a más de 28 niveles. Revisa los
requisitos comunes de PDF/A-2b (y de PDF/A-3b para un archivo que dice serlo), no todos: para una
validación formal, use <b>veraPDF</b>, gratuito, de la PDF Association (verapdf.org).</p>
<h3 id="document-5">Comparar documentos...</h3>
<p class="where">menú Documento, pestaña Páginas</p>
<p>Elija la revisión anterior (si está protegida con
contraseña, KanzonasPDF la pide) y luego
cómo comparar. <b>Texto, palabra por palabra</b> es para todo lo que se reacomoda (cartas,
especificaciones, permisos, informes): las palabras de ambos documentos se comparan en orden
de lectura, así que el texto que solo bajó una línea o una página no es un cambio. El resultado es una copia
de este documento con las palabras agregadas resaltadas en azul, una marca roja donde se quitaron palabras del
anterior (el comentario de la marca dice qué palabras) y un recuadro alrededor de cada
imagen que se agregó, se quitó o cambió de tamaño. Cada cambio es una marca cuyo comentario
dice qué cambió ("Antes: July 13  |  Ahora: draft"), que aparece en la Lista de marcas, y una página de resumen
al final los enumera todos; un cambio que se repite en todas las páginas (un encabezado) aparece una sola vez con sus
páginas. Un párrafo movido cuenta como quitado en un lugar y agregado en el otro; una página escaneada
sin capa de texto solo se compara como imagen (ejecute primero el OCR en ambos documentos para
comparar sus palabras). <b>Planos, superpuestos</b> es para planos y hojas: un documento nuevo
superpone los dos en cada página: rojo = solo en el anterior, azul = solo en este,
gris = sin cambios, con cada zona modificada encerrada en una nube y en la Lista de marcas. Si el
dibujo se movió en la hoja entre revisiones (se volvió a trazar con otro margen, por ejemplo), las
páginas se alinean primero, para que solo se vean los cambios reales; la parte superior de la página indica cuánto se
movió. Una revisión trazada en otro tamaño de papel (una hoja de 24x36 y su impresión en 11x17) se escala
primero al tamaño de la anterior, con cierta tolerancia para las líneas más gruesas que tiene una impresión reducida,
y la parte superior de la página lo indica. Dos impresiones del mismo dibujo no deberían mostrar entonces ningún
cambio; si un resultado tiene cambios por todas partes, los dos archivos no son el mismo dibujo a la
misma escala. El modo que conviene queda elegido automáticamente (texto cuando ambos documentos tienen una capa de texto
en la mayoría de las páginas); se puede elegir cualquiera de los dos.</p>
<h3 id="document-6">Quitar marcas de agua...</h3>
<p class="where">menú Documento</p>
<p>Quita las marcas de agua de la página actual, de todas las
páginas o de páginas como 1-3, 7. Encuentra las marcas de agua agregadas con Documento &gt; Marca de agua y las
agregadas por aplicaciones que las identifican como marcas de agua (Adobe Acrobat, PDF-XChange y otras), así como las
anotaciones de marca de agua. Ctrl+Z lo deshace. Una "marca de agua" que es solo texto normal o una imagen
de la página no se puede distinguir del resto de la página; quítela con Borrar contenido o
Editar objetos.</p>
<h3 id="document-7">Fondo...</h3>
<p class="where">menú Documento; pestaña Páginas, en la flecha junto a Encabezado y pie</p>
<p>Pone un <b>color sólido</b>, un <b>degradado</b>
(dos colores, de arriba abajo, de abajo arriba, de izquierda a derecha o en diagonal) o una <b>imagen</b> (Ajustar,
Rellenar, Estirar a la página o Centrar en su propio tamaño) detrás de todo lo que hay en la página, con la
opacidad que elija. Aplíquelo a la página actual, a todas las páginas o a páginas como 1-3, 7. Se guarda
en el archivo, así que todos lo ven, y no se toma como texto. Agregar un fondo a una página
que ya tiene uno lo reemplaza. <b>Quitar fondo...</b> lo quita de la página actual, de todas las páginas o de
las páginas que indique; Ctrl+Z deshace cualquiera de los dos. Un fondo no se puede ver a través de una página escaneada, porque
el escaneo es una imagen que cubre toda la página; para esas páginas use una Marca de agua.</p>
<h3 id="document-8">Exportar</h3>
<p class="where">Archivo &gt; Exportar a</p>
<p>Microsoft Word (.docx), Microsoft Excel (.xlsx),
Microsoft PowerPoint (.pptx), Dibujo de AutoCAD (.dxf), Imágenes (PNG), Imágenes (JPEG),
Texto sin formato (.txt). PowerPoint crea una diapositiva por página con una imagen de la página (para mostrarla
tal como se ve; el texto y los dibujos de una diapositiva no se pueden editar como texto y formas de PowerPoint).
Imágenes crea una imagen por página, con el nombre que elija más el número de
página (plano_p1.png, plano_p2.png...); si alguna ya existe, se le pregunta una vez antes de reemplazarlas.</p>


<h2 id="accessibility">Accesibilidad (etiquetas para lectores de pantalla)</h2>
<p>Las personas ciegas o con baja visión leen los PDF con lectores de pantalla, que siguen las
<b>etiquetas</b> del documento: su estructura (títulos, párrafos, listas, tablas, figuras), el
orden en que leerlas y las descripciones de las imágenes. Las leyes piden cada vez más PDF
accesibles (en EE. UU., el Título II de la ADA para los gobiernos estatales y locales y la Sección
508 para las agencias federales; en la UE, la Ley Europea de Accesibilidad); las normas a las que
remiten son WCAG 2.1 y, para PDF, <b>PDF/UA</b> (ISO 14289-1). Los comandos están en
<b>Documento &gt; Accesibilidad</b>; cada cambio es un paso que Ctrl+Z deshace, y las páginas se
ven exactamente igual que antes.</p>
<h3 id="accessibility-0">Comprobar accesibilidad...</h3>
<p>Enumera lo que impide que el documento, tal como está ahora,
sea accesible, por tipo (el documento, el contenido de las páginas y las etiquetas, los títulos,
listas, tablas y figuras, los vínculos y comentarios, los campos de formulario, las fuentes), cada
cosa con su página (haga doble clic en una línea para ir allí), la regla que incumple (la cláusula
de PDF/UA y la condición de fallo del <b>Protocolo Matterhorn</b>, la lista de comprobación de
PDF/UA de la PDF Association) y la corrección de aquí que la resuelve: seleccione la línea y haga
clic en <b>Corregir...</b>, y la comprobación se vuelve a ejecutar. Comprueba lo que un programa
puede comprobar: que esté etiquetado, con cada elemento de contenido etiquetado o marcado como
artefacto (decoración); el título y el idioma; las figuras y fórmulas con texto alternativo; las
tablas con celdas de encabezado que indican qué encabezan; los títulos que empiezan en H1 y no se
saltan ningún nivel; las listas y tablas construidas como dice PDF; los vínculos, campos de
formulario y comentarios etiquetados y descritos; el orden de tabulación; las fuentes incrustadas y
un texto que se lee como letras (Unicode); una seguridad que deja leer a los lectores de pantalla;
los marcadores en documentos de más de 20 páginas (su corrección, <b>Crear marcadores</b>, los
crea a partir de los títulos de las etiquetas en un documento etiquetado, si no a partir del aspecto
de los títulos, con la misma vista previa que Documento &gt; Herramientas de marcadores). El último grupo enumera lo que solo una persona
puede juzgar: que el orden de lectura tenga sentido, que el texto alternativo diga qué muestra cada
imagen, que los colores contrasten lo suficiente (WCAG pide 4,5:1, 3:1 para texto grande), que los
encabezados y pies de página sean artefactos, que el texto reconocido sea exacto. Para una
validación formal, use <b>PAC 2024</b> (gratuito, para Windows, pac.pdf-accessibility.org) o el
perfil PDF/UA de <b>veraPDF</b> (verapdf.org).</p>
<h3 id="accessibility-1">Etiquetar automáticamente...</h3>
<p>Da a un documento sin etiquetas sus etiquetas, creadas a
partir de lo que dibujan las páginas: <b>títulos</b> (líneas cortas más grandes o en negrita; sus
niveles se ordenan por tamaño en todo el documento, empezando en H1 y sin saltarse ninguno),
<b>párrafos</b>, <b>listas</b> (líneas que empiezan con una viñeta o un número como 1., a) o
(iv): la viñeta o el número como etiqueta del elemento), <b>tablas</b> dibujadas con líneas
alrededor de cada celda (su primera fila como encabezados de columna cuando se distingue: en
negrita, más grande, o palabras sobre números), <b>figuras</b> (imágenes; un escaneo con texto
reconocido encima es decoración, y se lee su texto), <b>vínculos</b> (con las palabras que cubren),
<b>campos de formulario</b> y <b>comentarios</b>; los <b>encabezados, pies y números de
página</b> (las mismas palabras arriba o abajo en muchas páginas) y las líneas, recuadros y otros
dibujos pasan a ser <b>artefactos</b> que los lectores de pantalla saltan. El <b>orden de
lectura</b> es de arriba abajo, con las columnas leídas una tras otra, de izquierda a derecha. Pide
el título y el idioma del documento (se definen a la vez). Es adecuado para composiciones
sencillas, y es prudente: lo que no puede reconocer con seguridad se etiqueta como párrafo. No
reconoce listas anidadas (se leen como una sola), tablas sin líneas o con celdas combinadas (se
leen como párrafos), pies de figura, notas al pie, fórmulas ni gráficos dibujados con líneas
(artefactos: descríbalos en el texto o en el texto alternativo de una figura). Un documento que ya
está etiquetado se deja como está. Una página cuyos caracteres no se pueden emparejar con sus
instrucciones de dibujo (una fuente poco común) se etiqueta como un solo párrafo, y la ventana del
final lo indica. Una página que ya tiene contenido marcado (un programa la etiquetó y después se
le quitaron las etiquetas, como hacen algunas herramientas) se etiqueta según ese marcado: cada
parte marcada, un elemento del tipo que nombra su marcado (un párrafo cuando no es uno estándar),
y lo demás como cualquier contenido agregado a una página etiquetada; la ventana indica qué
páginas. Después, describa las figuras (Texto alternativo) y ejecute Comprobar
accesibilidad.</p>
<h3 id="accessibility-2">Texto alternativo...</h3>
<p>Enumera las figuras del documento, cada una con su imagen: escriba
una descripción (qué muestra, o para qué está, en una o dos frases), o marque <b>Decorativa</b> en
una imagen que solo decora: pasa a ser un artefacto y sale de las etiquetas. A un documento sin
etiquetas se le ofrece primero Etiquetar automáticamente (las descripciones se guardan en las
etiquetas).</p>
<h3 id="accessibility-3">Orden de lectura...</h3>
<p>Muestra las etiquetas de la página actual numeradas en el orden en
que las leen los lectores de pantalla, cada una dibujada como un recuadro sobre una imagen de la
página: arrastre una etiqueta en la lista (o use Subir y Bajar) para cambiar el orden y pulse
Aceptar. Las etiquetas de secciones distintas del documento se quedan en sus secciones.</p>
<h3 id="accessibility-4">Título e idioma...</h3>
<p>El título que anuncian los lectores de pantalla, escrito en las
propiedades del documento y en los metadatos XMP, y mostrado en la barra de título de la ventana en
lugar del nombre del archivo; y el idioma del documento (English (United States), Español
(España)... o cualquier etiqueta de idioma escrita), que define la voz y la pronunciación. El idioma
propuesto es el de KanzonasPDF.</p>
<h3 id="accessibility-5">Información de los campos...</h3>
<p>El nombre que dicen los lectores de pantalla para cada
campo, propuesto a partir de las palabras justo a su izquierda o encima (si no, su nombre de campo
hecho legible): revíselos y corríjalos en la lista y pulse Aceptar.</p>
<h3 id="accessibility-6">Descripciones de vínculos...</h3>
<p>Lo que dicen los lectores de pantalla para cada vínculo,
propuesto a partir de las palabras que cubre, o si no de su dirección web o de la página a la que
lleva.</p>
<h3 id="accessibility-7">Orden de tabulación según las etiquetas</h3>
<p>En todas las páginas, Tab recorre los vínculos y
campos en el orden de las etiquetas.</p>
<h3 id="accessibility-8">Marcar como decorativo</h3>
<p>Las imágenes y formas seleccionadas con Editar objetos pasan a
ser artefactos (una imagen etiquetada sola como figura sale de las etiquetas). Una imagen etiquetada
junto con texto no se puede separar de él aquí.</p>
<h3 id="accessibility-9">Incrustar fuentes</h3>
<p>Incrusta las fuentes estándar que no lo están (Helvetica, Times,
Courier, Symbol, ZapfDingbats, y Arial, Times New Roman y Courier New, que se muestran con ellas) a
partir de las copias propias de KanzonasPDF, como hace Guardar como PDF/A, así que el texto se ve y
mide igual. Otras fuentes no se pueden incrustar después: vuelva a crear el PDF con sus fuentes
incrustadas.</p>
<h3 id="accessibility-10">Identificar como PDF/UA...</h3>
<p>Indica en los metadatos XMP del archivo que cumple PDF/UA-1;
hágalo cuando Comprobar accesibilidad no encuentre nada (si no, avisa).</p>

<p><b>Editar un documento etiquetado.</b> Cada edición mantiene las etiquetas al día con las
páginas, en el mismo paso de Ctrl+Z: el texto agregado, pegado o reescrito con
Editar texto se etiqueta (un párrafo, en el orden de lectura donde lo muestra la página; un
título, un elemento de lista o una celda de tabla reescritos siguen siendo lo que eran); una
imagen movida con Editar objetos o en el modo CAD, también a otra página, conserva su figura y
su texto alternativo, y una imagen pegada es una figura nueva (Comprobar accesibilidad pide su
descripción); las líneas y formas agregadas son artefactos; los marcados, vínculos y campos
agregados se etiquetan (la ventana emergente de una nota junto con su nota, descrita con el
texto de la nota, como pide la comprobación PDF/UA de veraPDF), y salen de las etiquetas al eliminarlos; las páginas duplicadas,
insertadas, reemplazadas (Reemplazar páginas: el dibujo nuevo se etiqueta de nuevo) o
eliminadas se llevan sus etiquetas; Encabezado y pie de página y los números Bates son
artefactos de paginación. Aplicar censuras (y el texto oculto de Sanear documento) quita
también el texto alternativo, el ActualText y la expansión del contenido etiquetado que toca
una marca, y las etiquetas del contenido quitado por completo, para que nada en las etiquetas
siga diciendo lo censurado. Cuando un archivo que cambió otro programa tiene etiquetas que no
concuerdan con sus páginas (contenido que ninguna etiqueta tiene, etiquetas de contenido que no
está, un árbol de padres que apunta mal), Comprobar accesibilidad lo dice y su corrección
<b>Reparar etiquetas</b> lo arregla.</p>
<p>Comprobar accesibilidad, Etiquetar automáticamente y Texto alternativo también están en la
pestaña Páginas, en la flecha del grupo Documento; la paleta de comandos (Ctrl+Shift+P) encuentra
todos estos por su nombre.</p>
<h2 id="batch">Procesamiento por lotes</h2>
<p><b>Herramientas &gt; Procesamiento por lotes...</b> (también en el menú Archivo) hace lo mismo
con muchos PDF a la vez: una oficina hace buscables 200 facturas escaneadas y las archiva como
PDF/A, un despacho de abogados pone números Bates a un conjunto de documentos de exhibición,
CONFIDENCIAL va en cada archivo de una carpeta, se acoplan las marcas de 40 planos, una carpeta
se reduce para enviarla por correo. No hace falta tener un documento abierto; la ventana
sigue abierta mientras usted trabaja.</p>
<h3 id="batch-0">Archivos</h3>
<p><b>Agregar archivos...</b>, <b>Agregar carpeta...</b> (sus PDF; marque
<b>Incluir subcarpetas</b> para los de estas también), o suelte archivos y carpetas en la lista.
La lista muestra las páginas de cada archivo ("protegido" si necesita contraseña para abrirse).
Los archivos se procesan en el orden de la lista: <b>Subir</b>, <b>Bajar</b> y <b>Ordenar por
nombre</b> lo cambian, y los números Bates y Combinar lo siguen. Un archivo abierto en una
pestaña se lee tal como se guardó por última vez. <b>Archivos protegidos con contraseña:</b>
<b>Pedir la contraseña</b> (se pide una vez: la contraseña se prueba primero en los siguientes
archivos protegidos, así que para un grupo que comparte una contraseña se pregunta una sola vez;
<b>Omitir este archivo</b> u <b>Omitir todos los archivos protegidos</b> los dejan fuera) u
<b>Omitirlos</b>. Un archivo que se abre pero no permite cambios necesita su contraseña de
permisos de la misma manera. Un archivo con firma digital se omite cuando un paso lo cambiaría
(la firma dejaría de ser válida).</p>
<h3 id="batch-1">Pasos</h3>
<p>Los <b>pasos</b> se hacen en el orden de la lista, cada uno con sus opciones (haga clic en
un paso para verlas; <b>Agregar paso</b>, <b>Quitar</b>, <b>Subir</b>, <b>Bajar</b>). Cada uno
hace exactamente lo que el comando del mismo nombre hace en un documento abierto: <b>Reconocer
texto (OCR)</b> (omite las páginas que ya tienen texto, salvo que lo desmarque; la precisión
como en la ventana de OCR; las páginas las lee el mismo OCR que Reconocer texto, en los mismos
trozos pequeños y con la misma memoria); <b>Guardar como PDF/A</b> (después de los pasos que cambian el
documento; solo Exportar y Combinar pueden ir después; un archivo protegido con contraseña
necesita antes Quitar contraseña); <b>Marca de agua</b> (texto o imagen); <b>Encabezado y pie
de página</b> (códigos {page} {pages} {date} {file} {bates}); <b>Números de página</b>;
<b>Numeración Bates</b> (prefijo, primer número, dígitos, posición: los números siguen de un
archivo al siguiente en el orden de la lista, así que el primer archivo empieza en el primer
número y cada uno de los siguientes donde terminó el anterior; un archivo que falla o se omite
no usa números, y el informe da el primer y el último número de cada archivo); <b>Acoplar
comentarios</b> (las marcas de censura aún no aplicadas siguen siendo marcas, salvo que elija
Aplicarlas primero); <b>Acoplar campos de formulario</b> (y, si lo marca, también comentarios
y marcas); <b>Aplicar censuras</b> (las marcas que ya tiene cada archivo, aplicadas
exactamente como Aplicar censuras: las palabras que marcó Buscar y censurar se quitan también
de los demás lugares del archivo, y no queda en el archivo nada de lo que había bajo una
marca, ni en el ActualText de un fragmento etiquetado, ni en la miniatura de la página, ni en
la copia privada de la página de un programa); <b>Buscar y censurar</b> (una lista de
palabras o frases, una por línea: cada aparición se marca, también en capas ocultas y donde
una página está recortada, y las marcas se aplican, y las palabras se quitan de campos,
notas, vínculos, marcadores, propiedades y los demás lugares del archivo, como nombres de
capas, direcciones web, datos de formularios y texto alternativo, como hacen Buscar y
censurar y Aplicar censuras; una palabra que solo está en esos lugares se quita de ahí. Con
<b>Quitar la información oculta</b> marcado (también en Aplicar censuras), los metadatos, los
archivos adjuntos, el texto oculto, los scripts y las marcas guardadas por completo fuera de sus páginas (vea Espacio
de trabajo) de cada archivo se quitan aunque no se haya encontrado nada que censurar; desmarcado, los archivos adjuntos se quedan y no se busca en
ellos, y el informe lo advierte.
Aplicar las censuras empieza marcado: los originales quedan como estaban y las copias
censuradas van a la carpeta de salida. El informe dice de cada archivo qué se quitó y de
dónde: las páginas, y cuántos de los demás lugares. Desmárquelo para solo marcarlas y
revisarlas: todavía no se quita nada, el informe lo dice ("todavía no se quitó nada: abra el
archivo y use Aplicar censuras"), y cada archivo que queda con marcas se llama con -marcado
al final, como informe-marcado.pdf, salvo que haya elegido un modelo de nombre propio);
<b>Sanear
documento</b> (las mismas opciones que Proteger &gt; Sanear documento); <b>Reducir tamaño del
archivo</b> (como Comprimir; un archivo que no quedaría más pequeño se deja como está);
<b>Girar páginas</b> (todas, impares, pares, horizontales o verticales, o una lista);
<b>Eliminar páginas en blanco</b> (páginas sin texto y casi sin tinta, como los reversos en
blanco de un escaneo a doble cara; una página con marcas, campos de formulario, un número de
página o unas pocas palabras escritas se conserva, un archivo nunca se queda sin páginas, y el
informe lista las páginas eliminadas: revíselas); <b>Agregar contraseña</b> y <b>Quitar
contraseña</b> (como Propiedades de seguridad; para quitar una contraseña de permisos,
escríbala); <b>Establecer propiedades del documento</b> (título, autor, asunto, palabras clave;
{name} es el nombre del archivo); <b>Exportar</b> (Word, Excel, PowerPoint, imágenes PNG o JPEG
o texto, hecho a partir del documento tal como lo dejaron los pasos anteriores, guardado junto
al PDF; debe ir después de Buscar y censurar y de Aplicar censuras, o la copia aún tendría las
palabras); <b>Combinar todo en un PDF</b> (el último paso: los archivos procesados en el orden
de la lista, con un marcador para cada uno; marque Guardar también cada archivo para
conservarlos también; un archivo omitido o con error no está en él y no usa números Bates; con
Buscar y censurar solo marcando, se llama Combinado-marcado). El PDF de cada archivo se escribe cuando los pasos cambian documentos; con solo pasos
Exportar, solo se escriben los archivos exportados.</p>
<h3 id="batch-2">Recetas</h3>
<p>Las <b>recetas</b> guardan una lista de pasos con sus opciones bajo un nombre: elija una en
<b>Receta</b>, <b>Guardar receta...</b> para conservar los pasos actuales, <b>Eliminar
receta</b> para quitar una de las suyas. Recetas ya hechas: <b>Hacer buscable (OCR)</b>,
<b>Archivar (OCR + PDF/A)</b>, <b>Confidencial (marca de agua + acoplar)</b>, <b>Numeración Bates
para producción</b> y <b>Reducir para correo electrónico</b>. Las contraseñas escritas en los
pasos nunca se guardan en una receta. Los últimos pasos y opciones de salida se recuerdan para
la próxima vez.</p>
<h3 id="batch-3">Salida</h3>
<p><b>Una carpeta "Procesados" junto a cada archivo</b> (lo predeterminado) o
<b>Esta carpeta</b>, donde <b>Conservar la estructura de carpetas</b> pone los archivos de las
subcarpetas de una carpeta en las mismas subcarpetas. <b>Nombre del archivo</b>: {name} (el
nombre del propio archivo), {n} (su número en la lista: 001, 002...), {date} (hoy) y {bates}
(su primer número Bates), como {name}_ocr. Un nombre es siempre un archivo de la carpeta de
salida: las barras, los dos puntos, .. y las letras de unidad pasan a formar parte del nombre,
los nombres de dispositivo de Windows (CON, NUL, LPT1...) llevan un _ delante, y un nombre
demasiado largo se acorta. <b>Si el archivo ya existe:</b> Preguntar
(Reemplazar, Reemplazar todo, Omitir, Omitir todos), Agregar un número (nombre (2).pdf),
Reemplazarlo u Omitir el archivo. Los resultados nunca reemplazan los archivos de los que se
hicieron, salvo que marque <b>Permitir reemplazar los archivos originales</b> (desmarcado cada
vez que se abre la ventana); dos archivos con el mismo nombre nunca se sobrescriben entre sí.
Una carpeta "Procesados" se deja fuera cuando se vuelve a agregar una carpeta, y también los
archivos de la carpeta de salida cuando está dentro de la carpeta agregada (los resultados de un
proceso anterior). Nunca se escribe nada fuera de la carpeta de salida: un archivo que ya está
ahí y es un vínculo se reemplaza, no se escribe a través de él, y una carpeta ahí que es un
vínculo a otro lugar se omite. También se omite un resultado cuyo archivo está abierto en una
pestaña (cierre la pestaña para reemplazarlo).</p>
<h3 id="batch-4">Ejecutar</h3>
<p>Muestra el avance del archivo en proceso y de todos los archivos.
<b>Cancelar</b> termina el archivo en proceso y luego se detiene; vuelva a hacer clic
(<b>Detener ya</b>) para detenerse de inmediato, dejando fuera ese archivo. Los resultados de un
archivo aparecen todos juntos o ninguno: nunca queda nada a medio escribir. Hay un solo
documento abierto a la vez y su memoria se libera antes del siguiente, así que un proceso largo
no usa más memoria a medida que avanza.</p>
<ul>
<li>El <b>informe</b> final lista cada archivo como Listo, Omitido o Con error, con el motivo
(una contraseña incorrecta, un archivo que no es PDF, un paso que no se pudo hacer) y lo que
escribió (después de censurar, una palabra que todavía se encuentra en el archivo aparece como
advertencia: revise ese archivo); <b>Guardar informe...</b> lo guarda como archivo CSV (se abre en Excel) o como texto.
<b>Informe...</b> lo vuelve a mostrar.</li>
</ul>

<h2 id="preferences">Preferencias</h2>
<h3 id="preferences-0">Archivo &gt; Preferencias...</h3>
<p>(Ctrl+K) reúne en una sola ventana las opciones que KanzonasPDF recuerda,
con las secciones enumeradas a la izquierda. Una opción que también tiene un comando de menú hace exactamente
lo mismo que ese comando, así que puede cambiarla en cualquiera de los dos lugares. <b>Aceptar</b> usa sus cambios y
cierra la ventana; <b>Aplicar</b> los usa de inmediato y deja la ventana abierta, para que pueda ver
el efecto y seguir ajustando; <b>Cancelar</b> la cierra sin los cambios hechos desde el último
Aplicar.</p>
<h3 id="preferences-1">General</h3>
<p>Tema (Igual que Windows, o Igual que el sistema en Linux y macOS; Claro, Oscuro), <b>Idioma</b> (Automático, el idioma de
Windows o del sistema; English; Español; Italiano: menús, mensajes y este manual; 简体中文, chino simplificado:
menús y mensajes, con este manual en inglés; Automático lo elige en un sistema en chino con caracteres simplificados; el cambio se ve la próxima vez que se
inicia KanzonasPDF), Cinta (en lugar de barras de herramientas), Mostrar nombres de grupo
en la cinta, Mostrar barra de menús, Mostrar etiquetas de texto en las barras de herramientas, Buscar actualizaciones automáticamente y, en Linux,
Agregar KanzonasPDF al menú de aplicaciones y abrir los PDF con él (vea KanzonasPDF en Linux).
También le indica dónde se guarda su configuración (la carpeta data en el modo portátil). Una opción guardada
que no se puede usar (editada a mano, por ejemplo) se reemplaza por su valor predeterminado. Si aun así una
impidiera que KanzonasPDF se inicie, se inicia con la configuración predeterminada, lo avisa y anota la
anterior en settings-before-reset.txt, en la carpeta de datos.</p>
<h3 id="preferences-2">Usted</h3>
<p>El Nombre del autor de las marcas (que se registra en las marcas nuevas y aparece en los sellos), y
Firmando como, la persona cuya firma e iniciales muestran las filas de abajo (Agregar... otra persona,
Cambiar nombre... a la elegida, o Quitar... a esa persona con su firma e iniciales guardadas, tras su PIN si
tiene uno; a la primera persona se le puede cambiar el nombre, pero no quitar; mientras no tenga nombre,
muestra el Nombre del autor), y
Configurar mi firma... / Configurar mis iniciales..., con la indicación de si cada una ya está guardada, y Cambiar PIN…
para definir, cambiar o quitar el PIN que las protege (deje vacío el PIN nuevo para quitarlo), y
el Ancho de la firma y el Ancho de las iniciales que se usan cuando hace clic para colocarlas, y el Formato de fecha
que escribe la herramienta Fecha.</p>
<h3 id="preferences-3">Estilos de marcas</h3>
<p>Elija una herramienta a la izquierda para definir sus colores predeterminados, el grosor de línea, el tamaño
de fuente, el relleno, la opacidad, etc., la misma configuración que muestra el panel de propiedades cuando esa herramienta está
activa. Restablecer valores predeterminados devuelve una herramienta a como venía en KanzonasPDF.</p>
<h3 id="preferences-4">Inicio y apertura</h3>
<p>Volver a abrir los documentos que estaban abiertos al cerrar
KanzonasPDF (desactivado de forma predeterminada; también funciona cuando un instalador cierra KanzonasPDF para
actualizarlo, o Windows lo cierra al apagarse o cerrar la sesión), si se debe preguntar antes de cerrar con varios documentos abiertos (activado
de forma predeterminada), el zoom con el que se abre un
documento (Ajustar al ancho de forma predeterminada; Ajustar página, la página entera en la ventana; Tamaño real; o el zoom que tenía
cuando lo cerró) y si se debe volver a abrir en la página donde estaba la última vez.</p>
<h3 id="preferences-5">Guardado</h3>
<p>Cada cuánto hacer copia de seguridad de los cambios sin guardar (cada 5 minutos de forma predeterminada; Desactivado lo
desactiva). Se guarda una copia de cada documento con cambios sin guardar en la carpeta de copias de seguridad y se elimina cuando
lo guarda o lo cierra. Si KanzonasPDF o el equipo se detienen inesperadamente, el siguiente inicio ofrece abrir
las copias. Cuando un instalador o el apagado de Windows (en Linux, cerrar sesión o apagar) cierran KanzonasPDF, no se puede preguntar nada, así que
los últimos cambios sin guardar de cada documento se escriben primero en su copia, y el siguiente inicio los ofrece
de la misma manera. Cada una se abre en una pestaña con el nombre de su archivo original seguido de "(recuperado)", marcada como
no guardada; Guardar pregunta dónde guardarla y ofrece el archivo original (o Sin título para un PDF que
nunca se guardó). Las copias ofrecidas permanecen en la carpeta de copias de seguridad (Abrir la carpeta de copias de
seguridad) durante 30 días. <b>Carpeta de copias de seguridad</b>: Cambiar… elige otra carpeta (si KanzonasPDF no puede
escribir allí, lo indica), Usar la predeterminada vuelve a la estándar (en la carpeta data en el modo
portátil). Las copias de seguridad de los documentos abiertos se mueven a la carpeta nueva; las copias recuperadas anteriores se quedan
en la antigua. No se hacen copias de seguridad de los documentos protegidos con contraseña, porque la copia no
tendría la contraseña.</p>
<h3 id="preferences-6">Medición</h3>
<p>Las unidades que se ofrecen para una página que aún no tiene escala, a qué se redondean los pies y las pulgadas
(de 1/2" a 1/64"; 1/16" de forma predeterminada) y los decimales para las demás unidades. Las etiquetas de
medición existentes se actualizan la próxima vez que las mueve o las edita.</p>
<h3 id="preferences-7">Mouse</h3>
<div>El modo del mouse (<b>Estándar</b>, <b>Mano</b> o <b>CAD</b>; la herramienta del modo es con la que
se inicia KanzonasPDF y a la que vuelve Escape) y las opciones de cada modo:
<ul>
<li>Estándar: Desplazar una página por paso de la rueda (activado), Movimiento libre de la página (desactivado).</li>
<li>Mano: Movimiento libre de la página (activado), Desplazar una página por paso de la rueda (activado).</li>
<li>CAD: La rueda acerca y aleja en el cursor (Ctrl+rueda desplaza), Cursor en cruz, Lienzo abierto alrededor de las
páginas, Selección por ventana (azul) y por captura (verde), Clic, mover, clic, sin mantener nunca el botón presionado:
recuadros de selección, pinzamientos, mover la selección, dibujar (desactivado: se arrastran), Mantenga presionado el
botón y arrastre para dibujar un lazo, Mostrar la pestaña CAD, Las letras escritas sobre el dibujo van a la línea de
comandos: todas activadas salvo el lazo (desactivado desde la 1.17: el modo CAD no mantiene presionado ningún botón salvo
que usted lo pida), y la última desactivada para quien usaba el mouse estilo CAD antes de la 1.5, así siguen
funcionando los atajos de una letra que usaba. Con Clic, mover, clic desactivado, el modo CAD arrastra como los otros
modos: presionar, arrastrar y soltar dibuja un recuadro de selección (o un lazo), mueve la selección, un pinzamiento o
una forma.</li>
<li>Clic central en un vínculo abre: Preguntar cada vez, Una pestaña nueva o La vista dividida (vea Desplazarse por el
documento).</li>
</ul>
La nota debajo de Desplazar una página por paso de la rueda indica cuándo se aplica: solo mientras la página entera cabe
en la ventana, como después de Ajustar página.</div>
<h3 id="preferences-8">Páginas y visualización</h3>
<p>Bloquear el orden de las páginas, Mostrar cuadros de comentario, Resaltar campos de formulario,
Modo nocturno (líneas blancas sobre negro), Mejorar líneas finas, Mostrar grosores de línea, Mostrar barra de escala, <b>Tamaño de página del nuevo PDF</b> (el tamaño y la
orientación que usa Archivo &gt; Nuevo PDF, o Preguntar cada vez),
y <b>Cuadrícula y ajuste</b>, todo en un solo lugar: el espaciado y las unidades de la cuadrícula, el intervalo de la línea
más oscura, Mostrar cuadrícula, Ajustar a la cuadrícula y Ajustar a objetos (la misma configuración que Ver &gt; Configuración de
cuadrícula...).</p>
<h3 id="preferences-9">Lectura</h3>
<p>La voz con la que lee Leer en voz alta (las voces instaladas en el equipo;
la lista se llena al abrirla) y su velocidad, con <b>Probar</b> para oírlas, y la velocidad del
Desplazamiento automático.</p>
<h3 id="preferences-10">OCR</h3>
<p>La precisión con la que empieza el cuadro de diálogo Reconocer texto.</p>
<ul>
<li>Los cambios se aplican cuando hace clic en Aceptar; Cancelar deja todo como estaba.</li>
</ul>

<h2 id="shortcuts">Métodos abreviados de teclado</h2>
<table border="1" cellpadding="3" cellspacing="0">
<tr><th>Tecla</th><th>Acción</th></tr>
<tr><td>V / H</td><td>Seleccionar / Mano</td></tr>
<tr><td>Barra espaciadora (mantenida) y arrastrar</td><td>Mover la página, con cualquier herramienta</td></tr>
<tr><td>Ctrl+E</td><td>Editar texto (clic: seleccionar el párrafo; doble clic: editarlo; Alt+doble clic: una línea; clic en un lugar vacío: texto nuevo)</td></tr>
<tr><td>Ctrl+B / Ctrl+I / Ctrl+U (al editar texto)</td><td>Negrita / Cursiva / Subrayado de las palabras seleccionadas</td></tr>
<tr><td>Ctrl+] / Ctrl+[ (al editar texto)</td><td>Texto más grande / más pequeño (las palabras seleccionadas, de un punto en un punto)</td></tr>
<tr><td>Ctrl+B (cuando no edita texto)</td><td>Agregar marcador en la vista actual</td></tr>
<tr><td>Ctrl+P</td><td>Imprimir (con vista previa)</td></tr>
<tr><td>Ctrl+N</td><td>Nuevo PDF (página en blanco)</td></tr>
<tr><td>Ctrl+W (o Ctrl+F4)</td><td>Cerrar pestaña (pregunta antes si tiene cambios sin guardar)</td></tr>
<tr><td>Ctrl+K</td><td>Preferencias</td></tr>
<tr><td>Ctrl+;</td><td>Fecha (la fecha de hoy donde hace clic)</td></tr>
<tr><td>Shift+O</td><td>Editar objetos (las imágenes y formas propias de la página)</td></tr>
<tr><td>Ctrl+Shift+H / U / X</td><td>Resaltado / Subrayado / Tachado</td></tr>
<tr><td>C / N / T / K</td><td>Comentario / Nota / Cuadro de texto / Llamada</td></tr>
<tr><td>B</td><td>Punto numerado</td></tr>
<tr><td>R / E / O / D / Y</td><td>Rectángulo / Elipse / Círculo / Nube / Polígono</td></tr>
<tr><td>L / A / Shift+L / P</td><td>Línea / Flecha / Polilínea / Lápiz</td></tr>
<tr><td>M / X</td><td>Sello / Borrador</td></tr>
<tr><td>G / I</td><td>Firma / Iniciales</td></tr>
<tr><td>Shift+M / Shift+A / Shift+C</td><td>Longitud / Área / Conteo</td></tr>
<tr><td>Shift+D</td><td>Cota</td></tr>
<tr><td>Shift+R</td><td>Censurar</td></tr>
<tr><td>Shift+E</td><td>Borrar contenido</td></tr>
<tr><td>Shift+P</td><td>Capturar área</td></tr>
<tr><td>Ctrl+rueda</td><td>Acercar o alejar alrededor del puntero (desplazarse hacia arriba y hacia abajo en el modo del mouse CAD)</td></tr>
<tr><td>Shift+rueda</td><td>Desplazarse a la izquierda y a la derecha</td></tr>
<tr><td>Shift (al dibujar)</td><td>Líneas a 45&deg;, cuadrados y círculos</td></tr>
<tr><td>Shift+clic (herramienta de dibujo)</td><td>Empezar una marca nueva encima de una existente</td></tr>
<tr><td>Ctrl+clic, Ctrl+arrastrar</td><td>Seleccionar varias marcas</td></tr>
<tr><td>Ctrl+clic en un vínculo (cualquier herramienta, cualquier modo del mouse)</td><td>Abrir el vínculo, también en una marca convertida en vínculo (un clic normal con la herramienta Mano)</td></tr>
<tr><td>Ctrl+clic central en un vínculo</td><td>Su lugar en una pestaña nueva (de solo lectura) o en la vista dividida (un clic central normal con la herramienta Mano)</td></tr>
<tr><td>Esc</td><td>Borrar la selección / soltar la herramienta (volver a la herramienta del modo del mouse: Mano, Seleccionar, o Editar objetos en el modo CAD) / cancelar un comando CAD o un recuadro de selección empezado</td></tr>
<tr><td>Supr</td><td>Eliminar lo seleccionado: las marcas, y en el modo CAD también los objetos del dibujo</td></tr>
<tr><td>Ctrl+C / Ctrl+X / Ctrl+V</td><td>Copiar / cortar / pegar (texto, marcas, imágenes, páginas; con Editar objetos, las imágenes, las formas y el texto propios de la página, a cualquier página o documento)</td></tr>
<tr><td>Ctrl+A</td><td>Seleccionar todo el texto de la página (todas las páginas en la lista de páginas)</td></tr>
<tr><td>Ctrl+D</td><td>Duplicar las marcas seleccionadas (con Editar objetos, el texto, las imágenes y las formas seleccionados; las páginas, en la lista de páginas)</td></tr>
<tr><td>Supr (en la lista de páginas)</td><td>Eliminar las páginas seleccionadas</td></tr>
<tr><td>Ctrl+L</td><td>Bloquear las marcas seleccionadas</td></tr>
<tr><td>Ctrl+Shift+G / Ctrl+Alt+G</td><td>Agrupar / Desagrupar las marcas seleccionadas, o las líneas, formas e imágenes de la página seleccionadas</td></tr>
<tr><td>Ctrl+Shift+] / Ctrl+] / Ctrl+[ / Ctrl+Shift+[</td><td>Al frente / adelante / atrás / al fondo</td></tr>
<tr><td>Izquierda / Derecha, Re Pág / Av Pág</td><td>Página anterior / siguiente</td></tr>
<tr><td>Inicio / Fin</td><td>Primera / última página</td></tr>
<tr><td>Ctrl+G</td><td>Ir a la página (el cuadro de página)</td></tr>
<tr><td>Tab / Shift+Tab</td><td>Campo de formulario siguiente / anterior (Espacio o Enter lo rellena)</td></tr>
<tr><td>Teclas de flecha (con algo seleccionado)</td><td>Moverlo 1 pt; con Shift, 10 pt; con Ctrl, 0.1 pt</td></tr>
<tr><td>Ctrl+Shift+Plus / Minus</td><td>Girar la página</td></tr>
<tr><td>Ctrl+Shift+Up / Down</td><td>Mover la página</td></tr>
<tr><td>Ctrl+2 / Ctrl+0 / Ctrl+1</td><td>Ajustar al ancho / ajustar página / tamaño real</td></tr>
<tr><td>Ctrl+F, Enter / F3, Shift+Enter / Shift+F3</td><td>Buscar, coincidencia siguiente, coincidencia anterior</td></tr>
<tr><td>Ctrl+H</td><td>Reemplazar texto</td></tr>
<tr><td>Ctrl+Shift+N</td><td>Mover pestaña a una nueva ventana</td></tr>
<tr><td>Alt+Down / Alt+Up</td><td>Comentario siguiente / anterior</td></tr>
<tr><td>Alt+Left / Alt+Right</td><td>Atrás / Adelante (donde estaba antes de un salto)</td></tr>
<tr><td>F1</td><td>Este manual</td></tr>
<tr><td>Ctrl+Shift+P</td><td>Paleta de comandos</td></tr>
<tr><td>Ctrl+F1</td><td>Contraer / expandir la cinta</td></tr>
<tr><td>Ctrl+Shift+M</td><td>Mostrar / ocultar la barra de menús (diseño con cinta)</td></tr>
<tr><td>F11</td><td>Activar / desactivar el modo del mouse CAD (al desactivarlo vuelve a Estándar o Mano, el que tenía)</td></tr>
<tr><td>Letras, Enter (modo CAD)</td><td>Escribir un comando en la línea de comandos (M Mover, CO Copiar, RO Girar...); Enter lo ejecuta y, con la línea vacía, repite el último. Los atajos de una sola letra de las herramientas no se aplican en el modo CAD (los de Shift y una letra, sí), salvo que Preferencias &gt; Mouse desactive escribir en la línea de comandos.</td></tr>
<tr><td>F12</td><td>Activar / desactivar el modo nocturno (líneas blancas sobre negro)</td></tr>
<tr><td>Ctrl+R</td><td>Activar / desactivar las reglas</td></tr>
<tr><td>Ctrl+Shift+L / F5</td><td>Pantalla completa (Escape sale) / Presentación</td></tr>
<tr><td>B / W / L (presentación)</td><td>Pantalla negra / pantalla blanca / puntero láser</td></tr>
<tr><td>Ctrl+5 / Ctrl+6 / Ctrl+7 / Ctrl+8</td><td>Una sola página / Continua / Dos páginas / Dos páginas continuas</td></tr>
<tr><td>Ctrl+4</td><td>Vista de lectura (el texto de la página recompuesto)</td></tr>
<tr><td>Ctrl+Shift+V / Ctrl+Shift+B</td><td>Leer en voz alta esta página / todo el documento</td></tr>
<tr><td>Ctrl+Shift+C / Ctrl+Shift+E</td><td>Pausar o reanudar / detener la lectura en voz alta</td></tr>
<tr><td>Ctrl+Shift+A</td><td>Desplazamiento automático (arriba / abajo: más lento / más rápido)</td></tr>
<tr><td>Mantener presionada la rueda + arrastrar</td><td>Desplazar (con cualquier herramienta)</td></tr>
<tr><td>Alt (al dibujar o arrastrar)</td><td>No ajustar</td></tr>
<tr><td>Mayús o Ctrl (al hacer clic en un punto de un comando CAD)</td><td>Justo en horizontal o en vertical respecto al punto anterior</td></tr>
<tr><td>F4 / F6 / F7 / F8 / F9 / F10</td><td>Páginas / Propiedades / Marcas / Caja de herramientas / Marcadores / Vista dividida</td></tr>
</table>
<p>Cambie cualquier método abreviado en Ver &gt; Métodos abreviados de teclado. Una tecla solo puede usarla un comando: si dos comandos comparten una, no se cambia nada hasta que lo corrija. Una tecla que usted asignó a un comando sigue siendo suya: un atajo nuevo que una versión posterior da a otro comando no se la quita (ese comando queda sin atajo; Restablecer todos los valores predeterminados se lo devuelve). <b>Restablecer todos los valores predeterminados</b> vuelve a poner los métodos abreviados originales de inmediato. Los cambios se aplican en todas las ventanas.</p>
"""
