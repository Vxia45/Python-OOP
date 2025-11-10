class Converter:
    def __init__(self, temperature, scale):
        self.temperature = temperature
        self.scale = scale

    def celsius_to_fahrenheit(self):
        if self.scale == "Celsius":
            fahrenheit = (self.temperature * 9/5) + 32
            return round(fahrenheit, 1)

    def fahrenheit_to_celsius(self):
        if self.scale == "Fahrenheit":
            celcious = (self.temperature - 32) * 5/9
            return round(celcious, 1)

fahrenheit = Converter(120, "Fahrenheit")
celsius = Converter(31, "Celsius")

fahrenheit_temp = celsius.celsius_to_fahrenheit()
print(f"{celsius.temperature}°C  is  {fahrenheit_temp}°F")


celsius_temp = fahrenheit.fahrenheit_to_celsius()
print(f"{fahrenheit.temperature}°F  is  {celsius_temp}°C")