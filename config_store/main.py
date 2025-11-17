class ConfigManager:
    def __init__(self):
        self.configs=[]

    def set_config(self, key:str, value)->None:
        if not self.configs:
            latest_config={}
        else:
            latest_config = self.configs[-1].copy()
        latest_config[key]=value
        self.configs.append(latest_config)

    def get_config(self, version: int |None =None)-> dict:
        if not self.configs:
            raise ValueError("No configs currently stored.")
        
        if version is None: return self.configs[-1]

        if version < 1 or version > len(self.configs):
            raise ValueError("Invalid version number")
        else: return self.configs[version-1]

if __name__ =="__main__":
    cm = ConfigManager()
    cm.set_config("learning_rate",0.01)
    cm.set_config("batch_size",32)
    print(cm.get_config()) # {"learning_rate": 0.01, "batch_size": 32}
    print(cm.get_config(1)) # {"learning_rate": 0.01}