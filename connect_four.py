"""
Connecta 4 — Plantilla per al Laboratori 2 (Introducció a la Programació)

Entrega:
- Un únic fitxer Python: PNNN_TNN_P3_U1_U2.py
- Ha d'executar-se localment amb: `python PNNN_TNN_P2_U1_U2.py`

Restriccions / Regles d'estil:
- Requereix pygame (instal·la amb `pip install pygame` si encara no el tens)
- Sí a `list`, `tuple`. No a `class`, no a `dict` ni cap estructura que no hàgim vist a classe
- Aquesta vegada no donem la signatura de cap funció. Tu decideixes l'estructura del programa!
- Totes les funcions han de rebre la informació necessària com a paràmetres, sense variables globals!
- Per aquest motiu, potser caldrà definir alguna variable dins de la funció main(), abans d'iniciar el bucle principal
- La part de renderitzat és totalment funcional i es proporciona al bucle principal; no cal canviar-la
- Però caldrà que hi afegeixis tota la lògica del joc

Control anti-IA de copiar/enganxar:
- Has de ser capaç d'explicar al professor tot el teu codi
- Has de ser capaç d'explicar seccions específiques del programa per verificar-ne la comprensió

Quin codi es proporciona:
Una vista simple però totalment funcional en pygame perquè l'alumnat es pugui centrar en el model i la lògica del joc.
La part de pygame (vista):
- dibuixa el tauler buit
- converteix els clics del ratolí a la franja superior en un índex de columna per detectar la columna de l'usuari
- dibuixa una fitxa en una posició (col,row) quan se li demana
Tota la lògica l'has d'implementar tu

Què heu d'implementar:
Dins de main():
- abans d'entrar al bucle principal i abans d'inicialitzar pygame, crida get_config() i pregunta a l'usuari si vol modificar condicions
- dins del bucle principal, has d'implementar tota la lògica del joc
- FES-HO TOT D'UNA MANERA BEN ESTRUCTURADA
- DEFINEIX I TRUCA TANTES FUNCIONS COM CONSIDERIS CONVENIENT

Fora de main:
defineix totes les funcions que es cridin:
- per a la configuració (get_config() i el que es cridi des d'aquí)
- per gestionar tota la lògica del joc
"""

import sys
import pygame
from random import randint

# =========================
# Configuració de tauler i UI
# =========================

# no cal canviar cap constant aquí — fes-ho sota la teva responsabilitat
# si canvies alguna d'aquestes opcions a get_config(), crea una nova variable — no sobreescriguis cap constant
COLS = 7
ROWS = 6
CELL_SIZE = 100            # píxels per cel·la
GRID_LINE = 6              # gruix de les línies de la graella del tauler
PADDING = 40               # marge exterior al voltant del tauler
TOKEN_MARGIN = 10          # marge interior dins d'una cel·la per al radi de la fitxa
SELECT_STRIP_HEIGHT = 60   # franja clicable sobre el tauler per seleccionar columna

WIDTH = PADDING * 2 + COLS * CELL_SIZE
HEIGHT = PADDING * 2 + ROWS * CELL_SIZE + SELECT_STRIP_HEIGHT

# Alguns colors predefinits (RGB)
# Pots crear els teus propis colors si vols (fes-ho des de get_config())
BG = (20, 24, 28)
BOARD_BG = (35, 60, 120)
GRID_COLOR = (15, 35, 85)
EMPTY_COLOR = (12, 16, 22)
RED = (220, 50, 47)
YELLOW = (253, 216, 53)
WHITE = (240, 240, 240)

# =========================
# Geometria (només vista)
# =========================
# millor no tocar res
BOARD_LEFT = PADDING
BOARD_TOP = PADDING + SELECT_STRIP_HEIGHT
BOARD_WIDTH = COLS * CELL_SIZE
BOARD_HEIGHT = ROWS * CELL_SIZE

# =========================
# Globals (només vista)
# =========================
screen = None   # per a pygame

# =========================
# Escriviu aquí les vostres funcions !!!!!!!!
# =========================

