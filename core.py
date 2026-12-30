import sys
import shutil
import webbrowser
import subprocess
from pathlib import Path
from complemento import (
    terminais,
    escrever_log
)

def abrir_terminal():
    pasta = Path(__file__).parent
    arquivo = pasta / "interface.py"
    match sys.platform:
        case "win32":
            subprocess.Popen(
                [
                    sys.executable,
                    arquivo
                ],
                cwd=pasta,
                creationflags=subprocess.CREATE_NEW_CONSOLE
            )
        case "linux":
            for terminal in terminais:
                if shutil.which(terminal):
                    try:
                        subprocess.Popen(
                            [
                                terminal,
                                terminais[terminal][0],
                                terminais[terminal][1],
                                sys.executable,
                                arquivo
                            ],
                            cwd=pasta
                        )
                        escrever_log("ok", "terminal aberto com sucesso")
                        break
                    except FileNotFoundError:
                        escrever_log("erro", "terminal nao encontrado")
            else:
                escrever_log("erro", "nenhum terminal compativel encontrado")

def verificar_url(url: str) -> str:
    if url.startswith(("http://","https://")):
        escrever_log("ok", "url verificada com sucesso")
        return url
    else:
        return f"https://www.google.com/search?q={url.replace(' ', '+')}"

def pesquisar(url):
    escrever_log("aviso", F"entrando em:  {url}")
    if webbrowser.open(url):
        escrever_log("ok", "pesquisado com sucesso!")
    else:
        escrever_log("falha", "nao foi possivel realizar a pesquisa")

if __name__ == "__main__":
    print("Panam, tamtam panam")