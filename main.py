from presentación import menu_principal


if __name__ == "__main__":
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C o cierre de la entrada: se sale sin mostrar un error técnico
        print("\n\nAplicación cerrada por el usuario.")
