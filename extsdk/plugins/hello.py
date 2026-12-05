from extsdk import BasePlugin, HookResult


class HelloPlugin(BasePlugin):
    id = "hello"
    name = "Hello"
    version = "1.0.0"
    author = "you"
    description = "Блокирует сообщения, которые содержат слово 'спам'"

    def on_plugin_load(self):
        print("[hello] загружен")

    def on_send_message_hook(self, account, params):
        text = params.get("text", "")
        if "спам" in text.lower():
            return HookResult(cancel=True)
        return HookResult()


def create_plugin():
    return HelloPlugin()
