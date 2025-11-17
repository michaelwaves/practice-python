class FileSystem:
    def __init__(self):
        self.files = {}

    def _traverse(self, path: str, create=False):
        node = self.files
        segments = [s for s in path.split("/") if s]
        for s in segments[:-1]:
            if s not in node:
                if create:
                    node[s] = {}
                else:
                    raise ValueError(f'Directory {s} does not exist')
            node = node[s]
        return node, segments[-1] if segments else ""

    def mkdir(self, path: str) -> None:
        """Creates a folder at the given path (e.g. "/a/b")."""
        parent, last = self._traverse(path, create=True)
        if last and last not in parent:
            parent[last] = {}

    def add_file(self, path: str, content: str) -> None:
        """Creates a file at the given path with content."""
        parent, last = self._traverse(path, create=True)
        parent[last] = content

    def read_file(self, path: str) -> str:
        """Returns the content of a file."""
        parent, last = self._traverse(path)
        if last not in parent or isinstance(parent[last], dict):
            raise ValueError(f"File '{path}' does not exist")
        return parent[last]

    def ls(self, path: str) -> list:
        """
        Returns list of items in the given directory (files + subfolders).
        If path points to a file, returns [filename].
        """
        parent, last = self._traverse(path)
        if last == "":  # root directory
            node = parent
        else:
            node = parent[last]

        if isinstance(node, dict):
            return sorted(node.keys())
        else:
            return [last]

if __name__=="__main__":
    fs = FileSystem()
    fs.mkdir("/data")
    fs.add_file("/data/file1.txt", "hello")
    print(fs.read_file("/data/file1.txt"))  # "hello"
    print(fs.ls("/data"))                   # ["file1.txt"]
