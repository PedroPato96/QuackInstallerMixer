class SoftwareItem:
    def __init__(self, name: str, path: str, params: str = "/quiet"):
        self.name = name
        self.path = path
        self.params = params
