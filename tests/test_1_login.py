def perform_login(page, username, password):
    page.goto("https://practicetestautomation.com/practice-test-login/")
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
    page.click("button[id=submit]")

def test_valid_login(browser_page):
    perform_login(browser_page, "student", "Password123")
    assert browser_page.locator("text=Log out").is_visible()
    browser_page.screenshot(path="screenshots/valid_login.png")

def test_invalid_username(browser_page):
    perform_login(browser_page, "wronguser", "Password123")
    assert "Your username is invalid!" in browser_page.content()
    browser_page.screenshot(path="screenshots/invalid_username.png")

def test_invalid_password(browser_page):
    perform_login(browser_page, "student", "wrongpass")
    assert "Your password is invalid!" in browser_page.content()
    browser_page.screenshot(path="screenshots/invalid_password.png")

def test_blank_credentials(browser_page):
    perform_login(browser_page, "", "")
    assert "Your username is invalid!" in browser_page.content()
    browser_page.screenshot(path="screenshots/blank_credentials.png")

def test_blank_username(browser_page):
    perform_login(browser_page, "", "Password123")
    assert "Your username is invalid!" in browser_page.content()
    browser_page.screenshot(path="screenshots/blank_username.png")

def test_blank_password(browser_page):
    perform_login(browser_page, "student", "")
    assert "Your password is invalid!" in browser_page.content()
    browser_page.screenshot(path="screenshots/blank_password.png")