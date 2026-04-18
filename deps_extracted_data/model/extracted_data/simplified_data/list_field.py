from typing import Union

from .generic_data import SimplifiedGenericData
from .key_value_pair import SimplifiedKeyValue

SimplifiedList = list[Union[SimplifiedGenericData, SimplifiedKeyValue, dict]]
