import py_serializable

@py_serializable.serializable_class
class Banking:
  def __init__(self, *, number: str, name: str, password: str, balance: str, date: str) -> None:
    self._number = number
    self._name = name
    self._password = password
    self._balance = balance
    self._date = date

  @property
  def number(self) -> str:
    return self._number
  
  @property
  def name(self) -> str:
    return self._name
  
  @property
  def password(self) -> str:
    return self._password
  
  @property
  def balance(self) -> str:
    return self._balance
  
  @property
  def date(self) -> str:
    return self._date