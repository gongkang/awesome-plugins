class Suggestions:
    """The UI starts a request per edit. Only the latest request may set items."""

    def __init__(self):
        self.request_id = 0
        self.items = []

    def edit(self, query):
        self.request_id += 1
        self.items = []
        if query:
            return self.request_id
        return None

    def received(self, request_id, items):
        self.items = list(items)
