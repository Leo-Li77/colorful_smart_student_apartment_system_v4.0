"""ANSI color helpers used by the console UI."""


class ColorStore:

    def red(self, string: str) -> str:
        return "\u001B[31m" + string + "\u001B[0m"

    def green(self, string: str) -> str:
        return "\u001B[32m" + string + "\u001B[0m"

    def blue(self, string: str) -> str:
        return "\u001B[34m" + string + "\u001B[0m"

    def yellow(self, string: str) -> str:
        return "\u001B[33m" + string + "\u001B[0m"

    def purple(self, string: str) -> str:
        return "\u001B[35m" + string + "\u001B[0m"

    def cyan(self, string: str) -> str:
        return "\u001B[36m" + string + "\u001B[0m"

    def brightBlue(self, string: str) -> str:
        return "\033[94m" + string + "\033[0m"
