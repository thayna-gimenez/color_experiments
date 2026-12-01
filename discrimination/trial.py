# Fluxo de um trial: fixação (500ms) -> par de estímulos -> resposta do participante -> intervalo (500ms)

from common import config
from common.data import end_session

# Executa um trial de discriminação cromática, mostrando um par de estímulos e registrando a resposta do participante.
def run_trial(display, keyboard, sti1, sti2, position_sti1):
    display.fixate_for(config.FIXACAO_DISCRIMINACAO)

    if position_sti1 == "left":
        left, right = sti1, sti2
    else:
        left, right = sti2, sti1

    keyboard.clearEvents()
    display.show_pair(left, right, clock=keyboard.clock)

    valid_keys = [config.DISCRIMINATION_KEYS] + [config.EXIT_KEY]
    keys = keyboard.waitKeys(keyList=valid_keys, waitRelease=False, clear=False)[0]

    if keys.name == config.EXIT_KEY:
        end_session()

    display.blank_for(config.INTERVALO_DISCRIMINACAO)

    return {
        "response": config.DISCRIMINATION_KEYS[keys.name],
        "response_key": keys.name,
        "RT_ms": round(keys.rt * 1000, 1),
    }