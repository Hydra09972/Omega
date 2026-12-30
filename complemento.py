import os
from datetime import datetime
from pathlib import Path
from urls_goon import URLS

URLS = {
    "1": ("Youtube", "https://www.youtube.com"),
    "2": ("Insira sua url aqui", "https://www.exemplo.com"),
    "EX": ("Sair da ferramenta", "_"),
    "PP": ("pesquisa exatamente oque voce quer", "_")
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