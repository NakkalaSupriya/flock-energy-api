from pydantic import BaseModel

class MeterResponse(BaseModel):
    meter_id: str
    serial_number: str
    status: str
