from beerproto.v1 import measureable_units_pb2 as _measureable_units_pb2
from beerproto.v1 import timing_pb2 as _timing_pb2
from buf.validate import validate_pb2 as _validate_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import Any as _Any, ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AcidType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACID_TYPE_UNSPECIFIED: _ClassVar[AcidType]
    ACID_TYPE_LACTIC_88: _ClassVar[AcidType]
    ACID_TYPE_LACTIC_80: _ClassVar[AcidType]
    ACID_TYPE_PHOSPHORIC_85: _ClassVar[AcidType]
    ACID_TYPE_PHOSPHORIC_10: _ClassVar[AcidType]
    ACID_TYPE_ACIDULATED_MALT: _ClassVar[AcidType]

class MashPhModel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MASH_PH_MODEL_UNSPECIFIED: _ClassVar[MashPhModel]
    MASH_PH_MODEL_BUFFERED: _ClassVar[MashPhModel]
    MASH_PH_MODEL_ALKALINITY: _ClassVar[MashPhModel]
ACID_TYPE_UNSPECIFIED: AcidType
ACID_TYPE_LACTIC_88: AcidType
ACID_TYPE_LACTIC_80: AcidType
ACID_TYPE_PHOSPHORIC_85: AcidType
ACID_TYPE_PHOSPHORIC_10: AcidType
ACID_TYPE_ACIDULATED_MALT: AcidType
MASH_PH_MODEL_UNSPECIFIED: MashPhModel
MASH_PH_MODEL_BUFFERED: MashPhModel
MASH_PH_MODEL_ALKALINITY: MashPhModel

class WaterBase(_message.Message):
    __slots__ = ("calcium", "nitrite", "chloride", "name", "potassium", "carbonate", "iron", "flouride", "sulfate", "magnesium", "producer", "bicarbonate", "nitrate", "sodium")
    CALCIUM_FIELD_NUMBER: _ClassVar[int]
    NITRITE_FIELD_NUMBER: _ClassVar[int]
    CHLORIDE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    POTASSIUM_FIELD_NUMBER: _ClassVar[int]
    CARBONATE_FIELD_NUMBER: _ClassVar[int]
    IRON_FIELD_NUMBER: _ClassVar[int]
    FLOURIDE_FIELD_NUMBER: _ClassVar[int]
    SULFATE_FIELD_NUMBER: _ClassVar[int]
    MAGNESIUM_FIELD_NUMBER: _ClassVar[int]
    PRODUCER_FIELD_NUMBER: _ClassVar[int]
    BICARBONATE_FIELD_NUMBER: _ClassVar[int]
    NITRATE_FIELD_NUMBER: _ClassVar[int]
    SODIUM_FIELD_NUMBER: _ClassVar[int]
    calcium: _measureable_units_pb2.ConcentrationType
    nitrite: _measureable_units_pb2.ConcentrationType
    chloride: _measureable_units_pb2.ConcentrationType
    name: str
    potassium: _measureable_units_pb2.ConcentrationType
    carbonate: _measureable_units_pb2.ConcentrationType
    iron: _measureable_units_pb2.ConcentrationType
    flouride: _measureable_units_pb2.ConcentrationType
    sulfate: _measureable_units_pb2.ConcentrationType
    magnesium: _measureable_units_pb2.ConcentrationType
    producer: str
    bicarbonate: _measureable_units_pb2.ConcentrationType
    nitrate: _measureable_units_pb2.ConcentrationType
    sodium: _measureable_units_pb2.ConcentrationType
    def __init__(self, calcium: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., nitrite: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., chloride: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., name: _Optional[str] = ..., potassium: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., carbonate: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., iron: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., flouride: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., sulfate: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., magnesium: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., producer: _Optional[str] = ..., bicarbonate: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., nitrate: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ..., sodium: _Optional[_Union[_measureable_units_pb2.ConcentrationType, _Mapping[_Any, _Any]]] = ...) -> None: ...

class WaterType(_message.Message):
    __slots__ = ("base", "id", "notes", "ph")
    BASE_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    PH_FIELD_NUMBER: _ClassVar[int]
    base: WaterBase
    id: str
    notes: str
    ph: _measureable_units_pb2.AcidityType
    def __init__(self, base: _Optional[_Union[WaterBase, _Mapping[_Any, _Any]]] = ..., id: _Optional[str] = ..., notes: _Optional[str] = ..., ph: _Optional[_Union[_measureable_units_pb2.AcidityType, _Mapping[_Any, _Any]]] = ...) -> None: ...

class WaterAdditionType(_message.Message):
    __slots__ = ("base", "id", "amount", "timing")
    BASE_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    TIMING_FIELD_NUMBER: _ClassVar[int]
    base: WaterBase
    id: str
    amount: _measureable_units_pb2.VolumeType
    timing: _timing_pb2.TimingType
    def __init__(self, base: _Optional[_Union[WaterBase, _Mapping[_Any, _Any]]] = ..., id: _Optional[str] = ..., amount: _Optional[_Union[_measureable_units_pb2.VolumeType, _Mapping[_Any, _Any]]] = ..., timing: _Optional[_Union[_timing_pb2.TimingType, _Mapping[_Any, _Any]]] = ...) -> None: ...
