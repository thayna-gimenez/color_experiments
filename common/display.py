# Janela experimental e apresentação dos estímulos (PsychoPy).
# Cores são em rgb255, os valores do CSV vão direto para a tela
# Tamanhos são em graus de ângulo visual, e são convertidos para pixels na hora de desenhar os estímulos.
# Duração de fixação e intervalo são contadas em quadros, para precisão.

from psychopy import core, visual, event, monitors
from common import config

class Display:
    def __init__(self, full_screen=config.FULL_SCREEN):
        monitor = monitors.Monitor(config.MONITOR_NAME, 
                                   width=config.WIDTH_CM, 
                                   distance=config.DISTANCE_CM)
        monitor.setSizePix(config.RESOLUTION)
        
        self.window = visual.Window(
            size=config.RESOLUTION,
            monitor=monitor,
            color=config.BACKGROUND_COLOR,
            fullscr=full_screen,
            units="deg",
            colorSpace="rgb255"
        )

        # ESC encerra o experimento a qualquer momento
        event.globalKeys.add(key="escape", func=self.close, name="sair")

        self.window.mouseVisible = False

        # Taxa de atualização real do monitor (usa 60 Hz se não conseguir medir)
        self.fps = self.window.getActualFrameRate() or 60.0

        # Objetos visuais criados uma única vez
        self.fixation = visual.TextStim(self.window, text="+", height=1.0,
                                       color=config.TEXT_COLOR, colorSpace="rgb255")
        self.text = visual.TextStim(self.window, text="", height=0.8, wrapWidth=30,
                                     color=config.TEXT_COLOR, colorSpace="rgb255")
        self.question = visual.TextStim(self.window, text="", height=0.8, pos=(0, -4),
                                        color=config.TEXT_COLOR, colorSpace="rgb255")
        self.center = self.square(0)
        self.left = self.square(-config.SEPARATION_DIST / 2)
        self.right = self.square(config.SEPARATION_DIST / 2)

    def square(self, x):
        return visual.Rect(self.window, width=config.STIMULI_SIZE, height=config.STIMULI_SIZE,
                            pos=(x, 0), lineColor=None, colorSpace="rgb255")

    # Mostra o que 'desenhar' produz durante um número exato de quadros.
    def show_for(self, draw, seconds):
        n_frames = round(seconds * self.fps)
        for _ in range(n_frames):
            draw()
            self.window.flip()

    # Mostra a cruz de fixação durante um número exato de quadros.
    def fixate_for(self, seconds):
        self.show_for(self.fixation.draw, seconds)

    # Mostra uma tela em branco durante um número exato de quadros.
    def blank_for(self, seconds):
        self.show_for(lambda: None, seconds)

    # Mostra um estímulo no centro da tela e devolve o instante do onset.
    # Se um relógio for passado, ele é zerado exatamente no onset.
    def show_stimulus(self, stimulus, clock=None, question=None):
        self.center.fillColor = stimulus.rgb
        self.center.draw()

        if question:
            self.question.text = question
            self.question.draw()

        if clock is not None:
            self.window.callOnFlip(clock.reset)
        
        return self.window.flip()

    # Mostra dois estímulos lado a lado e devolve o instante do onset.
    def show_pair(self, stimulus_left, stimulus_right, clock=None):
        self.left.fillColor = stimulus_left.rgb
        self.right.fillColor = stimulus_right.rgb
        self.left.draw()
        self.right.draw()

        if clock is not None:
            self.window.callOnFlip(clock.reset)
        
        return self.window.flip()

    # Mostra instruções na tela e espera uma tecla do usuário.
    def show_message(self, text, keys=("space",)):
        self.text.text = text
        self.text.draw()
        self.window.flip()
        return event.waitKeys(keyList=list(keys))[0]

    # Fecha a janela experimental.
    def close(self):
        self.window.close()
        core.quit()

# Se este arquivo for executado diretamente, cria uma janela experimental e mostra uma mensagem de teste.
if __name__ == "__main__":
    from common.stimuli import load_stimuli, adjacent_stimuli

    stimuli = load_stimuli("stimuli/estimulos_21.csv")
    display = Display(full_screen=False)
    display.show_message("Teste dos estímulos.\nPressione ESPAÇO para avançar.")

    # Para nomeação dos estímulos, mostra o ID e a cor em RGB255.
    # Fixação de 1 segundo, estímulo, espera por tecla e intervalo de 0.5 segundos.
    for est in stimuli:
        display.fixate_for(config.NAMING_TIME)
        display.show_stimulus(est, question=f"{est.id}  {est.rgb}")
        event.waitKeys(keyList=["space"])
        display.blank_for(config.BREAK_TIME)

    # Para discriminação dos estímulos, mostra pares de estímulos lado a lado.
    # Fixação de 0.5 segundos, estímulos, espera por tecla e intervalo de 0.5 segundos.
    for sti1, sti2 in adjacent_stimuli(stimuli):
        display.fixate_for(config.DISCRIMINATION_TIME)
        display.show_pair(sti1, sti2)
        event.waitKeys(keyList=["space"])
        display.blank_for(config.BREAK_TIME)

    display.close()