import asyncio, secrets, os, random, time
from pydub import AudioSegment  # mp3 to wav
import cactus

async def async_solve(page):

    # click checkbox iframe
    reCaptcha_widget = await clickCaptchaWidget(page)

    # popup iframe
    reCaptcha = page.frame_locator('iframe[src*="/recaptcha/api2/bframe"]')
    if not await page.locator('iframe[src*="/recaptcha/api2/bframe"]').is_enabled():
        # click checkbox iframe
        reCaptcha_widget = await clickCaptchaWidget(page)

    # click audio button
    await reCaptcha.locator('button[id="recaptcha-audio-button"]').click()
    print("audio button clicked")

    # download audio file
    path = await downloadAudio(page, reCaptcha)

    text = cactus.transcribe(path+".wav")["text"]
    print(f"text: '{text}'")

    await reCaptcha.locator('input[id="audio-response"]').fill(text)
    print("text filled")
    
    await reCaptcha.locator('button[id="recaptcha-verify-button"]').click()
    print("clicked verify")

    os.remove(path+".mp3")
    os.remove(path+".wav")

async def clickCaptchaWidget(page):
    # checkbox iframe
    reCaptcha_widget = page.frame_locator('iframe[src*="/recaptcha/api2/anchor"]') #page.frame_locator('iframe[title="reCAPTCHA"]')
    await page.locator('iframe[src*="/recaptcha/api2/anchor"]').wait_for(state="visible")

    # checkbox bounding box
    box = await reCaptcha_widget.locator('span[id="recaptcha-anchor"]').bounding_box()

    # random position on the checkbox
    y1 = int(box["y"]) - int(box["height"])
    x2 = int(box["x"]) + int(box["width"])

    y = random.randint(int(y1), int(box["y"]))
    x = random.randint(int(box["x"]), int(x2))

    # global click with mouse
    await page.mouse.click(x, y)

    return reCaptcha_widget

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
