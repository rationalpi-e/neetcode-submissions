from bisect import bisect_right

class TimeMap:

    def __init__(self):
        self.timeMap : dict[str, list[tuple[int, str]]] = defaultdict(list)
 
    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timeMap[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        entries = self.timeMap.get(key)
        if not entries:
            return  ""

        idx = bisect_right(entries, (timestamp, chr(127))) - 1
        if idx < 0:
            return ""
        
        return entries[idx][1]
