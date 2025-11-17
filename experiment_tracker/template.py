class ExperimentTracker:
    def __init__(self):
        pass
    
    def start_experiment(self, exp_id: str, metadata: dict) -> None:
        """
        Starts a new experiment with an ID and metadata.
        """
        pass
    
    def log_result(self, exp_id: str, metric: str, value: float) -> None:
        """
        Logs a result for a given experiment.
        """
        pass
    
    def best_experiment(self, metric: str) -> str:
        """
        Returns the exp_id with the highest value for the given metric.
        If no experiments logged for this metric, return None.
        """
        pass


if __name__ =="__main__":
    et = ExperimentTracker()
    et.start_experiment("exp1", {"model": "A"})
    et.start_experiment("exp2", {"model": "B"})
    et.log_result("exp1", "accuracy", 0.85)
    et.log_result("exp2", "accuracy", 0.90)
    print(et.best_experiment("accuracy"))  # "exp2"