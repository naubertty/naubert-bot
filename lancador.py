"""Lancador do Professor Online para uso em computador (executavel Windows/Linux).

Faz tres coisas antes de subir o sistema:
1. Guarda o banco e as copias de seguranca numa pasta do usuario
   (%LOCALAPPDATA%\\ProfessorOnline no Windows), que nao se perde ao trocar o executavel.
2. Le o arquivo ProfessorOnline.env ao lado do executavel, se existir (ESCOLA_NOME, ADMIN_CPF etc.).
3. Escolhe uma porta livre, abre o navegador no endereco do sistema e sobe o servidor.

Rodar sem empacotar:  python3 lancador.py
"""
import os
import socket
import sys
import threading
import time
import webbrowser


def pasta_do_programa():
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def pasta_de_dados():
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    pasta = os.path.join(base, "ProfessorOnline")
    os.makedirs(pasta, exist_ok=True)
    return pasta


def carregar_env(caminho):
    """Le CHAVE=VALOR por linha. Nao sobrescreve variaveis ja definidas."""
    if not os.path.isfile(caminho):
        extra = " (existe ProfessorOnline.env.txt: renomeie tirando o .txt)" if os.path.isfile(caminho + ".txt") else ""
        print(f"Arquivo de configuracao nao encontrado: {caminho}{extra}")
        return
    print(f"Configuracao lida de: {caminho}")
    with open(caminho, encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if not linha or linha.startswith("#") or "=" not in linha:
                continue
            chave, valor = linha.split("=", 1)
            os.environ.setdefault(chave.strip(), valor.strip().strip('"').strip("'"))


def porta_livre():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def abrir_navegador(porta):
    time.sleep(1.5)
    webbrowser.open(f"http://127.0.0.1:{porta}/login")


def main():
    programa = pasta_do_programa()
    carregar_env(os.path.join(programa, "ProfessorOnline.env"))
    os.environ.setdefault("NAUBERT_DB", os.path.join(pasta_de_dados(), "app.db"))
    os.environ.setdefault("MODO_DEMO", "0")
    porta = int(os.environ.get("PORT") or porta_livre())
    os.environ["PORT"] = str(porta)

    import app  # so importa depois de definir o banco e as variaveis

    print("Professor Online iniciando.")
    print(f"Endereco: http://127.0.0.1:{porta}/login")
    print("Para encerrar, feche esta janela.")
    threading.Thread(target=abrir_navegador, args=(porta,), daemon=True).start()
    app.iniciar()


if __name__ == "__main__":
    main()
