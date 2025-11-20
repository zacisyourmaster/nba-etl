import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def fetch_html(year: int, out_path: str) -> str:
    """Extract raw HTML from Basketball Reference and save it locally."""
    url = f"https://www.basketball-reference.com/leagues/NBA_{year}_per_game.html"
    options=Options()
    options.add_argument("--headless=new")  # newer headless mode
    options.add_argument("--ignore-certificate-errors")
    driver = webdriver.Chrome(options=options)
    driver.get(url)
    driver.execute_script("window.scrollTo(1,10000)")
    time.sleep(2)
    html = driver.page_source
    driver.quit()

    with open(out_path, "w+", encoding="utf-8") as f:
        f.write(html)

    return out_path
