from fastapi import FastAPI
import socketio
sio = socketio.AsyncServer(async_mode="asgi", cors_allowed_origins="*")
fastapi_app = FastAPI()
app = socketio.ASGIApp(sio, other_asgi_app=fastapi_app)

@sio.event
async def connect(sid, environ):
    print("user connection id: ", sid)
@sio.event
async def join_chat(sid, room):
    print("ROOMS:", sio.rooms(sid))
    await sio.enter_room(sid, room)
    print(f"{sid} joined {room}")

@sio.event
async def send_message(sid, data):
    print("received message: ", data)
    await sio.emit("receive_message", data, room=data["chatId"])

@fastapi_app.get("/")
def read_root():
    return {"message": "API is working"}
