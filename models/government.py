import py_serializable

@py_serializable.serializable_class
class Government:
  def __init__(self, *, name: str, expiration: str, birth: str, nationality: str, number: str) -> None:
    self._name = name
    self._expiration = expiration
    self._birth = birth
    self._nationality = nationality
    self._number = number

  @property
  def name(self) -> str:
    return self._name
  
  @property
  def expiration(self) -> str:
    return self._expiration
  
  @property
  def birth(self) -> str:
    return self._birth
  
  @property
  def nationality(self) -> str:
    return self._nationality
  
  @property
  def number(self) -> str:
    return self._number