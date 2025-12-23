from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

class NaverPage:
    def __init__(self, driver):
        self.driver = driver
        # 주요 요소들 (Locators)
        self.search_box = (By.ID, "query")
        self.search_button = (By.ID, "search-btn")

    def open(self):
        self.driver.get("https://www.naver.com")

    def search(self,keyword):
        element = self.driver.find_element(*self.search_box)
        element.send_keys(keyword)
        element.send_keys(Keys.ENTER)
        print(f"'{keyword}' 검색 실행 완료")

    def go_back(self):
        self.driver.back()

    def go_forward(self):
        self.driver.forward()

    def refresh_page(self):
        self.driver.refresh()

