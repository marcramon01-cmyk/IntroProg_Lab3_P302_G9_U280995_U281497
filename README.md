# Introducció a la Programació Lab 2  

# Equip i contribucions
Encara que la majoria de coses les hem fet consultant-nos l'un al altre constantment, aqui desglossarem més concretament el que hem fet cadascun. No apuntem les funcions reutilitzades del Lab 2, només les que hem creat / adaptat en aquest lab.
### Integrant 1: Marc Ramon Diaz (u280995): 
- Funcions `create_board()`, `get_free_row()`, `is_board_full()`, `check_winner()`, `get_valid_columns()`, `choose_dumb_move()`, `choose_smart_move()`
- 1/2 Informe
### Integrant 2: Iker Vidal Miró (u281497): 
- Funcions `get_config()`, `change_colors()`, `show_message()` `apply_move()`
- Estructura del bucle `main()`
- 1/2 Informe 


# Visió general del projecte
L'objectiu del projecte és col·locar 4 fitxes consecutives del mateix color en una mateixa línia, que pot ser tan horitzontal com vertical com diagonal. El nostre joc presenta dues  modalitats: jugar contra  un altre jugador o contra la màquina (amb diferents dificultats: bàsic i intel·ligent).

El codi s’organitza separant la lògica del joc de la representació gràfica. La lògica es representa en una matriu 6x7 (a la variable `board`) i la vista funciona amb la llibreria `pygame`. 

El joc comença a `main()` cridant `get_config()` per demanar a l’usuari la configuració desitjada. A continuació, es crea el tauler buit amb la funció `create_board()`, es decideix a l’atzar qui comença (`randint(1,2)`) i s’inicialitza la finestra del joc. Dins del bucle principal `while running`, `main()` gestiona els clics del ratolí i comprova cada jugada amb `apply_move()`, alternant torns, i mostra el resultat amb `show_message()`

Les dades principals com `board`, `current_player`, `vs_machine`, `smart_ai` i `colors` es defineixen dins de `main()` i es transmeten entre funcions mitjançant paràmetres i variables de retorn, sense dependre de variables globals.

# Implementació de decisions importants
La implementació de decisions importants del nostre treball es podria dividir en 4 seccions: una part inicial de configuració, una altre de la lògica del taulell, una altra de l'estratègia de la màquina i, finalment, el bucle `main()` que controla tot el funcionament del joc.

Abans de tot, ens agradaria destacar la implementació de funcions reutilitzades del Lab 2, que van ser:  
`get_config()`, `ask_yes_no()`, `read_int_in_range_w_default`, `change_colors`, `read_color`, `show_message`.  
Això ens va estalviar molt temps, ja que la majoria de funcions de configuració no vam haver de tornar a fer-les i simplement vam canviar alguna línia i vam adaptar-les a les variables del connecta 4. Ara explicarem només les funcions que vam modificar del Lab 2:

### Funció `get_config()` (Adaptació)
Aquesta funció s'executa al principi del programa i, primerament, pregunta si vol jugar contra un altre jugador o la màquina. En cas que el jugador seleccioni la màquina, es pregunta si vol utilitzar la dificultat aleatòria o intel·ligent. Finalment, pregunta si vol canviar els colors de les fitxes. Aquesta funció recull els valors personalitzats per l'usuari a través de la funció `read_int_in_range_w_default` i els assigna pel joc. Els colors els assigna a través de la funció `change_colors`. Retorna tots aquests paràmetres perquè els utilitzi `main()`.

### Funció `change_colors()` (Adaptació)
Aquesta funció és la segona i última que demana inputs a l'usuari i serveix per escollir el color de les fitxes dels dos jugadors. També s'executa al principi del programa. De nou li dona la opció d'escollir o no canviar els colors.
Si escull que sí, la funció crida a una altra funció `read_color` per preguntar els colors. Una altra vegada utilitza les funcions `ask_yes_no` i `read_int_in_range_w_default`. Retorna els dos colors de les fitxes.

Les dues funcions es basen en preguntar inputs amb les funcions `ask_yes_no` i `read_int_in_range_w_default`, que retornen un booleà i comproven que el valor estigui dins de l'interval permès, respectivament. D'aquesta manera i reutilitzant aquestes funcions, queda un codi net i sense línies de més innecessàries.

