from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class Provider:

    name: str
    specialization: str
    id : str = field(default_factory=lambda : str(uuid4()))

