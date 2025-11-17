class FileSystem:
    def __init__(self):
        pass
    
    def mkdir(self, path: str) -> None:
        """
        Creates a folder at the given path (e.g. "/a/b").
        """
        pass
    
    def add_file(self, path: str, content: str) -> None:
        """
        Creates a file at the given path with content.
        """
        pass
    
    def read_file(self, path: str) -> str:
        """
        Returns the content of a file.
        """
        pass
    
    def ls(self, path: str) -> list:
        """
        Returns list of items in the given directory (files + subfolders).
        """
        pass


if __name__=="__main__":
    fs = FileSystem()
    fs.mkdir("/data")
    fs.add_file("/data/file1.txt", "hello")
    print(fs.read_file("/data/file1.txt"))  # "hello"
    print(fs.ls("/data"))                   # ["file1.txt"]
