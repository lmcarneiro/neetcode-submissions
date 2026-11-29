class BrowserHistory:

    def __init__(self, homepage: str):
        self.history = [homepage]
        self.idx = 0
        self.length = 1

    def visit(self, url: str) -> None:
        self.idx += 1
        if self.idx == len(self.history):
            self.history.append(url)
            self.length += 1
        else:
            self.history[self.idx] = url
            self.length = self.idx + 1

    def back(self, steps: int) -> str:
        self.idx = max(0, self.idx - steps)
        return self.history[self.idx]

    def forward(self, steps: int) -> str:
        self.idx = min(self.length - 1, self.idx + steps)
        return self.history[self.idx]


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)