class ConfigManager:
    def __init__(self):
        # maintain versions of configs
        pass
    
    def set_config(self, key: str, value) -> None:
        """
        Sets a top-level key to a value. Creates a new version.
        """
        pass
    
    def get_config(self, version: int = None) -> dict:
        """
        Returns the full config at the given version.
        If version is None, return the latest.
        """
        pass


if __name__ =="__main__":
    cm = ConfigManager()
    cm.set_config("learning_rate",0.01)
    cm.set_config("batch_size",32)
    print(cm.get_config()) # {"learning_rate": 0.01, "batch_size": 32}
    print(cm.get_config(1)) # {"learning_rate": 0.01}