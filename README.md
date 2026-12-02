# Equip i contribucions
### Integrant 1: Marc Ramon Diaz (u280995): 
### Integrant 2: Iker Vidal Miró (u281497): 


# Visió general del projecte
L'objectiu del projecte éscol·locar 4 fitxes consecutives del mateix color en una mateixa línia, que pot ser tan horitzontal com vetical com diagonal. el nostre joc presenta dues  modalitats: jugar contra  un altre jugador o contra la màquina (amb diferents dificultats: bàsic i intel·ligent).

## Funció get_config
Aquesta funció s'executa al principi del programa i pregunta amb la funció ask_yes_no si es vol obrir el menú. Si no vol, s'assignen els valors per defecte. Si l'usuari respon que si, recull els valors personalitzats per l'usuari a través de la funció read_int_in_range_w_default i els assigna pel joc. Per exemple, si vol personalitzar un valor rebrà això a la consola:
Introdueix l'altura de les pales (60-160) (ENTER per assignar el predeterminat 110):

## Funció change_colors
Aquesta funció és la segona i última que demana inputs a l'usuari i serveix per escollir el color del fons del joc i dels objectes. També s'executa al principi del programa. De nou li dona la opció d'escollir o no.
Si escull que sí, la funció crida a una altra funció read_color per preguntar els colors. Una altra vegada utilitza les funcions ask_yes_no i read_int_in_range_w_default.

Les dues funcions es basen en preguntar inputs amb les funcions ask_yes_no i read_int_in_range_w_default, que retornen un booleà i comproven que el valor estigui dins de l'interval permès, respectivament. D'aquesta manera i reutilitzant aquestes funcions, queda un codi net i sense línies de més innecessàries.

La resta de funcions serveixen perquè funcioni el joc funcioni, que explicarem a la secció Implementació de decisions importants. Els valors que fan que el joc funcioni s'emmagatzemen en variables dins del bucle main() i es passen com a paràmetres a les funcions que ho requereixen.

# Implementació de decisions importants
La implementació de desicions importantds del nostre treball es podria dividir en 4 seccions: una part inicial, una altre de la lògica del taulell, una altre de l'estratègia de la màquina i, finalment, el bucle main que controla tot el funcionament de tot el joc:

Pel que fa la part inicial, hem adaptat la funció get_config() per a que l'usuari esculli com vol jugar al començament de la partida, és a dir, si vol jugar contra màquina o jugador. Si escull màquina, ha de específicar si vol el nivell bàsic o intel·ligent, que aquest si segueix una estratègia. De la mateixa manera, hem adaptat la funció change_colors() per a que els jugadors puguin personalitzar els color de les seves fitxes.

Pel que fa la part lògica, hem desenvolupat get_free_row, que recorre una columna des de baix cap amunt i retorna la primera fila disponible. Gràcies a això, podem simular la gravetat del joc, ja que les fitxes sempre cauen a la posició lliure més baixa. Si la columna està plena, retorna -1. Ara bé, per detectar els empats hem creat is_board_full(), que comprova si la fila superior està completament ocupada. En cas que sigui així, significa que ja no es poden introduir més fitxes. Per últim, la funció més important d'aquest apartat és check_winner(), que comprova si un jugador té quatre fitxes consecutives, és a dirl, que ha guanyat. Per fer-ho, recorre el tauler i comprova les quatre direccions possibles: horitzontal, vertical, diagonal ascendent i diagonal descendent. Si troba una combinació de quatre fitxes del mateix jugador, retorna True; en cas contrari, retorna False.

Pel que fa la part d'estratègia de la màquina, hem implementat dues estratègies diferents que pugui escollir l'usuari en funció de la dificultat que vulgui. La primera és choose_dumb_move() que selecciona una columa aleatoria d'entre totes les que tenen un espai (a 0), i per arribar a obtenir aquestes columnes hem utilitzat el get_valid_columns() que al recorrer el taulell descarta les que estiguin plenes. La segona estratègia és choode_smart_move() que segueix una estratègia basada en 4 prioritats: guanyar inmediatatament (comprova si hi ha un espai on al intyroduir una fitxe aconseguiria el 4 en ratlla), bloquejar l'oponent (si un humà pot guantyar en el següent moviment, aquesta intenta bloquejar-lo ocupant aquell espai), evitar regalar la victòria (simulka moviments i evita errors que podrien fer guanyar a l'humà), i, finalment, prioritzar el centre (estableix un oredre de prèfència en columnes centrals que en laterals). 

Finalment, pel que fa al bucle main(), aquesta funció s'encarrega de coordinar gaire bé tota la partida. Primer obté la configuració de l'usuari, crea el tauler i decideix aleatòriament quin jugador comença. Després inicialitza Pygame i dibuixa el tauler.
Durant el bucle principal, el programa espera els esdeveniments de l'usuari. Quan es fa clic amb el ratolí a la franja superior, el programa identifica la columna seleccionada i intenta aplicar-hi una fitxa.
Per simplificar aquesta part, el programa ha creat la funció apply_move. Aquesta funció veu si la columna té un espai, llavors col·loca la fitxa a la matriu, després actualitza la representació visual del programa i, finalment, comprova si el moviment ha provocat una victòria o un empat. La funció retorna dos valors booleans: un valor que indica si el moviment és vàlid (True) i un segon valor que indica si la partida ha acabat (False).
Quan la partida és contra una altra persona, el programa alterna torns entre els dos jugadors. En canvi, quan el programa juga contra la màquina, després de cada moviment vàlid del jugador humà, el programa calcula i executa automàticament la jugada de la màquina segons el nivell de dificultat escollit.
Per últim, quan el programa detecta si a la partida s'ha guantyyat o empatat, el programa atura la partida i mostra un missatge corresponent missatge corresponent.

# Problemes i solucions


# Testing
Alhora de fer el "testing" del codi, hem provat les diferents parts de manera separada i també hem realitzat partides completesper després anar modificant codi, molts cops a l'estil de proba i error; les proves prinbcipals han estat: get_config(), change_color(), crete_board(), chek_winner(), i, finalment,m l'estratègia de la màquina ha sigut la que més hem hagut de probar al Visula Studio Code, ja que costaba interpretar onm anava cada cosa.

# Funcions opcionals




# Utilització d'eines d'IA
L'únic ús que la IA que hem fet en aquest treball ha sigut al final, ja que acostumem a treballar sense posar comentaris al costat, com vam fer en l'anterior lab. Li hem passat el codi a la eina ChatGPT i, després de revisar nosaltres el codi i afegir la majoria de comentaris, vam preguntar-li si ens suggeria posar algun comentari més.
