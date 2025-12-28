from selenium import webdriver
from selenium.webdriver.common.by import By

class HomPage:
    lnk_myaccount_xpath = "//a@title='My Account']"
    lnk_register_lnktxt = "Register"
    lnk_login_lnktxt = "Login"

    def __init__(self,driver):
        self.driver=driver

    def clickMyAccount(self):
        self.driver.find_element_by_xpath(self.lnk_myaccount_xpath.click())

    def clickRegister(self):
        self.driver.find_element_by_link_text(self.lnk_register_lnktxt.click())

    def clickLogin(self):
        self.driver.find_element_by_link_text(self.lnk_login_lnktxt.click())
