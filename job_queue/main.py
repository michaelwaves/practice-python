class JobQueue:
    def __init__(self):
        # initialize internal data structures
        self.queue = []
    
    def add_job(self, job_id: str, priority: int, payload: str) -> None:
        """
        Adds a job with the given id, priority, and payload.
        """
        ids = [record["id"] for record in self.queue]
        if job_id in ids:
            raise ValueError(f"id {job_id} already exists")
        self.queue.append({"id":job_id,"priority":priority, "payload":payload})
    
    def pop_job(self) -> dict | None:
        """
        Removes and returns the highest-priority job as a dict:
        {"id": job_id, "priority": priority, "payload": payload}
        If no jobs, return None.
        """
        if len(self.queue)==0: return None
        max_record = max(self.queue, key=lambda x: x["priority"])
        self.queue = [record for record in self.queue if record["id"] != max_record["id"]]
        return max_record
    
if __name__=="__main__":
    q = JobQueue()
    q.add_job("job1", 5, "train model")
    q.add_job("job2", 10, "preprocess data")
    q.add_job("job3", 10, "generate report")
    print(q.pop_job())  # {"id": "job2", "priority": 10, "payload": "preprocess data"}
    print(q.pop_job())  # {"id": "job3", "priority": 10, "payload": "generate report"}
