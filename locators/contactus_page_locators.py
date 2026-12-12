from locators.common_locators import CommonLocators


class ContactUsPageLocators(CommonLocators):
    TITLE = "//h2[normalize-space(.)='Get In Touch']"
    NAME_INPUT = "[data-qa='name']"
    EMAIL_INPUT = "[data-qa='email']"
    SUBJECT_INPUT = "[data-qa='subject']"
    MESSAGE_TEXTAREA = "[data-qa='message']"
    UPLOAD_INPUT = "input[name='upload_file']"
    SUBMIT_BUTTON = "[data-qa='submit-button']"
    SUCCESS_MESSAGE = "div.status.alert.alert-success"
    SUCCESS_TEXT = "Success! Your details have been submitted successfully."
    HOME_BUTTON = "a.btn-success"