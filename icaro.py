import time
import sys


def write(text, speed, cor="yellow"):
    """Escreve o texto letra por letra com efeito de digitação."""
    linha = ""

    for lyrics in text:
        linha += lyrics
        sys.stdout.write(f"\r\033[{get_color_code(cor)}m{linha}\033[0m")
        sys.stdout.flush()
        time.sleep(speed)

    print(f"\r\033[1m\033[{get_color_code(cor)}m{text}\033[0m")
    time.sleep(0.6)


def get_color_code(cor):
    """Retorna o código ANSI para a cor especificada."""
    cores = {
        "yellow": "93",
        "green": "92",
        "cyan": "96",
        "red": "91",
        "magenta": "95",
        "blue": "94",
        "white": "97",
        "orange": "33",
    }
    return cores.get(cor.lower(), "93")


def sing():
    """Executa a música 'Pense em Mim'."""

    print("\n\033[1m\033[96m" + "=" * 50)
    print(" 🎵 Pense em Mim 🎵")
    print("=" * 50 + "\033[0m\n")
    time.sleep(1)

    # --- Se lembre ---
    write("Se lembre que eu há muito tempo te amo", 0.10, "blue")
    write("Te amo, te amo", 0.16, "blue")
    write("Quero fazer você feliz", 0.12, "blue")
    write("Vamos pegar o primeiro avião", 0.10, "cyan")
    write("Com destino à felicidade", 0.10, "cyan")
    write("A felicidade pra mim é você", 0.10, "cyan")
    print()

    # --- Refrão novo ---
    write("Pense em mim, chore por mim", 0.12, "orange")
    write("Liga pra mim, não, não liga pra ele", 0.10, "orange")
    write("Pense em mim, chore por mim", 0.12, "orange")
    write("Liga pra mim, não, não liga pra ele", 0.10, "orange")
    write("Pra ele, não chore por ele", 0.12, "yellow")
    print()

    write("Pense em mim, chore por mim", 0.12, "orange")
    write("Liga pra mim, não, não liga pra ele", 0.10, "orange")
    write("Pense em mim, chore por mim", 0.12, "orange")
    write("Liga pra mim, não, não liga pra ele", 0.10, "orange")
    write("Pra ele, não chore por ele", 0.12, "yellow")
    write("Pense em mim, chore por mim", 0.12, "orange")
    print()

    # --- Final ---
    write("Pense... em mim...", 0.22, "cyan")
    print()

    print("\n\033[1m\033[96m" + "=" * 50)
    print(" 🎵 Fim 🎵")
    print("=" * 50 + "\033[0m\n")


# Executa
sing()