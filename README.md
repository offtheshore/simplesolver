# simple reCaptcha sovler

Average solving time is ~2.3 seconds
code is for playwright
first solve will take a few seconds longer because the model will be downloaded.

sovler script is below 80 lines and be easily ported to other automation frameworks.

Improvements are welcome!

## How does it work?

a Speech-To-Text AI model called [Whistle](https://cactuscompute.com/blog/whistle) by [cactuscompute](https://cactuscompute.com/) solves the [reCaptcha Accessibility](https://support.google.com/recaptcha/answer/6175971) audio challenge. 
The model is only 16.9 MB in size and runs entirely on a CPU.

# Setup
## Linux
``` 
python3 -m venv v && source v/bin/activate
```

## Windows
``` 
python -m venv
.\.venv\Scripts\activate
```

# Install 
```
pip install simplesolver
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