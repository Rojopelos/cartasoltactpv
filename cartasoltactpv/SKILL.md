---
name: cartasoltactpv
description: Convertir cartas de restaurantes, bares y cervecerias desde texto, imagen, manuscrito, PDF, Word o listados BDP a Excel de importacion de soltac TPV. Ampliar y corregir cartas existentes aplicando esquema A-S, departamentos dados, formatos, orden alfabetico, codigos correlativos y etiquetas de botones de tres lineas de hasta siete caracteres. Usar al pedir programar una carta para soltac o importar articulos de BDP, no para clientes ni consultas SQL ajenas a cartas.
---

# cartasoltactpv

Version 1.14. Reglas consolidadas el 14-12-2026.

## Prioridad y alcance

Cumplir primero las indicaciones actuales de cada carta, despues su plantilla y datos, y despues estas reglas generales. No transformar excepciones, precios o correcciones de un cliente en normas para otros. Escribir la marca soltac siempre en minusculas. Comunicarse en español de forma breve.

## Procedimiento

1. Leer los origenes completos. Comparar paginas repetidas y contabilizar una sola vez una repeticion documental identica; no confundirla con articulos repetidos entre departamentos que el usuario pida conservar. Unir listados BDP de departamentos y proporciones por identificador original. Las proporciones corresponden a formatos; no es obligatorio conservar los codigos de origen en cartas nuevas. Para DOSCAR, leer [importaciones](references/importaciones.md).
2. Respetar los departamentos indicados: no inventar, separar, fusionar ni renombrar salvo orden, la regla permanente de unificacion singular/plural o la agrupacion de bebidas en cartas reducidas descrita abajo. Si hay uno solo, usarlo para todo lo indicado, incluidos aperitivos. No duplicar articulos por titulos paraguas como Tapeos.
3. Transcribir precios y significado. Distinguir ENS. GAMBAS (ensaladilla) de GAMBAS. No inventar precios, ingredientes, tamaños o variedades. Preguntar por dudas que bloqueen y avanzar con el resto.
4. Aplicar articulos y formatos segun el modo de venta. No dividir automaticamente alternativas unidas por y/o/barra: entender si son un boton conjunto o productos independientes. Si se enumeran sabores independientes bajo un precio comun, crear los articulos correspondientes. En bufet o botones directos expresos, conservar cada linea independiente y no agrupar en formatos.
5. Normalizar textos y preparar las etiquetas manualmente con criterio semantico.
6. Agrupar los departamentos segun el orden fijo de la seccion siguiente y ordenar los articulos A-Z dentro de cada uno, en español y sin distinguir tildes; conservar Ñ despues de N. Ordenar numeraciones naturalmente: 1, 2, 3, ..., 10, nunca 1, 10, 11, 2. Asignar codigos enteros globales correlativos desde 1 despues de ordenar, o desde el codigo inicial indicado por el usuario; no reiniciar por departamento. Repetir el mismo codigo en todos los formatos del articulo y mantenerlos juntos en orden logico. Si se pide una ampliacion aparte desde un codigo, entregar solo las altas desde ese codigo, sin alterar ni renumerar la carta anterior. Al ampliar una carta completa, ordenar y renumerar el resultado final salvo orden expresa de conservar identificadores.
7. Usar la habilidad de hojas de calculo disponible para crear o editar XLSX. Leer [columnas](references/columnas.md) y usar [plantilla A-S](assets/plantilla_soltac_A-S.csv). Preservar hojas y datos ajenos al alcance de una edicion. Entregar XLSX descargable; mostrar previa si la piden.
8. Aplicar el control final. Para nuevas normas generales, actualizar y guardar esta habilidad mediante el flujo de creacion de habilidades de la plataforma. No confundir una afirmacion de recuerdo con persistencia garantizada.

## Orden fijo de departamentos

En cartas con una oferta de bebidas reducida (por ejemplo, unas tres cervezas, un vino y los refrescos, como HUAPA), agrupar todas las bebidas en un unico departamento BEBIDAS, incluidos combinados o licores si los hay. Priorizar la accesibilidad para comandar con menos pulsaciones, sin subdividir por familias ni inventar un umbral numerico fijo. Esta regla prevalece sobre conservar departamentos de bebida separados y sobre el orden por familias siguiente, salvo que el usuario pida expresamente mantenerlos. Preservar precios y formatos autorizados, ordenar los articulos A-Z y renumerar sus referencias; no aplicarla a cartas extensas de bebidas.

