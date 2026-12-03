
import asyncio
import json
import websockets
from aiohttp import web

clients = set()

async def game_socket(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)
    clients.add(ws)
    try:
        async for msg in ws:
            pass
    finally:
        clients.discard(ws)
    return ws

async def send_event(request):
    data = await request.json()
    message = json.dumps(data)

    for client in list(clients):
        await client.send_str(message)

    return web.json_response({"status": "enviado"})

app = web.Application()
app.router.add_get("/ws", game_socket)
app.router.add_post("/event", send_event)

web.run_app(app, host="0.0.0.0", port=8080)
