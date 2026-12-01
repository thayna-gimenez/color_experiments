# Deve permitir registrar os dados necessários ao experimento
# ID, idade, sexo/gênero, escolaridade, profissão (quando aplicável), região, diagnóstico cromático
# O diagnóstico cromático poderá ser registrado como informação previamente obtida pelos procedimentos definidos no protocolo.

import csv
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path

from psychopy import gui

GENDER = ["Feminino", "Masculino", "Outro", "Prefere não informar"]
SCHOOLING = ["Fundamental", "Médio", "Superior incompleto", "Superior completo", "Pós-graduação"]
REGION = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]
DIAGNOSIS = ["Tricromata normal", "Protan", "Deutan", "Tritan", "Não avaliado"]

@dataclass
class Participant:
    participant_id: str
    age: int
    sex_gender: str
    education: str
    profession: str
    region: str
    color_diagnosis: str

def register(experiment, data_folder):
    while True:
        fields = {
            "ID (ex.: P001)": "",
            "Idade": "",
            "Sexo/gênero": GENDER,
            "Escolaridade": SCHOOLING,
            "Profissão (opcional)": "",
            "Região": REGION,
            "Diagnóstico cromático": DIAGNOSIS,
        }

        dlg = gui.DlgFromDict(fields, title=f"Cadastro — {experiment}", order=list(fields.keys()))
        if not dlg.OK: return None

        # Coleta os valores dos campos de entrada
        pid = fields["ID (ex.: P001)"].strip().upper()
        age = fields["Idade"].strip()

        # Validações simples
        if not pid:
            gui.warnDlg(prompt="Informe o ID do participante.")
            continue
        if not age.isdigit():
            gui.warnDlg(prompt="A idade deve ser um número inteiro.")
            continue
        if (Path(data_folder) / f"{pid}_{experiment}.csv").exists():
            gui.warnDlg(prompt=f"Já existem dados de {pid} neste experimento. Use outro ID.")
            continue

        # Cria e retorna o objeto Participant
        return Participant(
            participant_id=pid,
            age=int(age),
            sex_gender=fields["Sexo/gênero"],
            education=fields["Escolaridade"],
            profession=fields["Profissão (opcional)"],
            region=fields["Região"],
            color_diagnosis=fields["Diagnóstico cromático"]
        )

def save_participant_data(participant: Participant, experiment: str, data_folder: str):
    data_path = Path(data_folder) / "participants"
    data_path.mkdir(parents=True, exist_ok=True)
    file = data_path / f"{participant.participant_id}_{experiment}.csv"

    data = asdict(participant)
    data["timestamp"] = datetime.now().isoformat()

    with open(file, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=data.keys())
        writer.writeheader()
        writer.writerow(data)

    return file

# Main para testar apenas o cadastro de participante.
if __name__ == "__main__":
    participant = register("Teste")
    if participant:
        print(f"Participante registrado: {participant}")
        save_participant_data(participant, "Teste")
        print("Dados salvos com sucesso.")
    else:
        print("Registro cancelado.")