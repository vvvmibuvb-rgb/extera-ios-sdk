import importlib.util
import pathlib
import traceback


class Engine:
    """
    Соглашение: в файле плагина должна быть функция create_plugin(),
    которая возвращает экземпляр BasePlugin.
    """

    def __init__(self, plugins_dir, log=print):
        self.plugins_dir = pathlib.Path(plugins_dir)
        self.log = log
        self.plugins = []

    def load_all(self):
        self.plugins = []
        if not self.plugins_dir.is_dir():
            self.log(f"[engine] нет папки {self.plugins_dir}")
            return
        for path in sorted(self.plugins_dir.glob("*.py")):
            self._load_file(path)
        self.log(f"[engine] загружено плагинов: {len(self.plugins)}")

    def _load_file(self, path):
        try:
            spec = importlib.util.spec_from_file_location(f"plugin_{path.stem}", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            plugin = module.create_plugin()
            plugin.on_plugin_load()
            self.plugins.append(plugin)
            self.log(f"[engine] ok: {plugin.name} {plugin.version}")
        except Exception:
            self.log(f"[engine] ошибка в {path.name}:\n{traceback.format_exc()}")

    def emit(self, hook_name, *args):
        """
        Вызывает хук у всех плагинов по очереди.
        Если кто-то вернул cancel=True, цепочка останавливается и возвращается его результат.
        """
        from .base import HookResult
        for plugin in self.plugins:
            handler = getattr(plugin, hook_name, None)
            if handler is None:
                continue
            try:
                result = handler(*args)
            except Exception:
                self.log(f"[engine] {plugin.name}.{hook_name}:\n{traceback.format_exc()}")
                continue  # сбой одного плагина не должен ломать остальные
            if isinstance(result, HookResult) and result.cancel:
                return result
        return HookResult()

    def unload_all(self):
        for plugin in self.plugins:
            try:
                plugin.on_plugin_unload()
            except Exception:
                self.log(f"[engine] unload {plugin.name}:\n{traceback.format_exc()}")
        self.plugins = []
