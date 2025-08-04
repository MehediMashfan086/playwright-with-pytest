def test_last_name_raj_exists(browser_page):
    page = browser_page
    page.goto("https://letcode.in/table")
    page.wait_for_selector("table")

    rows = page.locator("table tbody tr")
    found = False
    for i in range(rows.count()):
        row = rows.nth(i)
        last_name = row.locator("td").nth(1).inner_text().strip()
        if last_name == "Raj":
            found = True
            break
    assert found is True
    print("✅ Raj (as last name) is found in the table.")


def test_table_dimensions(browser_page):
    page = browser_page
    page.goto("https://letcode.in/table")

    rows = page.locator("table#simpletable tbody tr")
    cols = page.locator("table#simpletable thead tr th")

    assert rows.count() == 3
    assert cols.count() == 4
    print(f"✅ Table has {rows.count()} rows and {cols.count()} columns.")


def test_email_of_yashwanth(browser_page):
    page = browser_page
    page.goto("https://letcode.in/table")
    page.wait_for_selector("table")

    rows = page.locator("table tbody tr")
    email = None
    for i in range(rows.count()):
        row = rows.nth(i)
        first_name = row.locator("td").nth(0).inner_text().strip()
        if first_name == "Yashwanth":
            email = row.locator("td").nth(2).inner_text().strip()
            break

    assert email == "yashwanth@letcode.in"
    print("✅ Yashwanth's email is correct:", email)
