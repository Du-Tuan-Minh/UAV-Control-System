
from pymavlink import mavutil


class MAVLinkInterface:

    def __init__(self):
        self.connection = None

    def connect_simulation(self, address="udpin:127.0.0.1:14550"):
        print("Connecting to UAV simulation...")

        self.connection = mavutil.mavlink_connection(address)

        print("MAVLink interface initialized.")

    def receive_heartbeat(self, timeout=5):
        if self.connection is None:
            print("No connection initialized.")
            return None

        print("Waiting for heartbeat...")

        heartbeat = self.connection.wait_heartbeat(
            timeout=timeout
        )

        if heartbeat:
            print("Heartbeat received!")
            return heartbeat

        print("No heartbeat received.")
        return None


if __name__ == "__main__":
    uav = MAVLinkInterface()

    # Chua ket noi den UAV hoac bo mo phong that
    print("MAVLink module initialized.")
