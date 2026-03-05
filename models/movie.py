import py_serializable

@py_serializable.serializable_class
class Movie:
  def __init__(self, *, title: str, genre: str, date: str, protagonist: str, antagonist: str) -> None:
    self._title = title
    self._genre = genre
    self._date = date
    self._protagonist = protagonist
    self._antagonist = antagonist

  @property
  def title(self) -> str:
    return self._title
  
  @property
  def genre(self) -> str:
    return self._genre
  
  @property
  def date(self) -> str:
    return self._date
  
  @property
  def protagonist(self) -> str:
    return self._protagonist
  
  @property
  def antagonist(self) -> str:
    return self._antagonist