Aplicar siempre esta prioridad a los departamentos existentes, salvo una instruccion expresa distinta para la carta actual. Omitir bloques ausentes; no crear departamentos ni encabezados paraguas para completar la lista.

1. REFRESCOS.
2. BEBIDAS.
3. CERVEZAS.
4. VINOS y sus departamentos especificos, incluidos blancos, riojas, cava o champagne.
5. Todos los departamentos de comida. Ordenar primero ENTRANTES, TAPAS FRIAS, TAPAS CALIENTES, MEDIAS RACIONES, RACIONES, CARNES y PESCADOS, en ese orden. Situar despues los demas departamentos de comida existentes, como DESAYUNOS, PANES, FRITOS, MONTADITOS, BURGUERS, COCINA CASERA, AVES o ESPECIALES, conservando su orden relativo de origen cuando no haya una prioridad mas concreta. Colocar POSTRES SIEMPRE al final de todo el bloque de comida, despues de cualquiera de esos departamentos, nunca antes de ellos. Normalmente sera el ultimo departamento de la carta, salvo que haya alcoholes, licores, combinados u otros bloques finales expresamente requeridos.
6. Bebidas alcoholicas: RON, GINEBRA, WHISKY y despues otros departamentos de alcohol como VODKA, LICORES o COMBINADOS, conservando el orden relativo de origen de los no enumerados. Situarlos despues de POSTRES cuando exista este departamento.
7. Todos los departamentos de BOTELLAS, juntos y despues de los alcoholes, nunca intercalados con las copas. Si estan separados por tipo, usar el mismo orden de familias: BOTELLA RON, BOTELLA GINEBRA, BOTELLA WHISKY y despues las demas.
8. Otros departamentos menos usuales, como VAPER/VAPERS y ENTRADAS, conservando su orden relativo de origen.

Unificar SIEMPRE los departamentos de la misma familia que solo difieran en singular/plural: POKE/POKES, BURRITO/BURRITOS, RON/RONES, etc. Esta es una regla general, no una excepcion de Muxo. Usar el nombre canonico indicado por el usuario; si no lo indica, conservar una denominacion ya existente y coherente en toda la carta. Para Muxo usar POKE y BURRITO. No crear dos departamentos por una diferencia gramatical ni pedir confirmacion para resolverla. No aplicar una eliminacion ciega de S ni fusionar familias distintas o departamentos de venta con INGREDIENTES. Unificar tambien las referencias en guias, reordenar articulos A-Z y renumerar codigos correlativos con todas sus referencias, sin cambiar precios, formatos ni etiquetas.

Reconocer equivalencias claras de nombres ya dados (FRIO para TAPAS FRIAS, CALIENTE para TAPAS CALIENTES) solo para ordenarlos, sin renombrarlos ni fusionarlos por esa equivalencia. Conservar el orden relativo de origen en empates o departamentos de la misma prioridad sin orden mas concreto.

## Descripciones

- Usar MAYUSCULAS, sin tildes en vocales, conservando Ñ. Quitar diacriticos de vocales.
- Eliminar AL, CON, Y y otros conectores prescindibles cuando no cambie el significado. Conservar SIN. No eliminar fragmentos dentro de palabras o marcas.
- Abreviar palabras largas de forma comprensible: ENS., MONT., TORT., SOL., SOLOMIL. No perder identidad ni diferencias de sabor o producto.
- Para CERVEZA SIN ALCOHOL TOSTADA usar la descripcion CERVE. SIN TOSTADA; para CRUZCAMPO SIN GLUTEN usar CRUZC. SIN GLUTEN. Aplicar estas abreviaciones junto con sus etiquetas especificas de P-R.
- Usar solo el nombre principal, sin proporcion cuando esta aparece en FORMATO. Distinguir MONT. JAMON del plato JAMON si hace falta.
- Si el usuario pide nombres numerados, usar exactamente la numeracion o prefijo solicitado en DESCRIPCION y botones. Distinguir el numero comercial del CODIGO de importacion. Guardar la equivalencia numero/receta en una referencia, sin sustituir el nombre numerado por ingredientes.
- Normalizar esta gama como COCA COLA, COLA ZERO y COLA ZERO ZERO. Conservar COCA COLA para la normal; sustituir COCA COLA ZERO por COLA ZERO y COCA COLA ZERO ZERO por COLA ZERO ZERO. En botones usar COCA / COLA, COLA / ZERO y COLA / ZERO / ZERO, respectivamente. Reordenar y renumerar si el cambio de nombre altera el orden alfabetico.

