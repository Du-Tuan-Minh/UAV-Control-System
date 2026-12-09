
import numpy as np

class IMUSensor:

    def __init__(self):
        self.acceleration = np.zeros(3)
        self.angular_velocity = np.zeros(3)

    def update(self, accel, gyro):
        self.acceleration = np.array(accel, dtype=float)
        self.angular_velocity = np.array(gyro, dtype=float)

    def get_data(self):
        return {
            "acceleration": self.acceleration.tolist(),
            "angular_velocity": self.angular_velocity.tolist()
        }


if __name__ == "__main__":
    imu = IMUSensor()

    # Du lieu gia lap de kiem thu
    imu.update(
        accel=[0.0, 0.0, 9.81],
        gyro=[0.01, 0.02, 0.0]
    )

    print("IMU DATA:")
    print(imu.get_data())
