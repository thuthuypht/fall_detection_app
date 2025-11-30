import math
from ontology_handler import update_ontology

class SensorProcessor:
    def __init__(self, alpha=15.0, beta=1.0, stillness_threshold=2.0):
        self.alpha = alpha
        self.beta = beta
        self.prev_am = 0.0
        self.still_time = 0.0

    def process(self, accel_data, delta_t):
        results = []
        for i, (ax, ay, az) in enumerate(accel_data):
            am = math.sqrt(ax**2 + ay**2 + az**2)
            jerk = (am - self.prev_am) / delta_t if i > 0 else 0
            self.prev_am = am
            theta = math.atan2(math.sqrt(ax**2 + ay**2), az)

            if am > self.alpha and theta > self.beta:
                self.still_time = 0
                result = {'fallStatus': 'SuspectedFall'}
            else:
                self.still_time += delta_t
                result = {'fallStatus': 'Normal'}
                if self.still_time >= self.stillness_threshold:
                    result['fallStatus'] = 'ConfirmedFall'

            result['timestamp'] = i * delta_t
            update_ontology(fall_event=result)
            results.append(result)
        return results
