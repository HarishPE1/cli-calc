# cli-calc

A tiny, dependency-free command-line calculator for quick arithmetic from the terminal.

Features

- Evaluate expressions passed as positional arguments or via the `-e/--expr` flag.
- Interactive REPL for quick calculations.
- No external dependencies; works with Python 3.7+.

Installation

1. (Optional) Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .\.venv\Scripts\activate
```

2. There are no external dependencies. If you add any, list them in `requirements.txt`.

Usage

- Positional args:

  ```bash
  python calculator.py 2 + 3
  # outputs: 5.0
  ```

- Quoted expression:

  ```bash
  python calculator.py -e "10 / 4"
  # outputs: 2.5
  ```

- Interactive REPL:

  ```bash
  python calculator.py
  calc> 5 * 6
  30.0
  calc> quit
  ```

Supported operators

- `+`, `-`, `*`, `/`, `%`, `**`

Notes

- Division by zero prints an error message.
- Input numbers are parsed as floats; results are floats.

License

MIT
