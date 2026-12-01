# Responsável por criar uma sequência automaticamente, com estímulos aleatórios (a partir dos estímulos carregados por stimuli.py)
# Deve criar um arquivo P001_experiment_randomization.csv com trial, pair_id, stimulus_A, stimulus_B, repetition, position_A, position_B

import csv
import numpy as np
from common.stimuli import adjacent_stimuli

# Sorteia uma seed nova (número inteiro).
def new_seed():
    return int(np.random.default_rng().integers(0, 2**31 - 1))

# Numera os trials e quantas vezes cada item repete, na ordem de apresentação.
def _number_trials(trials, key):
    count = {}

    for number, trial in enumerate(trials, start=1):
        count[trial[key]] = count.get(trial[key], 0) + 1
        trial["trial"] = number
        trial["repetition"] = count[trial[key]]

    return trials

# Discriminação: 20 pares adjacentes × 3 repetições = 60 trials, em ordem aleatória.
# Cada cor aparece uma vez à esquerda e uma vez à direita;
# A terceira posição é sorteada para que metade das cores fique à esquerda em metade dos trials
def discrimination_sequence(stimuli, seed, repetitions):
    rng = np.random.default_rng(seed)
    pairs = adjacent_stimuli(stimuli)

    half = len(pairs) // 2
    # ['esquerda', 'esquerda', 'esquerda', ..., 'direita', 'direita', 'direita']
    third_position = ["left"] * half + ["right"] * (len(pairs) - half)
    rng.shuffle(third_position)

    trials = []

    for i, (sti1, sti2) in enumerate(pairs):
        positions = ["left", "right", third_position[i]][:repetitions]

        for position_sti1 in positions:
            trials.append({
                "pair_id": f"{sti1.id}-{sti2.id}",
                "stimulus_A": sti1.id,
                "stimulus_B": sti2.id,
                "position_A": position_sti1,
                "position_B": "right" if position_sti1 == "left" else "left",
            })

    trials = [trials[i] for i in rng.permutation(len(trials))]
    return _number_trials(trials, "pair_id")

# Nomeação: 21 estímulos × 3 repetições = 63 trials, em ordem aleatória.
# Cada estímulo aparece 3 vezes, em ordem aleatória.
def naming_sequence(stimuli, seed, repetitions):
    rng = np.random.default_rng(seed)

    trials = [{"stimulus_id": e.id} for e in stimuli for _ in range(repetitions)]
    trials = [trials[i] for i in rng.permutation(len(trials))]

    return _number_trials(trials, "stimulus_id")

# Grava a sequência em um arquivo CSV (ex.: data/P001_discrimination_randomization.csv).
# Esse arquivo é definido em data.py, na função randomization_path().
def save_sequence(trials, seed, path):
    columns = ["trial", "pair_id", "stimulus_A", "stimulus_B",
           "repetition", "position_A", "position_B", "seed"]
    
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for trial in trials:
            writer.writerow({**trial, "seed": seed})