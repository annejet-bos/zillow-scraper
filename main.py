from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests


FORM_LINK = 'https://docs.google.com/forms/d/e/1FAIpQLSdE8EphJMJUEe9tYMFh7OYKgcKQbmSJcF5g7abEYjx1Sdmwew/viewform?usp=dialog'
ZILLOW_LINK = 'https://appbrewery.github.io/Zillow-Clone/'

# ------------------------------- GET LINKS, PRICES AND ADDRESSES ----------------------------------------
response = requests.get(ZILLOW_LINK)
contents = response.text

soup = BeautifulSoup(contents, 'html.parser')

links = soup.find_all(class_ = 'StyledPropertyCardDataArea-anchor')
link_list = [link.get('href') for link in links]
print(link_list)


addresses = soup.find_all(class_ = 'StyledPropertyCardDataArea-anchor')
address_list = [address.getText().strip().replace('|','') for address in addresses]
print(address_list)

prices = soup.find_all(class_ = 'PropertyCardWrapper__StyledPriceLine')
prices_list = [price.getText()[:6] for price in prices]
print(prices_list)


# ----------------------------------- FILL IN THE FORM ------------------------------------------

class FormBot:

    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.get(FORM_LINK)
        self.driver.maximize_window()


    def fill_in_form(self, address, price, link):
        time.sleep(1.2)
        address_input = self.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
        address_input.send_keys(address)

        price_input = self.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
        price_input.send_keys(price)

        link_input = self.driver.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
        link_input.send_keys(link)

        time.sleep(1)
        send_button = self.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span')
        send_button.click()

        time.sleep(1)
        restart_button = self.driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/div[4]/a')
        restart_button.click()


bot = FormBot()

for i in range(len(address_list)):
    bot.fill_in_form(address_list[i], prices_list[i], link_list[i])
