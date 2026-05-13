class Device:
    
    def power_on(self):
        print("Device is ON")


class SmartDevice(Device):
    
    def bluetooth(self):
        print("Bluetooth Connected")


class SmartTV(SmartDevice):
    
    def wifi_support(self):
        print("WiFi Connected")


tv = SmartTV()

tv.power_on()
tv.bluetooth()
tv.wifi_support()