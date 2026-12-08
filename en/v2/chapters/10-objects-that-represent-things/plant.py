from dataclasses import dataclass


@dataclass
class Plant:
    name: str
    power_kw: float

    def factor(self, kwh, hours=24):
        return round(kwh / (self.power_kw * hours) * 100, 1)


espanola = Plant("Española", 2500)
print(espanola)
print(espanola.factor(7772))
