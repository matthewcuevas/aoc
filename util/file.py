class file:

    def read(path: str):
        lines = []
        with open(path, "r", encoding="utf-8") as file:
            lines = file.read().splitlines()

        return lines