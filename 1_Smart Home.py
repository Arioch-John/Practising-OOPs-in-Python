class Device:
    def __init__ (self, name):
        self.name = name
        self.on = False

    def turn_on(self):
        if not self.on:
            self.on = True
            print(f"Turning on the {self.name}.")
        else:
            print(f"{self.name} is already on.")
    
    def turn_off(self):
        if self.on:
            self.on = False
            print(f"Truning off {self.name}.")
        else:
            print(f"{self.name} is already turned off.")
    
    def get_status(self):
        status = "On" if self.on else "Off"
        print(f"{self.name} is {status}")


class Light(Device):
    def __init__ (self, name):
        super(). __init__ (name)
        self.brightness_level = 0

    def set_brightness_level(self, level):
        if not self.on:
            print(f"Turn on {self.name} to change it's brightness.")
            return 
        new_level = self.brightness_level + level
        if new_level >= 60:
            print(f"It is too much bright, please decrease the level to below 60.")
        else:
            self.brightness_level = new_level
            print(f"Light intensity increased by {level}, now {self.brightness_level}.")
            

class ThermoStat(Device):
    def __init__ (self, name):
        super(). __init__ (name)
        self.temperature = 20

    def set_temperature(self, temp):
        if not self.on:
            print(f"Turn on {self.name} to set Temperature.")
            return
        new_temp = self.temperature + temp
        if new_temp >=50:
                print("Temperature is too high, please decrease it to around 30.")
        else:
            self.temperature += temp
            print(f"Temperature increased by {temp}, Current temperature is {self.temperature}.")
            return self.temperature


class SmartTV(Device):
    def __init__ (self, name):
        super(). __init__ (name)
        self.on = False
        self.current_channel = "Default"

    def change_channel(self, channel_name):
        if not self.on:
            print(f"Turn on {self.name} to change the channel.")
            return
        self.current_channel = channel_name
        print(f"{self.name} channel changed, {self.current_channel}.")


class Room:
    def __init__ (self, name):
        self.name = name
        self.devices = []
    
    def add_device(self, device):
        self.devices.append(device)

    def remove_device(self, device):
        if device in self.devices:
            self.devices.remove(device)
            print(f"{device.name} removed from {self.name}.")
        else:
            print(f"{device.name} not found in {self.name}.")
        
    def control_device(self, device_name, action):
        for dev in self.devices:
            if dev.name == device_name:
                print("What do you want to do with this device?")
                if action == "on":
                    dev.turn_on()
                elif action == "off":
                    dev.turn_off()
                else:
                    print("Not a valid Action.")
            return
        print(f"Device {device_name} not found in {self.name}.")


class SmartHome:
    def __init__ (self):
        self.rooms = []

    def add_rooms(self, room):
        self.rooms.append(room)

    def get_device_status(self, device_name):
        for room in self.rooms:
            for device in room.devices:
                if device.name == device_name:
                    device.get_status()
            return
        print(f"No device named '{device_name}'.")
                
    def trigger_night_mode(self):
        print("Triggering Night mode: Turning off all the devices.")
        for room in self.rooms:
            for device in room.devices:
                device.turn_off()
    
    def morning_routine(self):
        print("Starting Morning Routine: Turning on the devices.")
        for room in self.rooms:
            for device in room.devices:
                if isinstance(device, (Light, SmartTV)):
                    device.turn_on()
                    if isinstance(device, (SmartTV)):
                        device.change_channel("News")

light1 = Light("Ceiling Light")

tv1 = SmartTV("Living Room TV")

thermostat = ThermoStat("Living Room Thermostat")

living_room = Room("Living Room")

living_room.add_device(light1)
living_room.add_device(tv1)
living_room.add_device(thermostat)

home = SmartHome()

home.add_rooms(living_room)

home.get_device_status("Ceiling Light")

light1.turn_on()

light1.set_brightness_level(40)

thermostat.turn_on()

thermostat.set_temperature(10)

tv1.turn_on()

tv1.change_channel("Discovery")

home.trigger_night_mode()

home.morning_routine()