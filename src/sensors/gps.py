
class GPSSensor:

    def __init__(self):
        self.latitude = 0.0
        self.longitude = 0.0
        self.altitude = 0.0

    def update(self, latitude, longitude, altitude):
        self.latitude = float(latitude)
        self.longitude = float(longitude)
        self.altitude = float(altitude)

    def get_position(self):
        return {
            "latitude": self.latitude,
            "longitude": self.longitude,
            "altitude": self.altitude
        }


if __name__ == "__main__":
    gps = GPSSensor()

    # Vi du du lieu GPS gia lap
    gps.update(21.0285, 105.8542, 50)

    print("GPS POSITION:")
    print(gps.get_position())
