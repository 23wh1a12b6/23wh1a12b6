from datetime import datetime
import heapq
class Notification:
    def __init__(self, nid, ntype, message, timestamp):
        self.id = nid
        self.type = ntype
        self.message = message
        self.timestamp = timestamp
    def get_score(self):
        weights = {
            "Placement": 3,
            "Result": 2,
            "Event": 1
        }
        weight = weights.get(self.type, 0)
        time_score = int(self.timestamp.timestamp())
        return weight * 10000000000 + time_score
    def __str__(self):
        return f"{self.type} | {self.message} | {self.timestamp}"
class PriorityInbox:
    def __init__(self, k=10):
        self.k = k
        self.heap = []
    def add_notification(self, notification):
        score = notification.get_score()
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, (score, notification))
        elif score>self.heap[0][0]:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, (score, notification))
    def get_top_notifications(self):
        result=sorted(self.heap, key=lambda x: x[0], reverse=True)
        return [item[1] for item in result]
notifications = [
    Notification(
        1,
        "Placement",
        "Amazon Hiring Drive",
        datetime(2026, 6, 25, 10, 0)
    ),
    Notification(
        2,
        "Event",
        "Coding Contest",
        datetime(2026, 6, 25, 12, 0)
    ),
    Notification(
        3,
        "Result",
        "Semester Results Published",
        datetime(2026, 6, 25, 11, 0)
    ),
    Notification(
        4,
        "Placement",
        "Microsoft Recruitment",
        datetime(2026, 6, 25, 13, 0)
    ),
    Notification(
        5,
        "Event",
        "Workshop on AI",
        datetime(2026, 6, 25, 14, 0)
    ),
]
inbox = PriorityInbox(10)
for n in notifications:
    inbox.add_notification(n)
    
print("Top Priority Notifications:\n")
for n in inbox.get_top_notifications():
    print(n)