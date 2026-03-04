from dataclasses import dataclass
import mido
from shader import Shader

@dataclass
class Message:
    key: mido.messages.messages.Message = None
    frame: Shader = None
    log:dict = None