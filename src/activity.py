import math

class Activity:
    def __init__(self, activity_id: str,  name: str, duration: float, predecessors: set[str] | None = None):
        if not isinstance(activity_id, str):
            raise TypeError("Activity ID must be type string")
        if not activity_id.strip():
            raise ValueError("Activity ID cannot be empty or whitespace.")
        self.activity_id = activity_id

        if not isinstance(name, str):
            raise TypeError("Name must be type string")
        if not name.strip():
            raise ValueError("Name cannot be empty or whitespace.")
        self.name = name

        if not isinstance(duration, (float, int)) or isinstance(duration, bool):
            raise TypeError("Duration must be a number.")
        if not math.isfinite(duration):
            raise ValueError("Duration must be finite.")
        if duration < 0:
            raise ValueError("Duration cannot be negative.")
        self.duration = duration
        
        if predecessors is None:
            predecessors = set()
        if not isinstance(predecessors, set):
            raise TypeError("Predecessors must be a set")
        if not all(isinstance(x, str) for x in predecessors):
            raise TypeError("Predecessors must be a set of string type values")
        if not all(x.strip() for x in predecessors):
            raise ValueError("Predecessors cannot be empty or whitespace")
        if activity_id in predecessors:
            raise ValueError("An activity cannot require itself to be completed before it can begin.")
        self.predecessors = predecessors.copy()
        
    def __str__(self):
        return f"Activity: {self.name}"

    def __repr__(self):
        return f"Activity(activity_id={self.activity_id!r}, name={self.name!r}, duration={self.duration!r}, predecessors={self.predecessors!r})"