from bs4 import BeautifulSoup

def parse_meter_page(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    return {
        "serial_number": soup.find("span", {"id": "meter-serial"}).text.strip(),
        "status": soup.find("td", {"class": "status-value"}).text.strip()
    }