## Formatos

- No superar NUNCA 8 formatos por articulo. Si las opciones exceden ocho, dividirlas en articulos con agrupaciones comprensibles y sin perder opciones ni precios. Separar, por ejemplo, MEDIA TOSTADA / MEDIA TOSTADA PREMIUM y TOSTADA ENTERA / TOSTADA ENTERA PREMIUM, conservando el precio particular de cada relleno. No imponer este diseño a cartas que no lo necesiten. Comprobar el limite tambien al combinar tamaños, pastas, salsas u otros ejes; no desarrollar combinaciones ausentes del origen.
- No crear formatos para alcoholes destilados y licores (RON, GINEBRA, WHISKY, VODKA, etc.), incluidas sus marcas y articulos en COMBINADOS, salvo indicacion expresa del usuario. Dejar L:O vacias y poner el precio base en D. Esta regla tiene prioridad sobre la agrupacion general de proporciones; no extenderla a vinos o cervezas.
- Si un energetico cambia el precio de un alcohol o combinado, conservar el precio base sin crear formatos ni variantes adicionales. Advertirlo en el resumen final, indicando los articulos afectados y el suplemento o precio con energetico que conste en el origen; no inventar el recargo ni configurarlo automaticamente. Si falta su importe, señalarlo como pendiente en ese resumen.
- Si un articulo tiene varias proporciones diferenciadas: mismo codigo y descripcion, D=PVP1=0, L=FORMATO y M=PVP1 FORMATO con su precio.
- Usar siempre TAPA (tapa), MED. (media), RAC. (racion), C. (copa), BOT. (botella). Conservar otros tamaños expresos como CORTADA y CAÑON.
- Conservar PLATO o gramajes como 120 GR / 250 GR cuando el usuario lo indique; no convertir un peso en media/racion ni confundir MEDIA CONCHA con una proporcion de venta. Una excepcion de nomenclatura para un cliente no sustituye los valores predeterminados.
- Usar siempre PQ. para PEQUEÑO, MD. para MEDIANO y GR. para GRANDE, exclusivamente en L=FORMATO; aplicar tambien al actualizar cartas existentes. Mantener este orden de tamaños cuando esten presentes. No confundir MD. (tamaño mediano) con MED. (media racion). No cambiar estas palabras dentro de descripciones, departamentos, ingredientes ni etiquetas ni crear tamaños ausentes del origen.
- Aplicar como regla permanente, exclusivamente en L=FORMATO, las sustituciones exactas T. → TAPA, 1/2 → MED. y R. → RAC. Normalizar tambien esos formatos al importar cartas anteriores o listados BDP. No extender estas sustituciones a DESCRIPCION, departamentos, etiquetas P-R ni otros textos; no sustituir fragmentos dentro de palabras. Mantener precios, codigos y orden de las filas en cambios limitados a esta nomenclatura.
- No repetir el articulo en FORMATO: ENS. GAMBAS / TAPA; TINTO VERANO / LIMON.
- Si solo hay una presentacion, dejar L:O vacias y poner el precio en D. No crear un formato unico BOT. o C.
- Se puede agrupar cerveza de barril como CERVEZA / CORTADA y CERVEZA / CAÑON, salvo instrucciones de botones directos.
- Para TINTO VERANO el esquema habitual es LIMON, BLANCA, NARANJA y COLA, las dos ultimas con un euro mas sobre el precio base. Aplicarlo cuando se requiera ese esquema con precio base; no inventar variantes en listas de botones directos.
- No reutilizar precios de otras cartas. Leer [casos](references/casos.md) para limites y excepciones.
- En variantes con suplemento explicito, sumar solo a las variantes afectadas (por ejemplo tortellone +2 EUR). No trasladar un suplemento de gratinado, una disponibilidad sin gluten o una salsa a todos los articulos por proximidad visual. Confirmar el alcance cuando no este claro. Preguntar por variedades no enumeradas, como «Coca colas», en lugar de inventar Zero/Zero Zero.

## Menus y componentes de packs

