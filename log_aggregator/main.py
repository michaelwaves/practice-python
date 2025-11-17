class LogAggregator:
    def __init__(self):
        # track users by endpoint
        self.logs = []
    
    def add_log(self, user_id: str, endpoint: str) -> None:
        """
        Adds a log entry.
        """
        self.logs.append((user_id, endpoint))
        
    
    def unique_users(self, endpoint: str) -> int:
        """
        Returns the number of unique users for the given endpoint.
        """
        endpoint_users = [log[0] for log in self.logs if log[1] == endpoint]
        return len(set(endpoint_users))
    
    def most_popular_endpoint(self) -> str:
        """
        Returns the endpoint with the most unique users.
        If tie, return any.
        """
        unique_endpoints = set([log[1] for log in self.logs])
        counts = [(endpoint, self.unique_users(endpoint)) for endpoint in unique_endpoints]
        sorted_counts = sorted(counts, key=lambda x: x[1], reverse=True)
        return sorted_counts[0][0]

if __name__ =="__main__":
    logs = LogAggregator()
    logs.add_log("alice", "/train")
    logs.add_log("bob", "/train")
    logs.add_log("alice", "/predict")
    print(logs.unique_users("/train"))  # 2
    print(logs.most_popular_endpoint()) # "/train"