# Part 1: Configuració (es crida abans d'iniciar el bucle principal)
def get_config():
    """ S'executa abans d'iniciar la finestra del joc per configurar la partida des de la consola.
    Pregunta a l'usuari si vol jugar contra un altre jugador o contra la màquina, el nivell de dificultat
    en cas de jugar contra la màquina (aleatori o intel·ligent) i si vol personalitzar els colors de les
    fitxes. Retorna tots aquests paràmetres perquè els utilitzi main(). 
    """

    # Mode: 2 jugadors o contra la màquina
    mode = read_int_in_range_w_default("Tria el mode de joc: 1 per 2 jugadors, 2 per jugar contra la màquina",1,2,1)
    if mode == 1:
        vs_machine = False
    else:
        vs_machine = True
    
    # Si juga contra la màquina, tria dificultat
    smart_ai = False
    if vs_machine == True:
        ai_level = read_int_in_range_w_default("Nivell de la màquina: 1 per nivell aleatori, 2 per nivell intel·ligent",1,2,1)
        if ai_level == 2:
            smart_ai = True
    default_p1 , default_p2 = RED,YELLOW    
    color_p1 , color_p2 = change_colors(default_p1, default_p2)

    return vs_machine, smart_ai , color_p1 , color_p2

# defineix aquí totes les funcions addicionals que calguin per a la configuració
# mantén-ho net, clar i ben estructurat
def ask_yes_no(prompt: str) -> bool:
    """Reutilitzada del Lab 2. 
    - Fa una pregunta de si/no a l'usuari i retorna el valor booleà corresponent (True o False) 
    Accepta y/yes per 'Sí', i n/no per 'No' A més a més, es pot introduïr la resposta en majúscula
    i la funció ho converteix a minúscules perquè ho pugui llegir correctament. Comprova si introdueïx 
    una altra cosa, ja siguin altres lletres o números.  
    """
    while True:
        try:
            pregunta_si_no = input(f"{prompt} (y/yes/n/no): ") # Demana un input a l'usuari i li diu les respostes permeses

            if pregunta_si_no.lower() in ("yes", "y"): # "lower" ho converteix a minúscula perquè ho pugui llegir el programa correctament, sense importar minúscules o majúscules
                return True
            elif pregunta_si_no.lower() in ("no", "n"):
                return False
            # Comprovació errors 
            else:
                print("Si us plau, contesta y/n.")
        except  ValueError:
            print("Si us plau, contesta y/n.")                 
                
def read_int_in_range_w_default(prompt: str, low: int, high: int, default_val: int) -> int:
    """Reutilitzada del Lab 2.
    - Demana a l'usuari un nombre enter dins d'un rang determinat (entre low i high) i el retorna.
    Si l'usuari prem ENTER sense escriure res, retorna directament el valor predeterminat (default_val).
    També comprova errors si s'introdueix text o un número fora del rang permès, i torna a fer la pregunta.
    """
    while True: # Bucle que no s'atura fins que retorni alguna cosa (que es compleixi alguna condició)
        try:
            entrada = input(f"{prompt} ({low}-{high}) (ENTER per assignar el predeterminat {default_val}): ") # canviem a entrada perquè ara necessitem una string i no un nombre enter.

            if entrada == "": # si l'introduït es buit
                return default_val
            valor = int(entrada) # intentem convertir-lo en un enter, només si no es buit
            if low <= valor <= high: # si el valor està dins dels límits és vàlid
                return valor
            # Comprovació d'inputs incorrectes
            else:
                print(f"Si us plau, introdueix entre {low} i {high}")
        except ValueError:
            print("La entrada no és vàlida. Si us plau, introdueix un nombre enter.")

def change_colors(default_p1: tuple, default_p2: tuple) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    """Reutilitzada i adaptada del Lab 2.
    - Pregunta a l'usuari si vol canviar els colors predeterminats de les fitxes dels dos jugadors.
    Si respon que no, retorna els colors per defecte (vermell i groc). Si respon que sí, crida la funció
    read_color() per demanar el color RGB de cada jugador i retorna les dues tuples resultants.
    """
    if ask_yes_no("Vols canviar els colors?") == False: # Si no s'obre el menú, s'assigna els valors predeterminats default_p1 i default_p2
        return default_p1, default_p2

    else: 
        color_p1 = read_color("Jugador 1")
        color_p2 = read_color("Jugador 2 / Màquina")
    return color_p1, color_p2

