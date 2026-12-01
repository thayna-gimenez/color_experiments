# Responsável por carregar os estímulos a partir de arquivos externos (da pasta stimuli) e disponibilizá-los para o restante do código.

from dataclasses import dataclass
from pathlib import Path
import pandas as pd

COLUMNS = ["Stimulus_ID", "J'", "a'", "b'", "RGB_R", "RGB_G", "RGB_B", "stimulus_order"]

class StimulusError(Exception):
    """Problem with the stimulus file."""

@dataclass(frozen=True)
class Stimulus:
    id: str
    J: float
    a: float
    b: float
    r: int
    g: int
    b_rgb: int
    order: int

    @property
    # Cor no formato rgb255 usado pelo PsychoPy.
    def rgb(self):
        return (self.r, self.g, self.b_rgb)


def load_stimuli(path, n_stimuli=21):
    path = Path(path)

    if not path.exists(): raise StimulusError(f"File not found: {path}")

    # Lê o CSV e trata os erros de leitura e validação.
    try:
        df = pd.read_csv(path)
    except Exception as e:
        raise StimulusError(f"Could not read {path}: {e}")

    missing_columns = [c for c in COLUMNS if c not in df.columns]

    # Colunas ausentes no arquivo.
    if missing_columns:
        raise StimulusError(f"Missing columns: {missing_columns}")

    # Colunas vazias no arquivo.
    if df[COLUMNS].isnull().any().any():
        raise StimulusError("There are empty values in the file.")

    # Número de estímulos diferente do esperado.
    if len(df) != n_stimuli:
        raise StimulusError(f"The file has {len(df)} stimuli; expected: {n_stimuli}.")

    # Valores duplicados na coluna stimulus_order.
    if df['stimulus_order'].duplicated().any():
        raise StimulusError("There are duplicate stimulus_order values.")

    # Validação dos valores das colunas RGB e J', a', b'.
    for column in ['RGB_R', 'RGB_G', 'RGB_B']:
        values = pd.to_numeric(df[column], errors='coerce')

        if values.isnull().any() or (values % 1 != 0).any():
            raise StimulusError(f"Column {column} must contain only integer values.")
        if not ((values >= 0) & (values <= 255)).all():
            raise StimulusError(f"Column {column} must contain values between 0 and 255.")

    for column in ["J'", "a'", "b'"]:
        values = pd.to_numeric(df[column], errors='coerce')

        if values.isnull().any():
            raise StimulusError(f"Column {column} must contain only numeric values.")

    # Carrega os estímulos em uma lista de objetos Stimulus.
    stimuli = [
        Stimulus(
            id=str(row['Stimulus_ID']),
            J=float(row["J'"]),
            a=float(row["a'"]),
            b=float(row["b'"]),
            r=int(row['RGB_R']),
            g=int(row['RGB_G']),
            b_rgb=int(row['RGB_B']),
            order=int(row['stimulus_order'])
        )
        for _, row in df.iterrows()
    ]
    return sorted(stimuli, key=lambda s: s.order)

# Retorna uma lista de pares de estímulos adjacentes.
# S01-S02, S02-S03, ..., S20-S21 (20 pares).
def adjacent_stimuli(stimuli):
    return [(stimuli[i], stimuli[i + 1]) for i in range(len(stimuli) - 1)]