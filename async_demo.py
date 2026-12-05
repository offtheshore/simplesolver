from camoufox.async_api import AsyncCamoufox
import asyncio, secrets, os, random, time
from pydub import AudioSegment  # mp3 to wav
import cactus

async def main():
    async with AsyncCamoufox() as browser:
        page = await browser.new_page()
        await page.goto("https://www.google.com/recaptcha/api2/demo",wait_until="load")

        start_time = time.time()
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

        path = await downloadAudio(page, reCaptcha)

        text = cactus.transcribe(path+".wav")["text"]
        print(f"text: '{text}'")

        await reCaptcha.locator('input[id="audio-response"]').fill(text)
        print("filled text")
        
        await reCaptcha.locator('button[id="recaptcha-verify-button"]').click()
        print("clicked verify")

        execution_time = time.time() - start_time

        print(f"solved time: {execution_time:.4f} seconds")
        await page.wait_for_timeout(5000)

    print("removing audio")
    os.remove(path+".mp3")
    os.remove(path+".wav")


async def clickCaptchaWidget(page):
    # iframe
    # https://www.google.com/recaptcha/api2/anchor
    reCaptcha_widget = page.frame_locator('iframe[src*="/recaptcha/api2/anchor"]') #page.frame_locator('iframe[title="reCAPTCHA"]')
    await page.locator('iframe[src*="/recaptcha/api2/anchor"]').wait_for(state="visible")

    # checkbox
    box = await reCaptcha_widget.locator('span[id="recaptcha-anchor"]').bounding_box()
    print("reCaptcha_widget found, got bounding box")

    y1 = int(box["y"]) - int(box["height"])
    y2 = int(box["y"])
    x1 = int(box["x"])
    x2 = int(box["x"]) + int(box["width"])

    y = random.randint(int(y1), int(y2))
    x = random.randint(int(x1), int(x2))

    await page.mouse.click(x, y)
    print("recaptcha clicked at position")
    return reCaptcha_widget

async def downloadAudio(page, reCaptcha):
    # a class="rc-audiochallenge-tdownload-link"
    url = await reCaptcha.locator('a[class="rc-audiochallenge-tdownload-link"]').get_attribute("href")
    print("got audio link")

    os.makedirs(f"{os.path.dirname(os.path.abspath(__file__))}/audio/",exist_ok=True)
    path = f"{os.path.dirname(os.path.abspath(__file__))}/audio/{secrets.token_hex()}"

    response = await page.request.get(url)

    with open(path+".mp3", "wb") as f:
        f.write(await response.body())
    print(f"audio downloaded")

    AudioSegment.from_mp3(path+".mp3").export(path+".wav", format="wav")

    await response.dispose()

    return path


asyncio.run(main())