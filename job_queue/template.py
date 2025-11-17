class JobQueue:
    def __init__(self):
        # initialize internal data structures
        pass
    
    def add_job(self, job_id: str, priority: int, payload: str) -> None:
        """
        Adds a job with the given id, priority, and payload.
        """
        pass
    
    def pop_job(self) -> dict:
        """
        Removes and returns the highest-priority job as a dict:
        {"id": job_id, "priority": priority, "payload": payload}
        If no jobs, return None.
        """
        pass

if __name__ == "__main__":
    q = JobQueue()
    q.add_job("job1", 5, "train model")
    q.add_job("job2", 10, "preprocess data")
    q.add_job("job3", 10, "generate report")
    print(q.pop_job())  # {"id": "job2", "priority": 10, "payload": "preprocess data"}
    print(q.pop_job())  # {"id": "job3", "priority": 10, "payload": "generate report"}
