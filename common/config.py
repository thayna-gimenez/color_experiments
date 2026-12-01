# Configurações gerais do experimento, como largura da tela, cores e tamanhos de estímulos.

# Toda alteração no código durante a coleta deve gerar uma nova versão.
VERSION = "v0.1"

# Seed da randomização:
# None: uma seed nova é sorteada a cada sessão (uso normal)
# Número: reproduz exatamente a sequência de uma sessão anterior
SEED = None

# Arquivos e pastas
STIMULI_FILE = "stimuli/estimulos_21.csv"
DATA_FOLDER = "data"
LOGS_FOLDER = "logs"

# Desenho experimental
REPETITIONS = 3

# Tempos (segundos) de cada estímulo e intervalo entre trials
DISCRIMINATION_TIME = 0.5
NAMING_TIME = 1.0
BREAK_TIME = 0.5

# Teclas
EXIT_KEY = "escape"
DISCRIMINATION_KEYS = {"i": "IGUAIS", "d": "DIFERENTES"}
NAMING_KEYS = {
    "1": "Verde",
    "2": "Oliva",
    "3": "Mostarda",
    "4": "Amarelo",
    "5": "Ocre",
    "6": "Marrom",
}

# PASSO_CONFIANCA = 5   # quanto as setas movem a escala de confiança (0–100)

# Monitor (o nome deve ser o do perfil criado no Monitor Center do PsychoPy)
MONITOR_NAME = "monitor_coleta"
WIDTH_CM = 53.0
DISTANCE_CM = 57.0
RESOLUTION = (1920, 1080)
FULL_SCREEN = True

# Cores (rgb255)
BACKGROUND_COLOR = (128, 128, 128)
TEXT_COLOR = (0, 0, 0)

# Tamanhos (graus de ângulo visual)
STIMULI_SIZE = 4.0    # lado do quadrado
SEPARATION_DIST = 6.0       # distância entre os estímulos do par, de centro a centro