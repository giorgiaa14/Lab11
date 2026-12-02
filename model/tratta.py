#creo il mio arco
import datetime #-> il connettore Python mysql-connector la converte automaticamente in un oggetto-> da non fare sempre!
from dataclasses import dataclass
@dataclass
class Tratta:
    id: int
    id_stazione1: int
    id_stazione2: int
    distanza: float
    tipo: str
    durata: datetime.timedelta
    anno: int

    def __eq__(self, other):
        return isinstance(other, Tratta) and self.id == other.id

    def __hash__(self):
        return hash(self.id)