### Funció `show_message()` (Adaptació)
Aquesta funció ha sigut la que més complicacions hem tingut per adaptar al nostre programa (que explicarem a la part de [Problemes i solucions](https://github.com/marcramon01-cmyk/IntroProg_Lab3_P302_G9_U280995_U281497/tree/main#adaptaci%C3%B3-de-show_message-per-mostrar-salts-de-l%C3%ADnia)). La nova part és que es poden posar salts de línia en els missatges. Hem utilitzat `show_message` per mostrar un missatge quan s'acaba la partida. Mostra:  
`Game Over. Guanya el jugador ()` depenent del jugador que guanyi, o:  
`Game Over. Empat!` si detecta un empat. 


## Funcionament principal
Pel que fa la part inicial, es crida `get_config()` per a que l'usuari esculli com vol jugar, és a dir, si vol jugar contra màquina o jugador. Si escull màquina, ha de especificar si vol el nivell bàsic o intel·ligent, que aquest si segueix una estratègia. De la mateixa manera amb la funció `change_colors()` perquè els jugadors puguin personalitzar els colors de les seves fitxes.

Pel que fa la part lògica, hem desenvolupat `get_free_row()`, que recorre una columna des de baix cap amunt i retorna la primera fila disponible. Gràcies a això, podem simular la gravetat del joc, ja que les fitxes sempre cauen a la posició lliure més baixa. Si la columna està plena, retorna `-1`.  

Ara bé, per detectar els empats hem creat `is_board_full()`, que comprova si la fila superior està completament ocupada. En cas que sigui així, significa que ja no es poden introduir més fitxes.  

Per últim, la funció més important d'aquest apartat és `check_winner()`, que comprova si un jugador té quatre fitxes consecutives, és a dir, que ha guanyat. Per fer-ho, recorre el tauler i comprova les quatre direccions possibles: horitzontal, vertical, diagonal ascendent i diagonal descendent. Si troba una combinació de quatre fitxes del mateix jugador, retorna `True`; en cas contrari, retorna `False`.

Pel que fa la part d'estratègia de la màquina, hem implementat dues estratègies diferents que pugui escollir l'usuari en funció de la dificultat que vulgui. La primera és `choose_dumb_move()` que selecciona una columna aleatòria d'entre totes les que tenen un espai (a 0), i per arribar a obtenir aquestes columnes hem utilitzat `get_valid_columns()` que al recorrer el taulell descarta les que estiguin plenes. La segona estratègia és `choose_smart_move()` que segueix una estratègia basada en 4 prioritats: guanyar immediatament (comprova si hi ha un espai on al introduir una fitxa aconseguiria el 4 en ratlla), bloquejar l'oponent (si un humà pot guanyar en el següent moviment, aquesta intenta bloquejar-lo ocupant aquell espai), evitar regalar la victòria (simula moviments i evita errors que podrien fer guanyar a l'humà), i, finalment, prioritzar el centre (estableix un ordre de preferència en columnes centrals sobre les laterals). 

Finalment, pel que fa al bucle `main()`, s'encarrega de coordinar gairebé tota la partida. Primer obté la configuració de l'usuari, crea el tauler i decideix aleatòriament quin jugador comença. Després inicialitza Pygame i dibuixa el tauler.
Durant el bucle principal, el programa espera els esdeveniments de l'usuari. Quan es fa clic amb el ratolí a la franja superior, el programa identifica la columna seleccionada i intenta aplicar-hi una fitxa.
Per simplificar aquesta part, hem creat la funció `apply_move()`. Aquesta funció veu si la columna té un espai, llavors col·loca la fitxa a la matriu, després actualitza la representació visual del programa i, finalment, comprova si el moviment ha provocat una victòria o un empat. La funció retorna dos valors booleans: un valor que indica si el moviment és vàlid (`True`) i un segon valor que indica si la partida ha acabat (`False`).
Quan la partida és contra una altra persona, el programa alterna torns entre els dos jugadors. En canvi, quan el programa juga contra la màquina, després de cada moviment vàlid del jugador humà, el programa calcula i executa automàticament la jugada de la màquina segons el nivell de dificultat escollit.
Per últim, quan el programa detecta si a la partida s'ha guanyat o empatat, el programa atura la partida i mostra un missatge corresponent.

# Problemes i solucions
Durant el desenvolupament del joc ens hem trobat amb diversos problemes concrets, tant en la part gràfica com en la lògica del joc i la màquina:

### Adaptació de `show_message()` per mostrar salts de línia
Com hem comentat anteriorment, aquesta ha sigut una de les funcions que més ens ha costat implementar. Quan volíem mostrar missatges llargs com `Game Over! Ha guanyat el jugador 1`, el text no cabia bé en una sola línia. Per posar-lo en línies separades vam provar a posar el text amb el caràcter `\n`, però pygame no l'interpreta automàticament. Vam fer una recerca per trobar una solució. Per solucionar-ho, vam dividir el missatge en una llista de línies amb `message.split("\n")`, vam calcular l'alçada total del bloc i vam centrar cada línia individualment.

### Bloqueig inicial quan comença la màquina
Com el bucle principal `main()` utilitza `pygame.event.wait()`, el programa queda aturat fins que arribi un clic del ratolí. Si l'atzar decidia que començava la màquina, aquesta no tirava fins que l'usuari feia clic. Ho vam solucionar utilitzant la comprovació `if vs_machine and current_player == 2:` just abans d'entrar al bucle principal. Això fa que la màquina executi el seu primer moviment i passi el torn al jugador 1, aleshores entra en el bucle `while running`.

### Alteració del tauler real durant les simulacions de `choose_smart_move()`
Per saber si la màquina podia guanyar, bloquejar l'altre jugador o que no fos molt fàcil guanyar-la, provàvem de col·locar fitxes temporalment dins de la matriu `board`. Si ens oblidàvem de netejar la posició provada, el tauler real quedava modificat amb fitxes que no s'havien tirat. La solució va ser assegurar-nos de restaurar sempre la casella a `0` immediatament després de cridar `check_winner()`

### Control dels límits de la matriu a `check_winner()`
A l'hora de comprovar les quatre direccions possibles, era molt fàcil sortir dels límits de la matriu i això provocava un `IndexError` en restar posicions a la fila. Ho vam resoldre ajustant estrictament els rangs dels bucles `for`:  
`cols - 3` per a les columnes, `rows-3` per a la vertical i diagonal descendent i `range(3,rows)` per a la diagonal ascendent.



# Testing
A l'hora de fer el "testing" del codi, hem provat les diferents parts de manera separada i també hem realitzat partides completes per després anar modificant codi, molts cops a l'estil de prova i error; les proves principals han estat:`create_board()`, `check_winner()`,`apply_move()` L'estratègia de la màquina ha sigut la que més hem hagut de provar al Visual Studio Code, ja que costava interpretar com anava cada cosa.

També, per si de cas, hem tornat a fer proves amb les funcions de configuració reutilitzades com `get_config`, `read_int_in_range_w_default`, `read_color` introduint valors fora de l'interval, negatius o caràcters diferents. Així hem pogut comprovar que funciona correctament, sense errors.

# Funcions opcionals
Hem implementat algunes millores opcionals tant dins del joc en si, (lògica i bucle principal) i alguns canvis de format en aquest informe `readme`:

### IA avançada (Funció `choose_smart_move`)
Més enllà de guanyar quan té l'oportunitat o bloquejar l'humà, hem afegit dues característiques més:
- Filtre de columnes segures (`safe_cols`): Abans de tirar, la màquina simula la seva jugada i comprova si la casella superior on fa la jugada (`row - 1`) permetria a l'humà fer un 4 en ratlla immediatament després de la seva jugada. Si es així, descarta aquella columna. (sempre que hi hagi altres opcions disponibles)  
- Prioritat al centre: Entre les columnes segures, calcula la distància respecte a la columna central (l'índex de la columna central és `len(board[0]) // 2` i la distància és `abs(col - center)`) i tria la més propera al centre per poder connectar 4 més fàcilment.

### Missatge al final de la partida amb `show_message()` i temps d'espera
Al bucle `main()` hem afegit algunes pauses controlades amb `pygame.time.wait()`:
- Pausa de 500 ms (0,5 segons) abans de la jugada de la màquina, perquè la seva jugada sembli natural i no d'un robot instantani.
- Pausa de 2,5 segons quan s'acaba la partida per veure la jugada guanyadora.  
Com hem mencionat anteriorment a [Implementació de decisions importants](https://github.com/marcramon01-cmyk/IntroProg_Lab3_P302_G9_U280995_U281497/tree/main#funci%C3%B3-show_message-adaptaci%C3%B3), després d'aquesta última pausa, amb la funció `show_message()` es mostra un missatge centrat a la pantalla anunciant qui ha guanyat o si hi ha hagut un empat.

### Selecció aleatòria del torn inicial
Al començament de `main()`, el programa utilitza `randint(1,2)` per decidir quin jugador (o màquina) comença la partida.

### Configurar ràpidament amb els valors per defecte
Reutilitzant `read_int_in_range_w_default()` del Lab 2, l'usuari pot prémer `ENTER` a qualsevol pregunta del menú inicial per acceptar les opcions predeterminades sense haver d'introduir números manualment.

### Elegància de l'informe `README`
Per entregar un informe del lab més ordenat i bonic visualment hem decidit implementar diversos formats amb `Markdown` de GitHub:
- En noms de funcions, tecles i outputs de codi hem decidit utilitzar el format de codi en línia, posant el text que volíem en cometes invertides (\` \`)  
Exemple: read_int_in_range_w_default --> `read_int_in_range_w_default`  
Així queda un informe on es distingeix més fàcilment els noms de funcions i el text redactat en si.

- Hem organitzat l’informe posant títols i subtítols amb índexs i subíndexs. D’aquesta manera, queda ben dividit.
  
- També hem decidit posar hiperlinks com [aquest](https://github.com/marcramon01-cmyk/IntroProg_Lab3_P302_G9_U280995_U281497#visi%C3%B3-general-del-projecte), per redirigir a altres parts de l’informe fent clic a sobre.

# Utilització d'eines d'IA
L'únic ús que la IA que hem fet en aquest treball ha sigut al final en dues ocasions. 
- Nosaltres estem acostumats a treballar sense posar comentaris al costat, com vam fer a l'anterior lab. Li hem passat el codi a la eina ChatGPT i, després de revisar nosaltres el codi i afegir la majoria de comentaris, vam preguntar-li si ens suggeria posar algun comentari més.
- Al final, li hem passat l'informe a ChatGPT perquè ens detectés si ens havíem deixat alguna paraula mal escrita o algun error ortogràfic.  
