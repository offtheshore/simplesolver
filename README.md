# simple reCaptcha sovler

Average solving time is ~2.3 seconds
code is for playwright

sovler script is below 80 lines and be easily ported to other automation frameworks.

Improvements are welcome!

## How does it work?

a Speech-To-Text AI model called [Whistle](https://cactuscompute.com/blog/whistle) by [cactuscompute](https://cactuscompute.com/) solves the [reCaptcha Accessibility](https://support.google.com/recaptcha/answer/6175971) audio challenge. 
The model is only 16.9 MB in size and runs entirely on a CPU.

# Install
## Linux
virtual env
``` 
python3 -m venv v && source v/bin/activate
```
**Python Python 3.14+**
```
pip install "cactus-compute[mic]" pydub audioop-lts
```

## Windows
virtual env
``` 
python -m venv
.\.venv\Scripts\activate
```

**Python Python 3.14+**
```
pip install "cactus-compute[mic]" pydub audioop-lts
```

# Usage
**synchronous**
```
from simplesolver import sync_solve

sync_solve(page)
```

**asynchronous**
```
from simplesolver import async_solve

await async_solve(page)
```