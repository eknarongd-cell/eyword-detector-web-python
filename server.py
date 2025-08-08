import asyncio
import websockets
import json

KEYWORDS = ["Name", "ผลงาน", "โครงการ", "วิจัย"]

async def handler(websocket):
    async for message in websocket:
        data = json.loads(message)
        found = [kw for kw in KEYWORDS if kw in data.get("text", "")]
        if found:
            print("พบคำ:", found)
            await websocket.send(json.dumps({"found": found}))

async def main():
    async with websockets.serve(handler, "0.0.0.0", 8765):
        await asyncio.Future()  # run forever

asyncio.run(main())
