from __future__ import annotations
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import date, datetime


class Delivery(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    # Identificadores principales (las 2 primeras columnas que conviertes a texto)
    suborden: str = Field(index=True)   # "Suborden" en CSV
    do: str = Field(index=True)         # "Do" en CSV

    # Estado y empresa/transporte
    estado: Optional[str] = Field(default=None, index=True)      # Planificado / En ruta / Entregado / No Entregado...
    empresa: Optional[str] = None                                 # Empresa transportista
    patente: Optional[str] = None                                 # Placa (si viene en el CSV)

    # Routing
    id_ruta: Optional[int] = Field(default=None, index=True)      # Idruta
    posicion_ruta: Optional[int] = None                           # Posicionruta
    ct: Optional[str] = None                                      # CT / Centro

    # Destino
    direccion: str                                                # Direccion
    localidad: Optional[str] = Field(default=None, index=True)    # Localidad
    region: Optional[str] = Field(default=None, index=True)       # Region

    # Métricas y ventanas
    volumen: Optional[float] = None                               # Volumen
    hora_inicio: Optional[str] = None                             # Horainicio (texto HH:mm)
    hora_fin: Optional[str] = None                                # Horafin (texto HH:mm)

    # Fechas
    fecha_pactada: date = Field(index=True)                       # Fechapactada (dd/mm/aaaa → date)
    fecha_entrega: Optional[date] = Field(default=None, index=True)  # Fechaentrega (si existe)
    hora_entrega: Optional[str] = None                            # Horaentrega (texto)

    # Información de destinatario
    destinatario_nombre: Optional[str] = None                     # Dataname / RecipientName
    destinatario_telefono: Optional[str] = None                   # Phone

    # Geolocalización
    delivery_lat: Optional[float] = None
    delivery_lng: Optional[float] = None

    # Otros identificadores comerciales
    commerce: Optional[str] = None        # Commerce
    parent_order: Optional[str] = None    # ParentOrder
    lpn: Optional[str] = None             # LPN

    # Pago por dirección (primer match del día = True, el resto False)
    pago_unico: bool = Field(default=False, index=True)

    # Clave normalizada para deduplicar direcciones por día
    address_key: Optional[str] = Field(default=None, index=True)

    # Auditoría
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)
