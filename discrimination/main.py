# Objetivo: Implementar a tarefa psicofísica de discriminação cromática utilizada inicialmente no piloto e posteriormente no experimento principal.
# Fluxo: cadastro do participante -> instruções -> 60 trials (de trial.py) -> finalização.

import traceback

from psychopy import core, gui, logging
from psychopy.hardware import keyboard

from common import config
from common.data import (DISCRIMINATION_COLUMNS, DataFile, now, data_path, randomization_path, begin_logging)
from common.display import Display
from common.participant import register, save_participant_data
from common.randomization import new_seed, discrimination_sequence, save_sequence
from common.stimuli import StimulusError, load_stimuli
from discrimination.trial import run_trial

EXPERIMENT = "discrimination"

INSTRUCTIONS = (
    "Bem-vindo(a) ao experimento de discriminação cromática!\n\n" \
    "Você verá duas cores lado a lado.\n\n"
    "Pressione a tecla:\n"
    + "\n".join(f"{tecla.upper()}  se forem {resposta}"
                for tecla, resposta in config.TECLAS_DISCRIMINACAO.items())
    + "\n\nResponda o mais rápido e corretamente possível.\n\n"
    "Pressione ESPAÇO para começar."
)

def main():
    # 1. Checar o arquivo dos estímulos
    try:
        stimuli = load_stimuli(config.STIMULI_FILE)
    except StimulusError as e:
        gui.warnDlg(f"Erro ao carregar os estímulos: {e}")
        return

    # 2. Cadastro do participante
    participant = register(EXPERIMENT, config.DATA_FOLDER)
    if participant is None:
        return
    save_participant_data(participant, EXPERIMENT, config.DATA_FOLDER)
    participant_id = participant.participant_id

    # 3. Logging, seed e sequência de trials
    begin_logging(participant_id, EXPERIMENT)
    seed = config.SEED if config.SEED is not None else new_seed()
    trials_sequence = discrimination_sequence(stimuli, seed, config.REPETITIONS) # Retorna uma lista que chamamos de trials em randomization.py
    save_sequence(trials_sequence, seed, randomization_path(participant_id, EXPERIMENT))
    logging.exp(f"Seed: {seed}, Trials: {len(trials_sequence)}")

    data = DataFile(data_path(participant_id, EXPERIMENT), DISCRIMINATION_COLUMNS)
    stimuli_per_id = {stimulus.id: stimulus for stimulus in stimuli}

    # 4. Janela experimental
    display = Display()
    keyboard = keyboard.Keyboard()
    logging.exp(f"Taxa de atualização medida: {display.fps:.2f} Hz")
    display.show_message(INSTRUCTIONS)

    # Roda e salva cada trial, na ordem da sequência sorteada em randomization.py 
    for trial in trials_sequence:
        result = run_trial(display, keyboard, stimuli_per_id[trial["stimulus_A"]], stimuli_per_id[trial["stimulus_B"]], trial["position_A"],)
        data.save_trial({ 
            "participant_id": participant_id,
            "trial": trial["trial"],
            "pair_id": trial["pair_id"],
            "stimulus_A": trial["stimulus_A"],
            "stimulus_B": trial["stimulus_B"],
            "repetition": trial["repetition"],
            "position_A": trial["position_A"],
            "position_B": trial["position_B"],
            **result,
            "timestamp": now(),
            "program_version": config.VERSION,
            "seed": seed,
        })

    # 5. Finalização
    logging.exp("Experimento finalizado com sucesso.")
    display.show_message("Experimento finalizado!\n\nObrigado por participar.\n\nPressione ESPAÇO para sair.")
    display.close()
    core.quit()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logging.error(f"Erro inesperado: {e}\n{traceback.format_exc()}")
        logging.flush()
        raise