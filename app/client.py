import httpx

class UrjaPortalClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.client = httpx.Client(timeout=10)

    def get_meter_details(self, meter_id: str):
        url = f"{self.base_url}/portal/meters/search?q={meter_id}&page=1"

        response = self.client.get(url)

        if response.status_code != 200:
            raise Exception("Unable to fetch meter")

        data = response.json()

        if len(data) == 0:
            raise Exception("Meter not found")

        meter = data[0]

        return {
            "meter_id": meter.get("meterId"),
            "serial_number": meter.get("serialNo"),
            "status": meter.get("installStatus")
        }
