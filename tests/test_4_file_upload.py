def test_file_upload(browser_page):
    page = browser_page
    page.goto("https://the-internet.herokuapp.com/upload")

    page.set_input_files("#file-upload", "resources/mehedi.jpg")

    page.click("#file-submit")
    page.wait_for_timeout(2000)

    assert "File Uploaded!" in page.content()
