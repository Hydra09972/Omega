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
        print("[EX]: Sair da ferramenta")
        print("[PP]: pesquise exatamente oque voce quer\n")
        print("Digite sua decisao logo abaixo:")
        decisao = input(">>>").strip().lower()
        if  decisao in URLS:
            pesquisar(verificar_url(URLS[decisao][1]))
            print("Verifique seu navegador padrao")
            input("Pressione ENTER pra continuar...")
        else:
            print("Decisao nao reconhecida!")
            time.sleep(3)
        match decisao:
            case "ex":
                print("\nSaindo...")
                escrever_log("ok", "sessao encerrada")
                break
            case "pp":
                print("\nDigite logo abaixo oque voce quer pesquisar exatamente:")
                pesquisa = input(">>>")
                pesquisar(pesquisa)
                input("Pressione ENTER pra continuar...")
    limpar()
                    
if __name__ == "__main__":
    painel()