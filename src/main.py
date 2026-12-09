
"""
UAV-Control-System
Main application
"""

import numpy as np
import cv2
import scipy
import pandas as pd

def system_information():
    print("=" * 45)
    print("       UAV CONTROL SYSTEM")
    print("=" * 45)

    print("Python UAV environment initialized")
    print("NumPy version:", np.__version__)
    print("OpenCV version:", cv2.__version__)
    print("SciPy version:", scipy.__version__)
    print("Pandas version:", pd.__version__)

def main():
    system_information()

    print("\nUAV software is ready!")
    print("System mode: SIMULATION")
    print("Hardware connection: DISABLED")

if __name__ == "__main__":
    main()
