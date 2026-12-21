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
        elif decisao == "ex":
            escrever_log("ok", "sessao encerrada")
            print("saindo...")
            time.sleep(1)
            break
        elif decisao == "pp":
            print("\nDigite exatamente oque voce anseia logo abaixo:")
            escolha = input(">>>").strip()
            if escolha:
                pesquisar(verificar_url(escolha))
                print("\nVerifique seu navegador padrao")
                input("Pressione ENTER pra continuar...")
        else:
            print("Decisao nao reconhecida!")
            time.sleep(3)
    limpar()
                    
if __name__ == "__main__":
    painel()