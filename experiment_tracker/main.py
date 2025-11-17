
from attrs import define


@define
class Experiment:
    metadata:dict
    metrics:dict


class ExperimentTracker:
    def __init__(self):
        self.experiments={}
    
    def start_experiment(self, exp_id: str, metadata: dict) -> None:
        """
        Starts a new experiment with an ID and metadata.
        """
        self.experiments[exp_id]={"metadata":metadata, "metrics":{}}
    
    def log_result(self, exp_id: str, metric: str, value: float) -> None:
        """
        Logs a result for a given experiment.
        """
        if exp_id not in self.experiments:
            raise ValueError("Experiment ID not found")
        self.experiments[exp_id]["metrics"][metric]=value
    
    def best_experiment(self, metric: str) -> str:
        """
        Returns the exp_id with the highest value for the given metric.
        If no experiments logged for this metric, return None.
        """

        scores = [(k, v["metrics"][metric]) for k,v in self.experiments.items() if metric in v["metrics"]]
        return max(scores, key=lambda x:x[1])[0]
        


if __name__ =="__main__":
    et = ExperimentTracker()
    et.start_experiment("exp1", {"model": "A"})
    et.start_experiment("exp2", {"model": "B"})
    et.log_result("exp1", "accuracy", 0.85)
    et.log_result("exp2", "accuracy", 0.90)
    print(et.best_experiment("accuracy"))  # "exp2"