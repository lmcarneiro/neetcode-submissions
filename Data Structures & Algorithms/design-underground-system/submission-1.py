from collections import defaultdict

class UndergroundSystem:
    def __init__(self):
        self.customers = {}
        self.trips = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.customers[id] = (t, stationName)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_t, start_s = self.customers[id]
        route = (start_s, stationName)
        if route not in self.trips:
            self.trips[route] = [0, 0]
        
        self.trips[route][0] += t - start_t
        self.trips[route][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        time, count = self.trips[(startStation, endStation)]
        return time / count

