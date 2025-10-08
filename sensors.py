import random

def read_sensors():
    return {
        'temperature': random.uniform(20, 100),
        'gas_level': random.uniform(0, 10)
    }
