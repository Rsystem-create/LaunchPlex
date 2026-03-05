from dataclasses import dataclass
from typing import Union
import mido
from shader import Shader, Frame

@dataclass
class Message:
    type: str
    data: Union[str, int, dict, Frame]