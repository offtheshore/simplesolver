import secrets, os, random
from pydub import AudioSegment  # mp3 to wav
import cactus   # AI model

def sync_solve(page):

    # checkbox iframe
    reCaptcha_widget = page.frame_locator('iframe[src*="/recaptcha/api2/anchor"]')

    # 1. click checkbox iframe
    clickCaptchaWidget(page, reCaptcha_widget)

    # popup iframe
    reCaptcha = page.frame_locator('iframe[src*="/recaptcha/api2/bframe"]')
    if not page.locator('iframe[src*="/recaptcha/api2/bframe"]').is_enabled():
        page.wait_for_timeout(1000)
        # 2. click checkbox iframe
        clickCaptchaWidget(page, reCaptcha_widget)

    # click audio button
    reCaptcha.locator('button[id="recaptcha-audio-button"]').click()
    print("[reCaptcha] audio button clicked")

    # download audio file
    path = downloadAudio(page, reCaptcha)

    text = cactus.transcribe(path+".wav")["text"]
    print(f"text: '{text}'")

    reCaptcha.locator('input[id="audio-response"]').fill(text)
    print("[reCaptcha] text filled")
    
    reCaptcha.locator('button[id="recaptcha-verify-button"]').click()
    print("[reCaptcha] clicked verify")

    os.remove(path+".mp3")
    os.remove(path+".wav")

def clickCaptchaWidget(page, reCaptcha_widget):

    #box = reCaptcha_widget.locator('span[id="recaptcha-anchor"]').bounding_box()

    # checkbox bounding box
    reCaptcha_widget_locator = page.locator('iframe[src*="/recaptcha/api2/anchor"]')
    reCaptcha_widget_locator.wait_for(state="visible")

    box = reCaptcha_widget_locator.bounding_box()
    print("[reCaptcha] got bounding box")

    # random position
    y = random.randint(int(box["y"] + 30), int(box["y"] + 45))
    x = random.randint(int(box["x"] + 20), int(box["x"] + 35))

    # global click with mouse
    page.mouse.click(x, y)
    print("[reCaptcha] click checkbox")

def downloadAudio(page, reCaptcha):

    url = reCaptcha.locator('a[class="rc-audiochallenge-tdownload-link"]').get_attribute("href")

    os.makedirs(f"{os.path.dirname(os.path.abspath(__file__))}/audio/",exist_ok=True)
    path = f"{os.path.dirname(os.path.abspath(__file__))}/audio/{secrets.token_hex()}"

    response = page.request.get(url)

    with open(path+".mp3", "wb") as f:
        f.write(response.body())
    print(f"audio downloaded")

    AudioSegment.from_mp3(path+".mp3").export(path+".wav", format="wav")

    response.dispose()

    return path

