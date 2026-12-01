# Experimentos de Discriminação e Nomeação de Cores

Versão: **v0.1** (primeira versão, em desenvolvimento)

Este projeto contém três programas feitos em Python + PsychoPy:

1. **Discriminação cromática**: o participante vê duas cores lado a lado e responde se são IGUAIS ou DIFERENTES (60 trials).
2. **Nomeação de cores**: o participante vê uma cor, escolhe uma de seis categorias e indica sua confiança na resposta (63 trials).
3. **Calibração**: confere a apresentação na tela (tempo dos quadros, tamanho, posição e cores dos estímulos).

<br>

## 1. Uso no Windows

### Instalação

Instale o **PsychoPy Standalone**, em <https://www.psychopy.org/download.html>. Ele já inclui o Python e todas as bibliotecas usadas pelo projeto (psychopy, numpy e pandas). Após finalizar a instalação, confira se este arquivo existe:

```
C:\Program Files\PsychoPy\python.exe
```

Se o PsychoPy foi instalado em outra pasta, veja a seção 2.

---
### Copiar o projeto

Copie esse repositório inteiro para o computador. Prefira um caminho sem acentos e sem espaços, por exemplo:

```
C:\experimentos\color_experiments
```
---
### Antes da coleta: perfil do monitor

Abra o PsychoPy, vá em **Ferramentas → Monitor Center** e crie um monitor com o mesmo nome definido em `common/config.py` (por padrão, `monitor_coleta`). Preencha a largura da tela, a distância de visualização, a resolução e a calibração de gama.

Para testes, isso pode ser pulado: o programa avisa que o monitor não está calibrado e continua.

---
### Execução

Dê dois cliques no arquivo `.bat` do programa desejado, dentro da pasta `color_experiments`:

| Arquivo | Programa |
|---|---|
| `iniciar_discriminacao.bat` | Discriminação cromática |
| `iniciar_nomeacao.bat` | Nomeação de cores |
| `iniciar_calibracao.bat` | Calibração e validação da tela |

**Se o PsychoPy estiver em outra pasta**, abra o `.bat` no Bloco de Notas e corrija o caminho do `python.exe`. Cada `.bat` tem este formato:

```bat
@echo off
cd /d "%~dp0"
"C:\Program Files\PsychoPy\python.exe" -m discrimination.main
pause
```
<br>

## 2. Uso no Mac

### Instalação

1. Baixe a versão para macOS do **PsychoPy Standalone** (arquivo `.dmg`) e arraste o PsychoPy para a pasta **Aplicativos**.
2. Confira se o Python do PsychoPy está neste caminho:
   ```
   /Applications/PsychoPy.app/Contents/MacOS/python
   ```
   Para verificar: clique com o botão direito em PsychoPy (em Aplicativos) → **Mostrar Conteúdo do Pacote** → `Contents/MacOS`.
---
### Execução

No Mac, os `.bat` não funcionam. Use o arquivo `.command`, que fica na mesma pasta e também abre com dois cliques:

| Arquivo | Programa |
|---|---|
| `iniciar_discriminacao.command` | Discriminação cromática |

Cada `.command` tem este formato (corrija a terceira linha se o PsychoPy estiver em outro lugar):

```bash
#!/bin/bash
cd "$(dirname "$0")"
"/Applications/PsychoPy.app/Contents/MacOS/python" -m naming.main
read -p "Pressione Enter para fechar..."
```
---
### Problemas comuns no Mac

| Problema | Solução |
|---|---|
| O `.command` não abre ou diz "permissão negada" | Rode `chmod +x` no arquivo (veja acima). |
| As teclas não fazem o trial avançar | Ative o Terminal em **Monitoramento de Entrada** e reabra o Terminal. |
| Os estímulos aparecem com metade ou o dobro do tamanho | Use a resolução nativa da tela Retina em `config.py` e no Monitor Center. |
| As cores parecem diferentes de outra tela | Desative True Tone, Night Shift e Brilho automático. |

<br>

## 3. Como é uma sessão

1. O programa confere os arquivos de estímulos. Se houver algum problema, aparece um aviso e a sessão não começa.
2. Abre a janela de **cadastro do participante** (ID, idade, sexo/gênero, escolaridade, profissão, região e diagnóstico cromático).
3. Mostra as **instruções**.
4. Executa os **trials do experimento**.
5. Mostra a tela de finalização.

