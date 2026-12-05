class HookResult:
    """Результат хука. cancel=True останавливает цепочку и отменяет действие."""
    def __init__(self, cancel=False, value=None):
        self.cancel = cancel
        self.value = value


class BasePlugin:
    # Метаданные. Переопределяются в плагине.
    id = "unnamed"
    name = "Unnamed"
    version = "0.1.0"
    author = ""
    description = ""

    def on_plugin_load(self):
        pass

    def on_plugin_unload(self):
        pass

    # Примеры хуков. Новые добавляются по мере надобности.
    def on_send_message_hook(self, account, params):
        return HookResult()

    def on_update_hook(self, account, update):
        return HookResult()
