# simple reCaptcha sovler

- Average solving time is ~2.3 seconds
- code is for [playwright](https://playwright.dev/python/) compatible frameworks
- first solve will take a few seconds longer because the model will be downloaded.
- sovler script is below 80 lines and be easily ported to other automation frameworks like [selenium](https://www.selenium.dev/).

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
python -m venv .venv
.venv\Scripts\activate.bat
```

# Install 
```
pip install simplesolver
```

# Usage
#### synchronous
```
from camoucat.sync_api import Camoucat # pip install camoucat
from simplesolver import sync_solve

def sync_demo():
    with Camoucat(i_know_what_im_doing=True) as browser:
        page = browser.new_page()
        page.goto("https://google.com/recaptcha/api2/demo")
        sync_solve(page)
        page.wait_for_timeout(3000)
        page.close()

if "__main__" == __name__:
    sync_demo()
```

#### asynchronous
```
from camoucat.async_api import AsyncCamoucat # pip install camoucat
import asyncio
from simplesolver import async_solve

async def async_demo():
    async with AsyncCamoucat(i_know_what_im_doing=True) as browser:
        page = await browser.new_page()
        await page.goto("https://google.com/recaptcha/api2/demo")
        await async_solve(page)
        await page.wait_for_timeout(3000)
        await page.close()

if "__main__" == __name__:
    asyncio.run(async_demo())
```
