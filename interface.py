import time
from core import (
    pesquisar,
    verificar_url
    )
from complemento import(
    URLS,
    limpar,
    escrever_log
)

def arte():
    limpar()
    escrever_log("ok", "arte carregada")
    print("""▒█████   ███▄ ▄███▓▓█████   ▄████  ▄▄▄      
▒██▒  ██▒▓██▒▀█▀ ██▒▓█   ▀  ██▒ ▀█▒▒████▄    
▒██░  ██▒▓██    ▓██░▒███   ▒██░▄▄▄░▒██  ▀█▄  
▒██   ██░▒██    ▒██ ▒▓█  ▄ ░▓█  ██▓░██▄▄▄▄██ 
░ ████▓▒░▒██▒   ░██▒░▒████▒░▒▓███▀▒ ▓█   ▓██▒
░ ▒░▒░▒░ ░ ▒░   ░  ░░░ ▒░ ░ ░▒   ▒  ▒▒   ▓▒█░
  ░ ▒ ▒░ ░  ░      ░ ░ ░  ░  ░   ░   ▒   ▒▒ ░
░ ░ ░ ▒  ░      ░      ░   ░ ░   ░   ░   ▒   
    ░ ░         ░      ░  ░      ░       ░  ░""")
    print("\n")

def painel():
    escrever_log("ok", "ferramenta inicializada")
    while True:
        arte()
        for endereco, (conteudo, _) in URLS.items():
            print(F"[{endereco}]: {conteudo}")
        print("Digite sua decisao logo abaixo:")
        decisao = input(">>>").strip().upper()
        if  decisao in URLS:
            match decisao:
                case "EX":
                    print("Saindo...")
                    time.sleep(1)
                    break
                case "PP":
                    print("Digite logo abaixo exatamente oque vc quer pesquisar:")
                    pesquisa = input(">>>")
                    pesquisar(verificar_url(pesquisa))
                    input("Pressione ENTER pra continuar...")
                case _:
                    pesquisar(verificar_url(URLS[decisao][1]))
                    print("Verifique seu navegador padrao")
                    input("Pressione ENTER pra continuar...")
        else:
            escrever_log("erro", F" escolha: {decisao} Nao encontrada")
            print("Escolha nao encontrada")
            time.sleep(2)
    limpar()
                    
if __name__ == "__main__":
    painel()