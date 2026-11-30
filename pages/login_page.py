import allure

from config.config_reader import ConfigReader
from config.setting import BASE_URL
from locators import login_page_locators
from pages.base_page import BasePage
from utils.helper import take_screenshot


class LoginPage(BasePage):
    LOGIN_EMAIL=ConfigReader.get_env_value("LOGIN_EMAIL","")
    LOGIN_PASSWORD=ConfigReader.get_env_value("LOGIN_PASSWORD","")

    def __init__(self,page):
        super().__init__(page)

    @allure.step("OPEN URL")
    def open (self):
        self.logger.info("open url")
        self.page.goto(BASE_URL,wait_until = "domcontentloaded")
        screenshot_path = take_screenshot(self.page,"open_url")
        allure.attach.file((screenshot_path) ,name ="open url", attachment_type=allure.attachment_type.PNG)


    @allure.step("LOGIN")
    def login (self):
        try:
            self.logger.info("login page")
            self.click(login_page_locators.TOP_NAV_LOGIN_BUTTON)
            self.enter_text(login_page_locators.EMAIL_FIELD_INPUT_FIELD,self.LOGIN_EMAIL)
            self.enter_text(login_page_locators.PASSWORD_FIELD_INPUT_FIELD, self.LOGIN_PASSWORD)
            self.click(login_page_locators.LOGIN_BUTTON)
            self.logger.info("Login info submitted")
            screenshot = take_screenshot(self.page,"login")
            allure.attach.file(str(screenshot),name ="login screenshot",attachment_type=allure.attachment_type.PNG)
        except Exception as e:
            self.logger.error(e)
            screenshot = take_screenshot(self.page,"login fail")
            allure.attach.file(str(screenshot),name ="login failed screenshot",attachment_type=allure.attachment_type.PNG)
            raise
