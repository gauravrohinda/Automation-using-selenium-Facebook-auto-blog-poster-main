from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

# ===== Browser Choice =====
browser_choice = input("Enter browser (chrome/edge): ").strip().lower()

def get_driver(browser):
    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        return webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    elif browser == "edge":
        options = EdgeOptions()
        options.add_argument("--start-maximized")
        return webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()), options=options)
    else:
        raise ValueError("Invalid browser! Use 'chrome' or 'edge'.")

driver = get_driver(browser_choice)

# ===== Facebook login =====
driver.get('https://www.facebook.com')
time.sleep(3)

driver.find_element(By.ID, "email").send_keys("ENTER_YOUR_FACEBOOK_EMAIL")
driver.find_element(By.ID, "pass").send_keys("ENTER_YOUR_PASSWORD")
driver.find_element(By.NAME, "login").click()
# Wait for CAPTCHA if needed
time.sleep(50)

# ===== Create a post =====
driver.find_element(By.XPATH, '//*[@class="x1lliihq x6ikm8r x10wlt62 x1n2onr6"]').click()
time.sleep(2)

driver.find_element(By.XPATH, '//*[@class="xdj266r x14z9mp xat24cr x1lziwak x16tdsg8"]').click()
status_box = driver.find_element(By.XPATH, '//*[@class="xzsf02u x1a2a7pz x1n2onr6 x14wi4xw x9f619 x1lliihq x5yr21d xh8yej3 notranslate"]')
status_box.send_keys("This is a blog post created automatically using Selenium and Python! #Automation #Selenium")
time.sleep(5)

# ===== Click buttons to post =====
def tap():
    btns = [
        ".//*[@class='x9f619 x1ja2u2z x78zum5 x1n2onr6 x1r8uery x1iyjqo2 xs83m0k xeuugli x1qughib x6s0dn4 xozqiw3 x1q0g3np xv54qhq xf7dkkf xyamay9 x1lxpwgx x165d6jo x4vbgl9 x1rdy4ex']",
        ".//*[@class='x1lliihq x6ikm8r x10wlt62 x1n2onr6 xlyipyv xuxw1ft']",
        ".//*[@class='x1i10hfl xjbqb8w x1ejq31n x18oe1m7 x1sy0etr xstzfhl x972fbf x10w94by x1qhh985 x14e42zd x1ypdohk xe8uvvx xdj266r x14z9mp xat24cr x1lziwak xexx8yu xyri2b x18d9i69 x1c1uobl x16tdsg8 x1hl2dhg xggy1nq x1fmog5m xu25z0z x140muxe xo1y3bh x87ps6o x1lku1pv x1a2a7pz x9f619 x3nfvp2 xdt5ytf xl56j7k x1n2onr6 xh8yej3']",
        ".//*[@class=' x1n2onr6 xlyipyv xuxw1ft']",
        ".//*[@class='x193iq5w xeuugli x13faqbe x1vvkbs x1xmvt09 x1lliihq x1s928wv xhkezso x1gmr53x x1cpjm7i x1fgarty x1943h6x xudqn12 x3x7a5m x6prxxf xvq8zen x1s688f xtk6v10']",
        ".//*[@class='x1i10hfl xjbqb8w x1ejq31n x18oe1m7 x1sy0etr xstzfhl x972fbf x10w94by x1qhh985 x14e42zd x1ypdohk xe8uvvx xdj266r x14z9mp xat24cr x1lziwak xexx8yu xyri2b x18d9i69 x1c1uobl x16tdsg8 x1hl2dhg xggy1nq x1fmog5m xu25z0z x140muxe xo1y3bh x87ps6o x1lku1pv x1a2a7pz x9f619 x3nfvp2 xdt5ytf xl56j7k x1n2onr6 xh8yej3']"
    ]
    for xpath in btns:
        try:
            driver.find_element(By.XPATH, xpath).click()
            time.sleep(1)
        except:
            pass

tap()
