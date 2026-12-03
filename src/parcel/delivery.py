from parcel.webhooks import sign


def delivery_headers(payload: bytes) -> dict:
    return {"Content-Type": "application/json", "X-Parcel-Signature": sign(payload)}
