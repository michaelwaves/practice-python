class LogAggregator:
    def __init__(self):
        # track users by endpoint
        pass
    
    def add_log(self, user_id: str, endpoint: str) -> None:
        """
        Adds a log entry.
        """
        pass
    
    def unique_users(self, endpoint: str) -> int:
        """
        Returns the number of unique users for the given endpoint.
        """
        pass
    
    def most_popular_endpoint(self) -> str:
        """
        Returns the endpoint with the most unique users.
        If tie, return any.
        """
        pass

if __name__ =="__main__":
    logs = LogAggregator()
    logs.add_log("alice", "/train")
    logs.add_log("bob", "/train")
    logs.add_log("alice", "/predict")
    print(logs.unique_users("/train"))  # 2
    print(logs.most_popular_endpoint()) # "/train"
