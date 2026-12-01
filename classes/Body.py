from .Position import Position

# Classe que contém as informações de um corpo celeste
class Body:
    def __init__(self, value: dict):
        self.id = value["id"]
        self.name = value["englishName"] if value["englishName"] else None
        self.is_planet = value["isPlanet"]
        self.mass = value["mass"]["massValue"] * (10 ** value["mass"]["massExponent"]) if value["mass"] else None
        self.volume = value["vol"]["volValue"] * (10 ** value["vol"]["volExponent"]) if value["vol"] else None
        self.density = value["density"]
        self.gravity = value["gravity"]
        self.radius = value["meanRadius"]
        self.average_temperature = value["avgTemp"]
        self.type = {
            "Star": "Estrela",
            "Planet": "Planeta",
            "Dwarf Planet": "Planeta Anão",
            "Asteroid": "Asteroide",
            "Comet": "Cometa",
            "Moon": "Lua"
        }[value["bodyType"]]
        self.potential = int(max(self.radius / max(self.gravity * self.average_temperature, 1), 1))
        self.position = Position(self.id)

    # Mostra as informações do corpo celeste
    def debug(self) -> None:
        print(f"ID: {self.id}")
        print(f"Nome: {self.name if self.name is not None else 'não especificado'}")
        print(f"É um planeta: {'sim' if self.is_planet else 'não'}")
        print(f"Massa: {str(self.mass) + ' kg' if self.mass is not None else 'desconhecida'}")
        print(f"Volume: {str(self.volume) + ' km³' if self.volume is not None else 'desconhecido'}")
        print(f"Densidade: {self.density} g/cm³")
        print(f"Gravidade: {self.gravity} m/s²")
        print(f"Raio médio: {self.radius} km")
        print(f"Temperatura média: {self.average_temperature} kelvin")
        print(f"Tipo de corpo: {self.type}")
        print(f"Fator de potencial exploratório: {self.potential}")
        print(f"Posição no espaço: (X: {self.position.x}, Y: {self.position.y}, Z: {self.position.z})")
