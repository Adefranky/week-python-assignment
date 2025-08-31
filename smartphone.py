# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"


# Inherited class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        # Call the parent constructor
        super().__init__(brand, model)
        self.storage = storage
        self.battery = battery
    
    # Method to simulate making a call
    def make_call(self, number):
        return f"Calling {number} from {self.device_info()}..."
    
    # Method to simulate taking a photo
    def take_photo(self):
        return f"{self.device_info()} is taking a photo."
    
    # Encapsulation example: private attribute
    __os_version = "Android 14"  

    # Getter method
    def get_os_version(self):
        return self.__os_version
    
    # Setter method
    def update_os_version(self, new_version):
        self.__os_version = new_version
        return f"OS updated to {self.__os_version}"


# Testing
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", "4500mAh")
    print(phone1.make_call("+254700000000"))
    print(phone1.take_photo())
    print("OS Version:", phone1.get_os_version())
    print(phone1.update_os_version("Android 15"))