- Distinguir el articulo que cobra el menu de los componentes elegibles. Cuando se solicite preparar sus componentes, crear cada opcion concreta como articulo independiente a cero y sin formatos, sin prefijos SIN/EXTRA; incluir bebidas, guarniciones o regalo si forman parte del pack solicitado. Respetar el departamento y codigo inicial indicados. No reutilizar precios de venta sueltos para esos componentes.
- Revisar primeros, segundos, bebidas e inclusiones antes de dar por completa la lista. Guardar grupos de eleccion y cantidades en una guia; no afirmar que un pack esta configurado por haber generado un Excel. Si solo se entrega el boton del menu, advertir que sus componentes quedan pendientes.
- Conservar menus, cubos, ofertas y frituras anunciados como productos de precio total cuando se pidan botones directos. Separar articulos o usar formatos segun la instruccion concreta, sin duplicar automaticamente todos sus ingredientes como venta suelta.
- Distinguir tachaduras de eliminacion y correcciones de precio; confirmar promociones o importes cuya vigencia resulte ambigua antes de incorporarlos.

## Cartas configurables de fast food, pizzas, pokes y burritos

- Distinguir productos terminados de sus ingredientes y opciones. Crear solo los productos concretos anunciados, no articulos de venta por cada frase de una receta, instruccion o titulo publicitario.
- Aplicar tamaños expresos a los productos que los vendan, escribiendo PQ. (pequeño), MD. (mediano) y GR. (grande) en FORMATO; no confundir MD. con MED. de media racion. Mantener mismo codigo por producto y ordenar tamaños de menor a mayor.
- Para «CREA TU...» destinado a un pack de soltac, seguir el precio base indicado por el usuario y omitir formatos cuando lo ordene, aunque el folleto muestre otros tamaños o precios. No afirmar que el pack esta configurado por haber creado sus articulos.
- Si se solicitan ingredientes auxiliares, crear los departamentos indicados por familia (por ejemplo INGREDIENTES POKE e INGREDIENTES BURRITOS); crear otros solo cuando se autoricen y aporten una agrupacion necesaria. Aplicar tambien la unificacion singular/plural a departamentos de ingredientes equivalentes, sin mezclar ingredientes con productos de venta.
- Recopilar ingredientes de TODAS las caras: bases, salsas, toppings, proteinas y acabados de recetas, ademas del listado «crea tu». Incluir ingredientes que solo aparezcan en una receta; distinguir variantes reales como tofu/tofu ahumado, atun/atun en conserva y sesamo/sesamo verde. No inferir ingredientes no escritos ni desarrollar todas las combinaciones posibles.
- Deduplicar un ingrediente dentro de cada departamento; repetirlo con codigo propio en cada familia que lo necesite. Unificar solo sinonimos claros y conservar variantes dudosas. Registrar equivalencias utiles en una guia si evita perder significado.
- Mantener independientes los modificadores de familias con tarifas distintas, aunque el ingrediente tenga el mismo nombre: EXTRA POLLO de ensaladas y EXTRA POLLO de pizzas pueden tener precios y codigos diferentes. Usar los suplementos de su seccion, sin cruzarlos entre familias.
- Para ingredientes sueltos, crear por defecto dos articulos independientes por ingrediente: SIN [INGREDIENTE] con PVP1=0 y EXTRA [INGREDIENTE] con el suplemento indicado. No crear ademas el ingrediente sin prefijo ni usar formatos para SIN/EXTRA. Omitir los titulos de grupo (Salsa, Topping, Proteinas, etc.) como articulos o departamentos: usarlos solo para asignar a cada EXTRA el precio de su grupo. Conservar palabras que sean parte del ingrediente, como SALSA ROSA, y no inventar suplementos ausentes. Respetar cualquier encargo expreso de solo ingredientes sin precio o componentes de pack.
- Para ingredientes solicitados «sin precio», usar PVP1=0 numerico y dejar formatos, compra y stocks vacios salvo dato. No trasladar a estos ingredientes los suplementos impresos. Conservar los suplementos y limites de seleccion para preparar el pack, en una guia separada si resulta util; no inventar su configuracion ni aplicar recargos generales de otra carta.
- Mantener complementos, postres y bebidas como productos de venta con sus precios. No inventar sabores de COLAS/FANTAS ni cantidades o unidades ausentes. Extraer sabores independientes solo cuando esten escritos.
- Reconciliar por separado productos de venta, filas de tamaño e ingredientes por familia. Verificar que ningun ingrediente aparezca accidentalmente como producto cobrado.
- Leer el [caso de carta configurable](references/configurables.md) cuando se trabaje con este tipo de folleto.

