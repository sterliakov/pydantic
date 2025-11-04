from typing import Generic, TypeVar
from pydantic import BaseModel

AnyBaseFoo = TypeVar("AnyBaseFoo", bound="BaseFoo")

class BaseFoo:
    pass

class Foo(BaseModel, Generic[AnyBaseFoo]):
    pass