### Teclas

| Programa | Teclas |
|---|---|
| Discriminação | **I** = iguais, **D** = diferentes |
| Nomeação | **1** Verde, **2** Oliva, **3** Mostarda, **4** Amarelo, **5** Ocre, **6** Marrom (números do topo do teclado) |
| Todos | **ESC** encerra o programa |

Teclas diferentes dessas são ignoradas.

Se a sessão for interrompida (ESC, erro ou queda de energia), os trials já respondidos ficam salvos.

<br>

## 4. Onde ficam os resultados

Tudo é gravado nas pastas `data/` e `logs/`. Exemplo para o participante P001:

| Arquivo | Conteúdo |
|---|---|
| `data/participants/P001_discrimination_cadastro.csv` | Ficha de cadastro do participante |
| `data/P001_discrimination_randomization.csv` | **Plano** da sessão: a sequência sorteada dos trials e a seed. É criado antes do primeiro trial. |
| `data/P001_discrimination_data.csv` | **Resultado** da sessão: a mesma sequência mais as respostas, RTs (ms), horários, versão do programa e seed. É gravado um trial por vez. |
| `logs/P001_discrimination_<data-hora>.log` | Registro técnico da sessão (seed, taxa de atualização do monitor, trials do treino, erros) |

Na nomeação, os nomes trocam `discrimination` por `naming`.

**O programa nunca sobrescreve dados.** Se já existirem dados de um ID naquele experimento, o cadastro pede outro ID. Para repetir um teste com o mesmo ID, apague antes os arquivos dele em `data/`.

<br>

## 5. Estrutura das pastas

```
color_experiments/
├── common/            módulos usados pelos dois experimentos
├── discrimination/    programa de discriminação
├── stimuli/           arquivos de estímulos
├── data/              dados dos participantes (gerada pelo programa)
├── logs/              logs das sessões (gerada pelo programa)
├── iniciar_*.bat      atalhos para rodar cada programa
└── README.md          este arquivo
```
---
### `common/` — módulos compartilhados

| Arquivo | O que contém |
|---|---|
| `config.py` | **Todas as configurações**: versão do programa, seed, caminhos dos arquivos, tempos de fixação e intervalo, teclas, dados do monitor, cores e tamanhos dos estímulos. É o único arquivo que normalmente precisa ser editado. |
| `stimuli.py` | Lê os arquivos de estímulos e confere se estão corretos (colunas, valores vazios, RGB entre 0 e 255, IDs repetidos, número de estímulos). Também monta os 20 pares adjacentes e verifica se o treino usa cores diferentes das experimentais. |
| `display.py` | Abre a janela do PsychoPy e apresenta fixação, estímulos, pares e mensagens. As cores vão para a tela exatamente como estão no CSV. |
| `participant.py` | Janela de cadastro do participante e gravação da ficha. |
| `randomization.py` | Sorteia a sequência de trials a partir da seed e grava o arquivo de randomização. |
| `data.py` | Grava os dados trial a trial e cria os logs. |

---
### `discrimination/` — Programa 1

| Arquivo | O que contém |
|---|---|
| `main.py` | Sequência da sessão: cadastro → instruções → treino → 60 trials → fim. |
| `trial.py` | Um trial: fixação (500 ms) → par de cores → resposta → intervalo (500 ms). |

---

### `stimuli/`

| Arquivo | O que contém |
|---|---|
| `estimulos_21.csv` | Os 21 estímulos experimentais (S01–S21). |

O arquivo tem as colunas: `Stimulus_ID, J', a', b', RGB_R, RGB_G, RGB_B, stimulus_order`. A coluna `stimulus_order` define a sequência do contínuo de cores, usada para formar os pares adjacentes.

> **Atenção:** os valores atuais do arquivo são **fictícios**, apenas para teste.

<br>

## 6. Tarefas comuns

**Mudar teclas, tempos, cores ou tamanhos:** edite `common/config.py`.

**Reproduzir a sequência de uma sessão:** copie a seed do arquivo de randomização do participante para a configuração da seed em `common/config.py`. Depois do teste, volte a configuração para `None`; caso contrário, todos os participantes recebem a mesma sequência.

**Trocar o número de estímulos de treino:** atualize também o número de estímulos de treino em `common/config.py`.
