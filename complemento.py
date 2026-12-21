import os
from datetime import datetime
from pathlib import Path

URLS = {
    "1": ("google", "https://www.google.com"),
    "2": ("digite sua url aqui", "https://www.exemplo.com"),
}    


terminais = {
    "konsole": ("--noclose", "-e"),
    "gnome-terminal": ("--wait", "--",),
    "xfce4-terminal": ("--hold", "-x"),
}

def limpar(): return os.system("cls" if os.name == "nt" else "clear")
def tempo(): return datetime.now().strftime("%D:[%Hh:%Mm:%Ss]")
def logs(tipo, mensagem): return F"({tempo()}): [{tipo.upper()}] >>> {mensagem}"

def escrever_log(tipo, mensagem):
    pasta = Path(__file__).parent
    arquivo = pasta / "logs.txt"
    with open(arquivo, "a", encoding="utf-8") as file:
        file.write(logs(tipo,mensagem) + "\n")
if __name__ == "__main__":
    print("escrafetei um frumbus")