from dataclasses import dataclass


@dataclass(frozen=True)
class Configuracion:
    id_proyecto: str
    id_dataset: str

    @property
    def id_dataset_completo(self) -> str:
        return f"{self.id_proyecto}.{self.id_dataset}"
