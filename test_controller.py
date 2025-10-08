from src.shutdown_controller import SafetyController

def test_evaluate():
    c = SafetyController()
    assert c.evaluate({'temperature': 80, 'gas_level': 3}) is True
    assert c.evaluate({'temperature': 50, 'gas_level': 2}) is False
