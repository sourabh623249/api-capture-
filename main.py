from fastapi import FastAPI, Query
from browser import run_browser
from utils import random_mobile

app = FastAPI(title="Vehicle Data Automation API")

@app.get("/search")
async def search_vehicle(
    vehicle: str = Query(..., example="MP16CB6745")
):
    mobile = random_mobile()

    result = await run_browser(vehicle, mobile)

    return {
        "status": "ok",
        "vehicle": vehicle,
        "mobile_used": mobile,
        "network_requests": len(result["requests"]),
        "network_responses": len(result["responses"]),
        "data": result["responses"],
    }