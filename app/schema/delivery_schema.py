from __future__ import annotations
from sqlmodel import SQLModel
from typing import Optional
from datetime import date, datetime


class DeliveryBase(SQLModel):
    suborden: str
    do: str

    estado: Optional[str] = None
    empresa: Optional[str] = None
    patente: Optional[str] = None

    id_ruta: Optional[int] = None
    posicion_ruta: Optional[int] = None
    ct: Optional[str] = None

    direccion: str
    localidad: Optional[str] = None
    region: Optional[str] = None

    volumen: Optional[float] = None
    hora_inicio: Optional[str] = None
    hora_fin: Optional[str] = None

    fecha_pactada: date
    fecha_entrega: Optional[date] = None
    hora_entrega: Optional[str] = None

    destinatario_nombre: Optional[str] = None
    destinatario_telefono: Optional[str] = None

    delivery_lat: Optional[float] = None
    delivery_lng: Optional[float] = None

    commerce: Optional[str] = None
    parent_order: Optional[str] = None
    lpn: Optional[str] = None

    pago_unico: bool = False
    address_key: Optional[str] = None


class DeliveryCreate(DeliveryBase):
    # Para crear: el servidor puede calcular address_key y pago_unico durante la importación
    pass


class DeliveryUpdate(SQLModel):
    # Para ediciones manuales posteriores (si las permites)
    estado: Optional[str] = None
    patente: Optional[str] = None
    destinatario_nombre: Optional[str] = None
    destinatario_telefono: Optional[str] = None
    fecha_entrega: Optional[date] = None
    hora_entrega: Optional[str] = None


class DeliveryPublic(DeliveryBase):
    id: int
    created_at: datetime
    updated_at: datetime
