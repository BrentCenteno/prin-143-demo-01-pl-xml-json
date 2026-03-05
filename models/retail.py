import py_serializable

@py_serializable.serializable_class
class Retail:
  def __init__(self, *, product: str, name: str, price: str, flavor: str, expiration: str) -> None:
    self._product = product
    self._name = name
    self._price = price
    self._flavor = flavor
    self._expiration = expiration

  @property
  def product(self) -> str:
    return self._product
  
  @property
  def name(self) -> str:
    return self._name
  
  @property
  def price(self) -> str:
    return self._price
  
  @property
  def flavor(self) -> str:
    return self._flavor
  
  @property
  def expiration(self) -> str:
    return self._expiration