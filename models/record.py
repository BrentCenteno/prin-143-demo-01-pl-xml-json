import py_serializable

@py_serializable.serializable_class
class Record:
  def __init__(self, *, name: str, studentnumber: str, address: str, course: str, number: str) -> None:
    self._name = name
    self._studentnumber = studentnumber
    self._address = address
    self._course = course
    self._number = number

  @property
  def name(self) -> str:
    return self._name
  
  @property
  def studentnumber(self) -> str:
    return self._studentnumber
  
  @property
  def address(self) -> str:
    return self._address
  
  @property
  def course(self) -> str:
    return self._course
  
  @property
  def number(self) -> str:
    return self._number