## Etiquetas P-R

- Rellenar Descripcion L1, L2 y L3: maximo **7 caracteres por celda contando espacios y signos**, no exactamente siete. Permitir letras mayusculas, numeros, Ñ, espacios y signos +, - y punto. No usar tildes, apostrofes, barras ni parentesis en estas columnas.
- Aprovechar hasta tres lineas con palabras completas o divisiones silabicas naturales antes que abreviaturas excesivas. No cortar mecanicamente cada siete caracteres.
- Evitar fragmentos feos, malsonantes o engañosos: ENSALA / DILLA, nunca ENSA / LADILLA.
- Usar MONT. / BARBA / COA (o MONT. / BAR / BACOA), CORO / NITA y SALCHI. en lugar de SALCH.
- Mantener CERVEZA completa en las etiquetas: tiene siete letras y no suele necesitar recorte, salvo casos extremos de espacio. Para CERVEZA SIN ALCOHOL TOSTADA usar L1=CERVEZA, L2=SIN, L3=TOSTADA. Para CRUZCAMPO SIN GLUTEN usar L1=CRUZCAM, L2=SIN, L3=GLUTEN. Las barras de estos ejemplos solo separan lineas; no escribirlas en las celdas.
- Para SOLOMIL. RELLENO usar SOLO / MILLO / RELLENO; no recuperar ingredientes eliminados expresamente por el usuario.
- Conservar variantes esenciales como ZERO, 00, SIN AZUCAR y sabor. Dejar lineas innecesarias vacias; no rellenar con espacios.
- Repetir las etiquetas del articulo en sus filas de formato; no añadir el formato a las etiquetas principales.
- Incluir siempre S=Descripcion Bajo Boton y dejarla vacia salvo orden.

## Control final

- Ejecutar `python3 scripts/validar_carta.py archivo.xlsx --inicio N`, con el primer codigo real. Resolver los errores de estructura, precios, etiquetas y limite de formatos antes de entregar. Este control no sustituye la reconciliacion con el origen ni la revision visual.
- Verificar como maximo 8 formatos por codigo, altas separadas desde el codigo pedido y correspondencia entre numeros comerciales y referencias de importacion.
- Verificar que POSTRES cierre todo el bloque de comida: ningun otro departamento de comida debe quedar despues. Los departamentos de alcoholes, licores y combinados van a continuacion cuando existan, salvo orden expresa distinta.
- En ingredientes sueltos, reconciliar dos articulos por ingrediente (SIN a cero y EXTRA al suplemento correspondiente), sin botones por los titulos de grupo; respetar excepciones expresas para componentes sin precio.
- Comprobar que los alcoholes destilados y licores no tengan formatos salvo autorizacion expresa, y que cualquier diferencia de precio por energeticos figure en el resumen final.
- Reconciliar articulos, variantes y precios con el origen; no omitir ni duplicar.
- Comprobar que no queden departamentos duplicados solo por singular/plural y que todas las referencias a departamentos y codigos coincidan tras la unificacion.
- Comprobar en L=FORMATO que tapa/media/racion usen TAPA/MED./RAC., sin conservar T., 1/2 ni R. En cambios solo de nomenclatura, verificar que las demas columnas permanezcan identicas.
- Comprobar en L=FORMATO que los tamaños pequeño/mediano/grande usen PQ./MD./GR., sin conservar PEQUEÑO/MEDIANO/GRANDE. Mantener sus precios y no aplicar la sustitucion fuera de FORMATO.
- Verificar columnas A-S en orden, numeros tipados y precios en D o M. Usar IMPUESTO=10 como convencion acordada salvo indicacion diferente, sin presentarlo como criterio fiscal universal.
- Verificar departamentos contiguos y en el orden fijo acordado, articulos A-Z dentro de cada departamento y codigos correlativos con repeticion solo para formatos. Comprobar que todos los departamentos de botellas queden despues de los de bebidas alcoholicas.
- Verificar mayusculas, ausencia de tildes y conectores prescindibles en textos producidos. En modificaciones puntuales preservar datos ajenos al alcance salvo que se pida normalizar toda la carta.
- Medir TODAS las etiquetas P:R: <=7 caracteres admitidos; revisar visualmente significado, cortes y variantes. Comprobar S vacia.
- En ediciones comprobar que ordenar y renumerar no altere precios, formatos ni otros datos.
