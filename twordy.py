#!/data/data/com.termux/files/usr/bin/python3
import itertools
import sys

VERSION = "1.0"

def generator(text: str,
              length: int = 8,
              n: int = 3,
              file: str = "",
              batch: int = 16):
    """
    twordy - Common User Profiler & Password generator
    by Rocky

    text   : Informations about the target separated by spaces (required)
    length : Minimum length of the generated password (default: 8)
    n      : How many pieces of information to combine (default: 3)
    file   : Output file (default: print to stdout)
    batch  : How many passwords to generate before writing/printing (default: 16)
    """
    text = text.split()

    if "<SPACE>" in text:
        text[text.index("<SPACE>")] = " "

    if n > len(text):
        print(f"twordy: warning: n={n} is larger than number of tokens ({len(text)}). No passwords will be generated.",
              file=sys.stderr)
        return

    passwords = []

    def flush():
        if not passwords:
            return
        if file:
            with open(file, "a") as f:
                f.write("\n".join(passwords) + "\n")
        else:
            print("\n".join(passwords))
        passwords.clear()

    for p in itertools.permutations(text, n):
        password = "".join(p)
        if len(password) >= length:
            passwords.append(password)
            if len(passwords) >= batch:
                flush()

    flush()


class CMD:
    OPTIONS = {
        "-l": "length",
        "--length": "length",
        "-n": "count",
        "--count": "count",
        "-f": "file",
        "--file": "file",
        "-b": "batch",
        "--batch": "batch",
    }

    def __init__(self, defaults=None):
        self.defaults = defaults or {
            "length": 8,
            "count": 3,
            "file": "",
            "batch": 16,
        }

        self.length = self.defaults["length"]
        self.n = self.defaults["count"]
        self.file = self.defaults["file"]
        self.batch = self.defaults["batch"]
        self.text = None

    def error(self, message):
        print(f"twordy: error: {message}", file=sys.stderr)
        print("Try 'twordy --help' for more information.", file=sys.stderr)
        raise SystemExit(2)

    def help(self):
        options = [
            ("-h, --help", "Display this help message and exit."),
            ("-l, --length N",
             f"Set the minimum length. Default: {self.defaults['length']}"),
            ("-n, --count N",
             f"Set the number of text elements. Default: {self.defaults['count']}"),
            ("-f, --file FILE",
             "Specify an output file."),
            ("-b, --batch N",
             f"Set the batch size. Default: {self.defaults['batch']}"),
        ]

        width = max(len(option[0]) for option in options)

        print(f"""
twordy
{'─' * 60}
Common User Profiler & Password generator
by Rocky
{'─' * 60}

USAGE
    twordy <text> [OPTIONS]

OPTIONS""")

        for name, description in options:
            print(f"    {name:<{width}}    {description}")

        print(f"""
EXAMPLES
    twordy "hello world example"
    twordy "hello world" --length 12
    twordy "hello world" --count 2
    twordy "hello world" --file output.txt

{'─' * 60}
""")

    def parse(self, args=None):
        if args is None:
            args = sys.argv[1:]
        else:
            args = list(args)

        if "--help" in args or "-h" in args:
            self.help()
            raise SystemExit(0)

        positional = []
        values = {}

        i = 0
        while i < len(args):
            arg = args[i]

            if arg.startswith("-"):
                key, separator, value = arg.partition("=")

                if key not in self.OPTIONS:
                    self.error(f"unknown option '{key}'")

                name = self.OPTIONS[key]

                if separator:
                    if not value:
                        self.error(f"missing value for '{key}'")
                else:
                    i += 1
                    if i >= len(args) or args[i].startswith("-"):
                        self.error(f"expected a value after '{key}'")
                    value = args[i]

                if name in values:
                    self.error(f"option '{key}' specified more than once")

                values[name] = value
            else:
                positional.append(arg)

            i += 1

        if not positional:
            self.error("missing required text argument")

        self.text = " ".join(positional)

        integer_options = {
            "length": "length",
            "count": "n",
            "batch": "batch",
        }

        for option, attribute in integer_options.items():
            if option not in values:
                continue

            try:
                number = int(values[option])
            except ValueError:
                self.error(f"'{option}' must be an integer")

            if number <= 0:
                self.error(f"'{option}' must be greater than zero")

            setattr(self, attribute, number)

        if "file" in values:
            self.file = values["file"]

        return self


def main():
    cmd = CMD()
    cmd.parse()
    generator(cmd.text, cmd.length, cmd.n, cmd.file, cmd.batch)


if __name__ == "__main__":
    main()
