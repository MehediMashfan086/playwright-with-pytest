def test_form_submission(browser_page):
    page = browser_page
    page.goto("https://demoqa.com/automation-practice-form")

    page.fill("#firstName", "Mehedi")
    page.fill("#lastName", "Hasan")
    page.fill("#userEmail", "mehedi@example.com")

    page.click("label[for='gender-radio-1']")

    page.fill("#userNumber", "01691111111")

    page.click("#dateOfBirthInput")
    page.select_option(".react-datepicker__month-select", "0")  # January
    page.select_option(".react-datepicker__year-select", "1996")  # 1996
    page.click(
        "div.react-datepicker__day--025:not(.react-datepicker__day--outside-month)"
    )

    page.fill("#subjectsInput", "Maths")
    page.keyboard.press("Enter")

    page.click("label[for='hobbies-checkbox-1']")

    page.set_input_files("#uploadPicture", "resources/mehedi.jpg")

    page.fill("#currentAddress", "Dhaka, Bangladesh")

    page.locator("#state").scroll_into_view_if_needed()

    page.click("#state")

    page.keyboard.type("NCR")
    page.keyboard.press("Enter")

    page.click("#city")

    page.keyboard.type("Delhi")
    page.keyboard.press("Enter")

    page.click("#submit")

    assert "Thanks for submitting the form" in page.content()
