
import numpy as np
import time


class UAVSimulation:

    def __init__(self):
        self.position = np.zeros(3)
        self.velocity = np.zeros(3)
        self.time_step = 0.1

    def update(self):
        # Du lieu vi tri gia lap
        self.position += self.velocity * self.time_step

    def get_state(self):
        return {
            "position": self.position.tolist(),
            "velocity": self.velocity.tolist()
        }

    def run(self, steps=10):
        for step in range(steps):
            self.update()

            print(
                f"Step {step + 1}:",
                self.get_state()
            )

            time.sleep(self.time_step)


if __name__ == "__main__":
    simulation = UAVSimulation()
    simulation.run()
