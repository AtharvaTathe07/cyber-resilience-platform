from realtime_hub.broadcast import manager

async def publish_event(event_type: str, data: dict):
    await manager.broadcast({
        "type": event_type,
        "data": data
    })
