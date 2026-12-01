# Responsável por salvar os dados e logs do experimentos.
# Cada trial é gravado assim que termina. Uma interrupção perde no máximo o trial em andamento.
# Define caminhos de arquivos e pastas, cria pastas se não existirem, grava logs e dados em CSV.

import csv
import os
from datetime import datetime
from pathlib import Path

from common import config
from psychopy import core, logging

# Colunas de dados que serão gravadas em cada trial, referente a cada tipo de experimento.
DISCRIMINATION_COLUMNS = [
    "participant_id", "trial", "pair_id", "stimulus_A", "stimulus_B", "repetition",
    "position_A", "position_B", "response", "response_key", "RT_ms",
    "timestamp", "program_version", "seed",
]

NAMING_COLUMNS = [
    "participant_id", "age", "sex_gender", "education", "profession", "region",
    "color_diagnosis", "trial", "repetition", "stimulus_id",
    "J'", "a'", "b'", "RGB_R", "RGB_G", "RGB_B",
    "category_chosen", "response_key", "confidence", "RT_category_ms", "RT_confidence_ms",
    "trial_start", "stimulus_onset", "timestamp", "program_version", "seed",
]

# Cria o caminho do arquivo de dados para o participante e seu respectivo experimento.
# Contém os dados de cada trial, gravados um por vez, à medida que o participante responde.
# Repete as colunas da sequência e acrescenta as respostas do participante, tempo de reação, timestamp e versão do programa.
def data_path(participant_id, experiment):
    return Path(config.DATA_FOLDER) / f"{participant_id}_{experiment}_data.csv"

# Cria o caminho do arquivo de randomização para o participante e seu respectivo experimento.
# Contém a ordem dos 60 trials, qual par aparece em cada um, a repetição e o lado de cada estímulo e a seed. 
# Não tem nenhuma resposta, porque o participante ainda não fez nada quando ele é criado. É para poder reproduzir a mesma sequência de trials desse participante depois.
def randomization_path(participant_id, experiment):
    return Path(config.DATA_FOLDER) / f"{participant_id}_{experiment}_randomization.csv"

# Retorna a data e hora atual no formato ISO 8601, com precisão de milissegundos.
def now():
    return datetime.now().isoformat(timespec="milliseconds")

# Arquivo CSV para gravar os dados de cada trial do participante.
# Gravado uma linha por vez, ou seja, cada trial é gravado assim que termina.
class DataFile:
    def __init__(self, path, columns):
        self.path = Path(path)
        self.columns = columns
        self.path.parent.mkdir(parents=True, exist_ok=True)

        if self.path.exists():
            raise FileExistsError(f"Arquivo de dados já existe: {self.path}")

        with open(self.path, "w", newline="", encoding="utf-8-sig") as f:
            csv.DictWriter(f, fieldnames=self.columns).writeheader()

    # Grava uma linha de dados no arquivo CSV, garantindo que todas as colunas estejam presentes.
    def save_trial(self, row):
        missing_columns = [c for c in self.columns if c not in row]
        extra_columns = [c for c in row if c not in self.columns]

        if missing_columns or extra_columns:
            raise ValueError(f"Linha de dados inválida. Faltando: {missing_columns}. Sobrando: {extra_columns}.")

        with open(self.path, "a", newline="", encoding="utf-8-sig") as f:
            csv.DictWriter(f, fieldnames=self.columns).writerow(row)
            f.flush()
            os.fsync(f.fileno())   # garante a gravação mesmo se o computador desligar

        logging.data(f"trial {row['trial']} salvo")
        logging.flush()

# Cria o arquivo de log para o participante e seu respectivo experimento.
# Id do participante, nome do experimento, data e hora (ex.: logs/P001_discrimination_20230101-123456.log)
def begin_logging(participant_id, experiment):
    folder = Path(config.LOGS_FOLDER)
    folder.mkdir(parents=True, exist_ok=True)
    log_file = f"{participant_id}_{experiment}_{datetime.now():%Y%m%d-%H%M%S}.log"

    logging.LogFile(str(folder / log_file), level=logging.EXP, filemode="w")
    logging.exp(f"Sessão iniciada: {participant_id} | {experiment} | versão {config.VERSION}")

# Finaliza sessão quando o usuário pressiona a tecla ESC.
# Gera um aviso no log e encerra o programa.
def end_session():
    logging.warning("Sessão encerrada pelo usuário através da tecla ESC.")
    logging.flush()
    core.quit()