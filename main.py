"""
@author: Lochana Marasinghe
@date: 11/24/2025
@description: 
"""
from lepton_thermal import LeptonThermalCamera

TIME_INTERVAL = 5 # in seconds

if __name__ == "__main__":
    cam = LeptonThermalCamera(
        save_folder="thermal-images",
        time_interval_seconds=TIME_INTERVAL,
        os_system="windows",
        save_celsius_images=True,
        save_colored_image=False
    )

    cam.open()
    cam.start_capture_loop()