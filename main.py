from src.config import AppConfig
from src.app import ImageToPPTApp


def main():
    app = ImageToPPTApp(AppConfig())
    app.run()


if __name__ == "__main__":
    main()