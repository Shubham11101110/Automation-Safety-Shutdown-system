class SafetyController:
    def __init__(self, temp_limit=70, gas_limit=5):
        self.temp_limit = temp_limit
        self.gas_limit = gas_limit

    def evaluate(self, data):
        return data['temperature'] > self.temp_limit or data['gas_level'] > self.gas_limit
