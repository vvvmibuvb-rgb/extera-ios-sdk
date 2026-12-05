from extsdk import Engine

engine = Engine("plugins")
engine.load_all()

print("--- обычное сообщение")
r = engine.emit("on_send_message_hook", "acc1", {"text": "привет"})
print("cancel =", r.cancel)

print("--- сообщение со спамом")
r = engine.emit("on_send_message_hook", "acc1", {"text": "это спам"})
print("cancel =", r.cancel)

engine.unload_all()
