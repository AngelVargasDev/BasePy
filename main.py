"""
Punto de entrada principal de la aplicación Sistema Oxxitos
"""
from login_window import LoginWindow


def main() -> None:
    login = LoginWindow()
    login.mainloop()


if __name__ == "__main__":
    main()


