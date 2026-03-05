from dataclasses import dataclass
from typing import Union
import mido
from shader import Shader

@dataclass
class Message:
    type: str
    data: Union[str, int, dict]