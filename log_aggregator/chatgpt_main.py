from collections import defaultdict


class LogAggregator:
    def __init__(self):
        # track users by endpoint
        self.logs = defaultdict(set)
    
    def add_log(self, user_id: str, endpoint: str) -> None:
        """
        Adds a log entry.
        """
        self.logs[endpoint].add(user_id)
    
    def unique_users(self, endpoint: str) -> int:
        """
        Returns the number of unique users for the given endpoint.
        """
        return len(self.logs[endpoint])
    
    def most_popular_endpoint(self) -> str:
        """
        Returns the endpoint with the smost unique users.
        If tie, return any.
        """
        return max(self.logs.items(), key=lambda x: len(x[1]))[0]

if __name__ =="__main__":
    logs = LogAggregator()
    logs.add_log("alice", "/train")
    logs.add_log("bob", "/train")
    logs.add_log("alice", "/predict")
    print(logs.unique_users("/train"))  # 2
    print(logs.most_popular_endpoint()) # "/train"
