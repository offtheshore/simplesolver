import secrets, os, random
from pydub import AudioSegment  # mp3 to wav
import cactus   # AI model

async def async_solve(page):

    # checkbox iframe
    reCaptcha_widget = page.frame_locator('iframe[src*="/recaptcha/api2/anchor"]')

    # 1. click checkbox iframe
    await clickCaptchaWidget(page, reCaptcha_widget)

    # popup iframe
    reCaptcha = page.frame_locator('iframe[src*="/recaptcha/api2/bframe"]')
    if not await page.locator('iframe[src*="/recaptcha/api2/bframe"]').is_enabled():
        await page.wait_for_timeout(1000)
        # 2. click checkbox iframe
        await clickCaptchaWidget(page, reCaptcha_widget)

    # click audio button
    await reCaptcha.locator('button[id="recaptcha-audio-button"]').click()
    print("[reCaptcha] audio button clicked")

    # download audio file
    path = await downloadAudio(page, reCaptcha)

    text = cactus.transcribe(path+".wav")["text"]
    print(f"text: '{text}'")

    await reCaptcha.locator('input[id="audio-response"]').fill(text)
    print("[reCaptcha] text filled")
    
    await reCaptcha.locator('button[id="recaptcha-verify-button"]').click()
    print("[reCaptcha] clicked verify")

    os.remove(path+".mp3")
    os.remove(path+".wav")

async def clickCaptchaWidget(page, reCaptcha_widget):

    #box = await reCaptcha_widget.locator('span[id="recaptcha-anchor"]').bounding_box()

    # checkbox bounding box
    reCaptcha_widget_locator = page.locator('iframe[src*="/recaptcha/api2/anchor"]')
    await reCaptcha_widget_locator.wait_for(state="visible")

    box = await reCaptcha_widget_locator.bounding_box()
    print("[reCaptcha] got bounding box")

    # random position
    y = random.randint(int(box["y"] + 30), int(box["y"] + 45))
    x = random.randint(int(box["x"] + 20), int(box["x"] + 35))

    # global click with mouse
    await page.mouse.click(x, y)
    print("[reCaptcha] click checkbox")

async def downloadAudio(page, reCaptcha):

    url = await reCaptcha.locator('a[class="rc-audiochallenge-tdownload-link"]').get_attribute("href")

    os.makedirs(f"{os.path.dirname(os.path.abspath(__file__))}/audio/",exist_ok=True)
    path = f"{os.path.dirname(os.path.abspath(__file__))}/audio/{secrets.token_hex()}"

    response = await page.request.get(url)

    with open(path+".mp3", "wb") as f:
        f.write(await response.body())
    print(f"audio downloaded")

    AudioSegment.from_mp3(path+".mp3").export(path+".wav", format="wav")

    await response.dispose()

    return path

