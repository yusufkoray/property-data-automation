from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import requests
from time import sleep

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)

url = "https://appbrewery.github.io/Zillow-Clone/"
response = requests.get(url=url)



soup = BeautifulSoup(response.text, "html.parser")

cards = soup.find_all("div", class_="StyledPropertyCardPhotoBody")

links = []

for card in cards:
    a_tag = card.find("a")  # Her div içerisindeki a etiketi
    if a_tag and a_tag.get("href"):
        links.append(a_tag.get("href"))

cards_prices = soup.find_all("div", class_="StyledPropertyCardDataArea-fDSTNn")
prices = []

for card_price in cards_prices:
    price_span = card_price.find("span", {"data-test": "property-card-price"})
    if price_span:
        price = price_span.text.strip()[:6]
        prices.append(price)

address_cards = soup.find_all("div", class_="StyledPropertyCardDataWrapper")

addresses = []

for address_card in address_cards:
    address = address_card.find("address", {"data-test": "property-card-addr"})
    if address:
        addresses.append(address.text.strip('\n').strip())

sleep(2)
driver.get(
    "https://docs.google.com/forms/d/e/1FAIpQLScU-Z2H4iKtQWqw0lydzUhRcnVJALDuffH0ib8nT5N3ABFI8w/viewform?usp=dialog")

wait = WebDriverWait(driver, 10)
sleep(3)


for i in range(len(addresses)):
    sleep(2)
    fields = driver.find_elements(By.CSS_SELECTOR, value=".whsOnd.zHQkBf")
    sleep(2)
    send_button=wait.until(ec.element_to_be_clickable((By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div')))
    sleep(1)
    fields[0].send_keys(addresses[i])
    sleep(1)
    fields[1].send_keys(prices[i])
    sleep(1)
    fields[2].send_keys(links[i])
    sleep(1)
    send_button.click()
    sleep(2)
    another_answer_send=wait.until(ec.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div[2]/div[1]/div/div[4]/a')))
    another_answer_send.click()
    sleep(2)