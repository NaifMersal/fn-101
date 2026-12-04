# AAI Week 1 reference coverage

Use this map to find each topic in FN-101. The second column points to a core lesson or an optional walkthrough. Setups and package walkthroughs can be explored independently.

[AAI Week 1 reference, pinned revision](https://github.com/HassanAlgoz/AAI/blob/bfee8bf14e767209b49ac487dea8e97358f95b1e/W1/W1_Reference.md)

| Reference topic | Where to learn it |
|---|---|
| Shell navigation, working directory, environment variables and PATH | [Shell walkthrough](#shell-walkthrough), optional setup |
| A virtual environment, activation, installing packages and running a script | [Environment walkthrough](#environment-walkthrough), independent tooling reference |
| VS Code, JupyterLab, Google Colab | [Editors and notebooks](#editors-and-notebooks), independent tooling reference |
| None, Boolean, integer, float and string literals, conversions, precedence | Days 1 and 2, [values and operators](language.py) for other bases, scientific notation and complex numbers |
| Arithmetic, assignment, comparison, logic, membership, identity, truthiness | Days 1 and 2, [values and operators](language.py) for matrix multiplication, bitwise operators, augmented assignment and the assignment expression |
| Comments, pass, Ellipsis, if/elif/else, conditional expression, match, for/while, break/continue/else | Day 2 and [control-flow examples](language.py) |
| assert, try/except/else/finally, raise and exception chaining, with and file modes | Days 3 and 4 and [exceptions and files](standard_library.py) |
| Strings, escape sequences, indexing and slicing, methods, bytes, raw strings and formatting | Days 1 and 3 and [built-in types](language.py) |
| List, tuple, set and dictionary creation, indexing, changes, methods, iteration, comprehension and unpacking | Day 2 and [built-in types](language.py) |
| Functions, positional and keyword arguments, defaults, annotation, and scope | Day 3 functions and [function examples](functions.py) |
| Variadic, positional-only and keyword-only arguments, lambda, recursion, closures, global and nonlocal | [Function examples](functions.py), after Day 3 |
| Generators, iterator protocol and decorators | [Extension examples](functions.py) |
| Built-ins for I/O, math, sequences, traversal, type checks, binary data, representation, inspection and debugging | [Built-in function guide](#built-in-function-guide) and [function examples](functions.py) |
| OOP, encapsulation, inheritance and polymorphism | Day 4's four core labs and [further object examples](records.py) |
| System, utilities and file modules, including os, sys, time, shutil, math, random, itertools, functools, typing, timeit, pathlib, json, csv, base64 and pickle | Day 3 files and [standard-library examples](standard_library.py) |
| Custom and nested modules, package imports, `main` and the entry-point guard | Day 3 imports and [custom package walkthrough](#custom-package-walkthrough) |
| Third-party UI and API packages, including Typer, Streamlit, HTTPX and FastAPI | [Package walkthrough](#package-walkthrough), after Day 4 |

## Shell walkthrough

Open the course folder in your terminal. Run `pwd`, list the files, use `cd labs` to move into the lab folder, and `cd ..` to return. A path starting at the filesystem root is absolute. A relative path starts from the working directory. In a shell, `.` is the current folder, `..` its parent, and `~` your home folder. In a Unix shell `cd -` returns to the previous directory. In PowerShell, `Push-Location labs` and `Pop-Location` give a portable way to practise returning.

| Task | PowerShell | macOS or Linux shell | Windows Command Prompt |
|---|---|---|---|
| Show your location | `Get-Location` or `pwd` | `pwd` | `cd` |
| List files | `dir` or `ls` | `ls` | `dir` |
| Find a Python command | `Get-Command py` or `where.exe python` | `which python3` or `command -v python3` | `where python` |
| See PATH | `echo $env:PATH` | `echo "$PATH"` | `echo %PATH%` |
| Set a practice variable | `$env:FN101_MODE = "practice"` | `export FN101_MODE=practice` | `set FN101_MODE=practice` |
| Read the practice variable | `echo $env:FN101_MODE` | `echo "$FN101_MODE"` | `echo %FN101_MODE%` |

The shell searches the directories in PATH in order when you give it a command name. On Unix, `env` lists the current environment variables. PowerShell uses `Get-ChildItem Env:` and Command Prompt uses `set`.

## Environment walkthrough

The core labs use plain Python. To explore the reference commands independently, create a separate scratch directory and open a terminal there. FN-102 teaches how to lock a project environment.

```text
uv venv -p 3.11
```

An environment stores Python packages for one project. To activate this environment, use the command for your shell.

- macOS or Linux with bash or zsh: `. .venv/bin/activate`
- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
- Windows Command Prompt: `.venv\Scripts\activate.bat`

After activation run `uv pip install jupyterlab`, then `jupyter lab`. To run a script without activating first, save `print("Python is running")` in `script.py` and use `uv run script.py`. Activation changes the environment your shell searches first. A locked project sync installs the versions declared in its lock file.

The reference also uses `uv pip install jupyter`. That package installs a wider Jupyter toolkit into the scratch environment.

## Editors and notebooks

Open a saved `.py` file in VS Code or VSCodium and run it from the terminal. In JupyterLab, create a notebook with a cell assigning a value and another printing it. Use **Restart Kernel and Run All Cells** to run both from fresh memory. In Google Colab you can use the same self-contained example.

## Values, operators and built-in types

Run `python -X utf8 labs/reference/language.py` from the course folder. Change one value at a time and predict the result.

| What to explore | Names to try |
|---|---|
| Literal spelling and conversion | `None`, `True`, `False`, integer separators, binary `0b`, octal `0o`, hexadecimal `0x`, scientific notation, `j` for complex numbers, quoted and triple-quoted strings. Try `int`, `float`, `complex`, `bool`, and `int(text, base=...)`. |
| Operators | Arithmetic `+ - * / % // ** @`, assignment `= += -= *= /= %= //= **= @= :=`, comparisons `< > <= >= == !=`, logic `and or not`, bitwise `& \| ^ ~`, membership `in` and `not in`, identity `is` and `is not`. Parentheses show the order of evaluation. |
| Truthiness | `None`, numeric zero and empty strings or containers are false in a condition. Nonzero numbers and nonempty containers, including the string `"False"`, are true. |
| String operations and escapes | A string is immutable. Try indexing, slicing, adjacent literals, `+`, `*`, `in` and a loop. Inspect `\\`, escaped quotes, `\n`, `\t`, `\b`, `\r`, a backslash-newline, `\x5a` and `\u0623`. Compare raw strings, byte strings, f-strings and ordinary Unicode strings. |
| String methods | Case: `upper lower title capitalize swapcase casefold`. Split and join: `split rsplit splitlines join partition rpartition`. Tests: `startswith endswith isnumeric isdecimal isdigit isalpha isalnum isascii isidentifier isprintable isspace islower isupper istitle`. Search: `find rfind index rindex count`. Change or clean: `replace expandtabs format format_map removeprefix removesuffix strip lstrip rstrip`. Align: `center ljust rjust zfill`. Represent: `encode translate maketrans`. |
| Formatting | Compare f-strings, percent formatting, and `string.Template`. Try a fill character, alignment, sign, zero fill, width, grouping and precision with `d` and `f`. |
| Lists | Mutable, with indexed access, slicing with a step, replacement, slice assignment and `del`. Try `append insert extend pop remove clear index count reverse sort copy`. Use `slice()`, a nested comprehension, starred packing and unpacking. |
| Tuples | Immutable, with indexing and slicing. A one-element tuple needs a trailing comma. Try `count index`, unpacking with a star and `tuple(value for value in items)`. |
| Sets | Mutable collections of distinct elements. An empty set is `set()`. Try `add copy pop remove discard clear isdisjoint issubset issuperset union intersection difference symmetric_difference` and their update forms `update intersection_update difference_update symmetric_difference_update`. Try a set comprehension and starred unpacking into a list. |
| Dictionaries | Mutable key-value mappings. Try key access, assignment, `del`, `fromkeys`, `keys values items get pop popitem setdefault update clear copy`. Loop over keys and values, build a comprehension, and unpack with `**`. Later entries win when unpacked keys repeat. |

## Built-in function guide

Run `python -X utf8 labs/reference/functions.py`. Use `help(name)` or `dir(value)` in a Python prompt to investigate a name below. The introductory labs cover common ones. This table also indexes the specialised ones from the reference.

| Job | Built-ins |
|---|---|
| Input and output | `input print open` |
| Numeric work | `abs pow round divmod` |
| Sequence summaries and predicates | `len sum max min all any` |
| Traversal and transforms | `reversed sorted enumerate zip map filter slice range iter next aiter anext` |
| Type and capabilities | `type help id hash callable isinstance issubclass` |
| Construct a value | `bool int float complex list tuple set frozenset dict` |
| Binary data | `bytes bytearray memoryview` |
| Represent values | `str repr ascii format ord chr bin oct hex` |
| Inspect or change attributes and namespaces | `dir vars hasattr getattr setattr delattr locals globals` |
| Debug or work with code objects | `breakpoint eval exec compile`. The examples use fixed course text for code evaluation. |

## Custom package walkthrough

From the course folder, enter `labs/reference` and run `python -m district_tools`. Trace how the entry point imports the conversion module, which imports the nested arithmetic helper. Try running it once, then use `python -c "import district_tools"` to see that an ordinary import leaves the entry point idle.

Try `import district_tools.conversion as conversion` to import the module under an alias, then `from district_tools.conversion import format_reading` to import a single function. A star import brings a module's exported names into the caller's namespace. Naming the import makes it easier to see where it came from.

## Files, exceptions and standard-library modules

Run `python -X utf8 labs/reference/standard_library.py` to work on throwaway files. Change the input to `usable_reading` to trace which of `except`, `else`, and `finally` runs. The raised exception preserves the original cause with `raise ... from ...`. Use `with` to close a file when the block finishes. File modes combine a purpose and an optional modifier.

| Purpose or topic | Names and behaviour |
|---|---|
| File modes | `r` reads, `w` replaces, `x` creates if absent, `a` appends. Add `b` for bytes, `t` for text, or `+` to read and write. |
| System | `os.environ`, `getcwd`, `chdir`, `mkdir`, `rename`, `remove`. In `sys` inspect `path`, `argv`, `stdin`, `stdout` and `stderr`. |
| Timing and utility modules | `time.sleep`, `perf_counter_ns`, `strftime`. Explore `math`, `random`, `itertools`, `functools`, `typing` and `timeit` in the example. |
| Moving and copying | `shutil.copyfileobj` copies stream contents, `move` moves a path, and `which` looks up a command. `rmtree` removes a directory tree. Practise cleanup only on scratch files. |
| Paths | `Path.home`, `touch`, `mkdir`, `symlink_to`, `glob`, `iterdir`, `exists`, `is_dir`, `is_file`, `expanduser`, `parent`, `parts`, `name`, `stem` and `suffix`. A symbolic link is a path pointing to another path. Some systems require additional permissions to create one. |
| Data | `json.dump/load` handle files and `dumps/loads` handle text. `csv.writer` and `csv.DictReader` write rows and read named columns. Base64 converts bytes to an ASCII representation. `pickle` stores Python objects, and loading a pickle is suitable only for trusted data. |

## Package walkthrough

Typer and Streamlit are examples of CLI and browser interfaces. Textual, CustomTkinter, Flet and Gradio are other UI options. HTTPX and Requests send HTTP requests, and FastAPI serves an API. Try the same two district readings through the three interfaces below. The HTTPX example sends in-process requests through a FastAPI app, so it can run without a public endpoint after the packages are installed.

```text
cd labs/reference
uv run --with typer python readings_cli.py --help
uv run --with typer python readings_cli.py total 7 20
uv run --with fastapi --with httpx python readings_api.py
uv run --with streamlit streamlit run readings_ui.py
```

For a local API server, run `uv run --with "fastapi[standard]" fastapi dev readings_api.py`. Open the URL the server prints and try `/total?first=7&second=20`. The expected JSON result is `{"total":27}`.
