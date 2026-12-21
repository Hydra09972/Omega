import os
import sys
from core import abrir_terminal
from complemento import escrever_log

digitado = ""
if __name__ == "__main__":    
    gatilho = None #insera seu gatilho aqui
    if not gatilho:
        escrever_log("erro", "gatilho nao encontrado")
        sys.exit("ERRO! favor verificar os logs")
    gatilho = gatilho.lower()
    if os.name == "nt":
        from pynput import keyboard
        def ao_pressionar(tecla: keyboard.Key | keyboard.KeyCode) -> None:
            global digitado

            char = getattr(tecla, "char", None)
            if char is None:
                digitado = ""
                return

            digitado = (digitado + char.lower())[-len(gatilho):]

            if digitado == gatilho:
                digitado = ""
                abrir_terminal()
        
        with keyboard.Listener(on_press=ao_pressionar) as listener:
            listener.join() 
    else:
        from select import select

        from evdev import InputDevice, ecodes, list_devices
        def achar_teclados():
            teclados = {}
            for caminho in list_devices():
                dispositivo = InputDevice(caminho)
                if ecodes.KEY_Q in dispositivo.capabilities().get(ecodes.EV_KEY, []):
                    teclados[dispositivo.fd] = dispositivo
            return teclados


        teclados = achar_teclados()
        if not teclados:
            escrever_log("erro", "Nenhum teclado disponivel, porfavor verificar as permissoes do seu input")
            sys.exit("ERRO!Favor verificar os logs")
            


        while True:
            prontos, _, _ = select(teclados, [], [])
            for fd in prontos:
                for evento in teclados[fd].read():
                    if evento.type != ecodes.EV_KEY or evento.value != 1:
                        continue

                    nome = ecodes.KEY.get(evento.code)
                    if isinstance(nome, str) and len(nome) == 5:
                        digitado = (digitado + nome[-1].lower())[-len(gatilho):]
                    else:
                        digitado = ""

                    if digitado == gatilho:
                        abrir_terminal()
                        digitado = ""