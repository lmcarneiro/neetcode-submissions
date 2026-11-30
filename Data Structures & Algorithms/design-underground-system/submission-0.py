from collections import defaultdict

class UndergroundSystem:
    def __init__(self):
        self.customers = {}
        self.trips = defaultdict(list)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.customers[id] = (t, stationName)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_t, start_s = self.customers[id]
        self.trips[(start_s, stationName)].append(t - start_t)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        times = self.trips[(startStation, endStation)]
        return sum(times) / len(times)

