Equip i contribucions
Integrant 1: Marc Ramon Diaz (u280995): 
Integrant 2: Iker Vidal Miró (u281497): 


Visió general del projecte
L'objectiu del projecte éscol·locar 4 fitxes consecutives del mateix color en una mateixa línia, que pot ser tan horitzontal com vetical com diagonal. el nostre joc presenta dues  modalitats: jugar contra  un altre jugador o contra la màquina (amb diferents dificultats: bàsic i intel·ligent).

Funció get_config
Aquesta funció s'executa al principi del programa i pregunta amb la funció ask_yes_no si es vol obrir el menú. Si no vol, s'assignen els valors per defecte. Si l'usuari respon que si, recull els valors personalitzats per l'usuari a través de la funció read_int_in_range_w_default i els assigna pel joc. Per exemple, si vol personalitzar un valor rebrà això a la consola:
Introdueix l'altura de les pales (60-160) (ENTER per assignar el predeterminat 110):

Funció change_colors
Aquesta funció és la segona i última que demana inputs a l'usuari i serveix per escollir el color del fons del joc i dels objectes. També s'executa al principi del programa. De nou li dona la opció d'escollir o no.
Si escull que sí, la funció crida a una altra funció read_color per preguntar els colors. Una altra vegada utilitza les funcions ask_yes_no i read_int_in_range_w_default.

Les dues funcions es basen en preguntar inputs amb les funcions ask_yes_no i read_int_in_range_w_default, que retornen un booleà i comproven que el valor estigui dins de l'interval permès, respectivament. D'aquesta manera i reutilitzant aquestes funcions, queda un codi net i sense línies de més innecessàries.

La resta de funcions serveixen perquè funcioni el joc funcioni, que explicarem a la secció Implementació de decisions importants. Els valors que fan que el joc funcioni s'emmagatzemen en variables dins del bucle main() i es passen com a paràmetres a les funcions que ho requereixen.

Implementació de decisions importants

Problemes i solucions


Testing


Funcions opcionals




Utilització d'eines d'IA
L'únic ús que la IA que hem fet en aquest treball ha sigut al final, ja que acostumem a treballar sense posar comentaris al costat, com vam fer en l'anterior lab. Li hem passat el codi a la eina ChatGPT i, després de revisar nosaltres el codi i afegir la majoria de comentaris, vam preguntar-li si ens suggeria posar algun comentari més.
