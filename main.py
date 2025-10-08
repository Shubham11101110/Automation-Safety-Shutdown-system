from sensors import read_sensors
from shutdown_controller import SafetyController
from actuator import perform_shutdown

if __name__ == '__main__':
    controller = SafetyController()
    data = read_sensors()
    if controller.evaluate(data):
        perform_shutdown()
    else:
        print('System operating within safe limits.')