def read_color(prompt: str) -> tuple[int, int, int]:
    """Reutilitzada del Lab 2.
    - Demana a l'usuari els tres components d'un color en format RGB (vermell, verd i blau), cadascun
    amb un valor enter entre 0 i 255 mitjançant read_int_in_range_w_default(). Retorna una tupla amb
    els tres valors (red, green, blue) perquè pygame pugui pintar la fitxa.
    """
    red = read_int_in_range_w_default(f"Introdueix el primer component de color de {prompt}",0,255,0)
    green = read_int_in_range_w_default(f"Introdueix el segon component de color {prompt}",0,255,0)
    blue = read_int_in_range_w_default(f"Introdueix el tercer component de color de {prompt}",0,255,0)
    return red,green,blue

def show_message(screen: pygame.Surface,message: str,backg_col, foreg_col, show_time_ms) -> None:
    """Reutilitzada i adaptada del Lab 2.
    - Mostra un missatge de text centrat a la pantalla de pygame durant un temps determinat (show_time_ms).
    Accepta salts de línia (\n) separant el text en una llista de línies i calculant l'alçada total
    perquè tot el bloc quedi centrat tant horitzontalment com verticalment sobre el color de fons.
    """
    # Choose font and text color
    font = pygame.font.Font(None, 72) # Font predeterminada de pygame, tamany: 72
    lines = message.split("\n") # Divideix el missatge en línies a través d'una llista de línies per poder mostrar-lo a la pantalla
    line_height = font.get_linesize() # Calcula quant ocupa cada línia de text

    screen.fill(backg_col)

    total_height = line_height*len(lines) # Alçada que ocuparan totes les línies
    start_y = (HEIGHT - total_height) // 2 # Coordenada on començarà la primera línia (aixi queda centrat)

    for i,line in enumerate(lines):
        text = font.render(line,True,foreg_col)
        rect = text.get_rect(
            center =(WIDTH//2, # Centre X: centre de la pantalla 
                     start_y + i*line_height + line_height//2) # Centre Y: posició inicial + desplaçament de la linia actual + meitat de la seva alçada
        )
        screen.blit(text, rect) 
    
    pygame.display.flip()
    pygame.time.wait(show_time_ms) # El temps que surt el missatge
# ==============================================
# Part 2: Lògica del joc (es crida des del bucle principal)

# Defineix tantes funcions com consideris convenient
# per mantenir-ho net, clar i ben estructurat


def create_board(rows: int, cols:int) -> list[list[int]]:
    """Crea una matriu de mida ROWS x COLS inicialitzada amb zeros.
    Inicialitza totes les caselles amb un 0 per indicar que estan buides
    al començament de la partida.
    """
    board = []
    for _ in range(rows):
        board.append([0]*cols) # Crea una llista nova de "cols" zeros i l'afegeix com una fila nova.
    return board

def get_free_row(board: list[list[int]], col: int) -> int:
    """Retorna la fila lliure més baixa de la columna 'col', o retorna -1 si està plena"
    (simula la gravetat)"""
    rows = len(board) # Mira quantes files té el tauler
    for row in range(rows-1,-1,-1): # Recorre les files de baix a dalt
        if board[row][col] == 0:
            return row
    return -1

def is_board_full(board: list[list[int]]) -> bool:
    """Comprova si el tauler està ple per detectar empats. 
    Retorna True si no queda cap espai lliure a la fila superior de la columna seleccionada"""
    for cell in board[0]:
        if cell == 0:
            return False
    return True

def check_winner(board: list[list[int]], player: int) -> bool:
    """Comprova si el jugador 'player' té 4 fitxes en línia 
    (horitzontal, vertical o diagonal ascendent i descendent).
    Si hi ha guanyador retorna True.
    """
    rows = len(board)
    cols = len(board[0])
    
    for r in range(rows):              # horitzontal
        for c in range(cols - 3):
            if (board[r][c] == player and board[r][c + 1] == player and
                board[r][c + 2] == player and board[r][c + 3] == player):
                return True
                    
    for r in range(rows - 3):              # vertical
        for c in range(cols):
            if (board[r][c] == player and board[r + 1][c] == player and
                board[r + 2][c] == player and board[r + 3][c] == player):
                return True
                    
    for r in range(rows - 3):               # diagonal descendent (\) 
        for c in range(cols - 3):
            if (board[r][c] == player and board[r + 1][c + 1] == player and
                board[r + 2][c + 2] == player and board[r + 3][c + 3] == player):
                return True
                    
    for r in range(3, rows):                 # diagonal ascendent (/)
        for c in range(cols - 3):
            if (board[r][c] == player and board[r - 1][c + 1] == player and
                board[r - 2][c + 2] == player and board[r - 3][c + 3] == player):
                return True

    return False

# Funcions en relació a l'estrategia que utilitza la màquina

def get_valid_columns(board: list[list[int]])->list[int]:
    """Recorre totes les columnes del tauler i comprova quines encara tenen almenys una casella lliure.
    Retorna una llista amb els índexs de les columnes on es poden posar fitxes.
    """
    valid = []
    for c in range(len(board[0])):
        if get_free_row(board, c) != -1:
            valid.append(c)
    return valid

def choose_dumb_move(board: list[list[int]])->int:
    """Estratègia bàsica de la màquina. Obté la llista de columnes utilitzant get_valid_columns. 
    Tria una totalment aleatòria utiilitzant randint i retorna l'índex de la columna escollida. """
    valid_cols = get_valid_columns(board)
    return valid_cols[randint(0, len(valid_cols) - 1)]

def choose_smart_move(board: list[list[int]], machine: int, human: int) -> int:
    """Estratègia avançada de la màquina, decideix la millor columna per tirar.
    Segueix un ordre de prioritats simulant jugades."""
    valid_cols= get_valid_columns(board)

    for col in valid_cols:                             # Comprovar si la màquina és capaç de guanyar el torn
        row = get_free_row(board, col)
        board[row][col] = machine
        wins = check_winner(board, machine)
        board[row][col] = 0  # Desfem la simulació
        if wins:
            return col
            
        for col in valid_cols:                           # Comprovar si l'huma és capaç de guanyar el proper torn i bloquejar-lo
            row = get_free_row(board, col)
            board[row][col] = human
            human_wins = check_winner(board, human)
            board[row][col] = 0
            if human_wins:
                return col
            safe_cols = []

        for col in valid_cols:                               # Filtrar columnes que siguin segures, és a dir, que no es regalin victòries a l'humà
            row = get_free_row(board, col)
            board[row][col] = machine
            gives_win = False
            if row - 1 >= 0:
                board[row - 1][col] = human
                gives_win = check_winner(board, human)
                board[row - 1][col] = 0
            board[row][col] = 0
            if not gives_win:
                safe_cols.append(col)
    
        candidates = safe_cols if len(safe_cols) > 0 else valid_cols

        center = len(board[0]) // 2                     # Prioritzar sempre les columnes del centre
        best_col = candidates[0]
        best_dist = abs(best_col - center)
        for col in candidates:
            dist = abs(col - center)
            if dist < best_dist:
                best_dist = dist
                best_col = col
    
        return best_col

def apply_move(board:list[list[int]], col: int, player: int, colors: tuple) -> tuple[bool,bool]:
    """Aquesta funció coloca una fitxa a 'col' si hi ha espai disponible. 
    Retorna (moviment_valid, partida_acabada)"""
    row = get_free_row(board, col)
    if row == -1:
        print("Columna plena! Tria una altra columna")
        return False, False
    
    board[row][col] = player
    place_piece(col,row,colors)

    if check_winner(board,player) == True:
        print(f"El jugador {player} ha guanyat!")
        return True, True

    if is_board_full(board):
        print("Empat! El tauler està ple")
        return True, True

    return True,False


# ========================================
# Funcions d'ajuda per a la vista — No cal canviar res
# ========================================

def cell_center(col, row):
    """Retorna el centre en píxels (x, y) d'una cel·la donada."""
    x = BOARD_LEFT + col * CELL_SIZE + CELL_SIZE // 2
    y = BOARD_TOP + row * CELL_SIZE + CELL_SIZE // 2
    return x, y

def draw_board():
    """Dibuixa l'estructura del tauler (fons + franja de selecció + forats buits)."""
    # Fons
    screen.fill(BG)

    # Franja de selecció (part superior)
    sel_rect = pygame.Rect(PADDING, PADDING, BOARD_WIDTH, SELECT_STRIP_HEIGHT)
    pygame.draw.rect(screen, (50, 50, 55), sel_rect, border_radius=10)
    # Marques de columna a la franja
    for c in range(COLS):
        cx = BOARD_LEFT + c * CELL_SIZE + CELL_SIZE // 2
        cy = PADDING + SELECT_STRIP_HEIGHT // 2
        pygame.draw.circle(screen, WHITE, (cx, cy), 8)

    # Rectangle de fons del tauler
    board_rect = pygame.Rect(BOARD_LEFT, BOARD_TOP, BOARD_WIDTH, BOARD_HEIGHT)
    pygame.draw.rect(screen, BOARD_BG, board_rect, border_radius=16)

    # Forats de la graella (buits)
    token_radius = (CELL_SIZE // 2) - TOKEN_MARGIN
    for row in range(ROWS):
        for col in range(COLS):
            cx, cy = cell_center(col, row)
            pygame.draw.circle(screen, GRID_COLOR, (cx, cy), token_radius + GRID_LINE // 2)
            pygame.draw.circle(screen, EMPTY_COLOR, (cx, cy), token_radius)

    pygame.display.flip()

def place_piece(col:int, row:int, color:tuple) -> bool: 
    """ Dibuix només-vista: pinta una fitxa a (col,row) amb el color donat (R,G,B).
    Retorna True si (col,row) és dins dels límits i la dibuixa; False en cas contrari.

    Sense comprovacions d'ocupació, gravetat ni torns. El teu model decideix la validesa
    i després crida aquesta funció per reflectir el canvi visualment. """
    if screen is None:
        return False
    if not (0 <= col < COLS and 0 <= row < ROWS):
        return False

    cx, cy = cell_center(col, row)
    token_radius = (CELL_SIZE // 2) - TOKEN_MARGIN
    pygame.draw.circle(screen, color, (cx, cy), token_radius)
    pygame.draw.circle(screen, WHITE, (cx, cy), token_radius, width=2)
    pygame.display.flip()
    return True

def sel_column(mouse_pos):
    """Converteix una posició del ratolí en un índex de columna només dins de la franja superior de selecció.
    Retorna None si és fora. No hi ha lògica del joc aquí."""
    # comprova que el clic ha estat a la franja superior de selecció
    x, y = mouse_pos
    if not (PADDING <= x <= PADDING + BOARD_WIDTH and PADDING <= y <= PADDING + SELECT_STRIP_HEIGHT):
        return None
    
    # comprova la validesa de la columna
    col = (x - BOARD_LEFT) // CELL_SIZE
    if 0 <= col < COLS:
        return col
    else: 
        return None

def handle_mouse_click(mouse_pos):
    """Gestor mínim: només ens interessen els clics dins de la franja 
    i simplement cridem sel_col() per comprovar-ho"""
    return sel_column(mouse_pos)


# =========================
# Principal (basat en esdeveniments, espera bloquejant, sense FPS)
# =========================

def main():
    """Funció principal que coordina tota la partida.
    - Primer obté la configuració que pot ser personalitzada per l'usuari, crea el tauler, decideix qui comença i inicialitza la finestra de pygame.
    - Després gestiona el bucle principal esperant clics del ratolí, aplicant els moviments dels jugadors / màquina, canviant els torns i detecta
    quan guanya algú o hi ha un empat.
    """
    global screen
    
    vs_machine, smart_ai, color_p1 , color_p2 = get_config() # Assignem els valors de get_config
    board = create_board(ROWS,COLS) # Creem la matriu 
    colors = (color_p1, color_p2) 

    # Decidim aleatòriament qui comença
    current_player = randint(1,2)
    if vs_machine and current_player == 2:
        print("Comença la màquina")
    else:
        print(f"Comença el jugador {current_player}")
                
    # inici de pygame — No cal tocar res aquí
    pygame.init()
    pygame.display.set_caption("Connect 4 Basic")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    # Permetre només el conjunt mínim d'esdeveniments
    pygame.event.set_allowed([pygame.QUIT, pygame.MOUSEBUTTONDOWN])
    draw_board() # el tauler es dibuixa a l'inici


    running = True # Comença la partida
    
    # Si comença la màquina, fa el seu primer moviment abans d'esperar un clic
    if vs_machine and current_player == 2:
        if smart_ai == True:
            col = choose_smart_move(board,2,1)
        else:
            col = choose_dumb_move(board)

        _, game_over = apply_move(board,col,2,colors[1]) # Ignorem el primer valor retornat de apply_move ja que sabem que el moviment segur que és vàlid i coloca la fitxa
        print(f"Fitxa colocada de la màquina a la columna {col+1}.")
        if game_over:
            running = False
        else:
            current_player = 1 


    
    while running:
        event = pygame.event.wait()  # espera bloquejant fins que arribi un esdeveniment
        # només considerem 2 esdeveniments: QUIT (tancar la finestra) i 
        # MOUSEBUTTONDOWN a la part superior de la finestra, per triar una columna
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            col = handle_mouse_click(event.pos) # retorna el número de columna o None
            if col is not None: # el/la jugador/a ha clicat triant una columna
                valid, game_over = apply_move(board,col,current_player, colors[current_player - 1]) # Coloca la fitxa del jugador actual (si el moviment es vàlid) El jugador 1 té l'index 0, i el 2 té l'index 1 a les llistes.
                if valid:
                    print(f"Fitxa colocada del jugador {current_player} a la columna {col+1}.") # Imprimeix un missatge conforme s'ha completat el moviment
                    if game_over == True:
                        pygame.time.wait(2500) # Deixa dos segons i mig per veure el moviment
                        # Detecta si ha s'ha acabat el joc perquè ha guanyat un jugador o un altre o és un empat, en funció d'això mostra un missatge o un altre
                        if check_winner(board,current_player) == True:
                            msg = f"Game Over!\nHa guanyat el jugador {current_player}"
                        else:
                            msg = f"Game Over!\nEmpat!"
                        show_message(screen,msg, BG, WHITE ,2000) # Missatge a la pantalla de game over
                        running = False # Para el joc

                    elif vs_machine == True:
                        pygame.time.wait(500) # Deixem un moment perquè el moviment sembli natural
                        # Selecciona la columna on la maquina posarà la fitxa
                        if smart_ai == True:
                            ai_col = choose_smart_move(board,2,1)  
                        else:
                            ai_col = choose_dumb_move(board)
                        _, game_over = apply_move(board, ai_col, 2, colors[1]) # aplica el moviment
                        print(f"Fitxa colocada de la màquina a la columna {ai_col+1}.")
                        # Detecta si s'ha acabat el joc perquè ha guanyat la màquina o és un empat. En funció d'això mostra un missatge o un altre
                        if game_over == True:
                            pygame.time.wait(2500) 
                            if check_winner(board,2) == True:
                                msg = f"Game Over!\nHa guanyat la màquina"
                            else:
                                msg = f"Game Over!\nEmpat!"
                            show_message(screen,msg, BG, WHITE ,2000)
                            running = False
                    # Si no s'acaba la partida, canvia el torn
                    else:
                        if current_player == 1: 
                            current_player = 2
                        else:
                            current_player = 1

    pygame.quit()
    sys.exit(0)

if __name__ == "__main__":
    main()
