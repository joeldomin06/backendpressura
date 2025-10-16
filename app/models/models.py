"""App Models"""
#Tipos de Elementos de SQL-Alchemy
from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship
#from sqlalchemy import func
#Tipos de Variables de SQL-Alchemy
from sqlalchemy.types import Integer,TEXT,Boolean, VARCHAR, DateTime, Float
#Tipos de Datos Especiales de Postgres
#from sqlalchemy.dialects.postgresql import *
from app.database.db import Base

from datetime import datetime

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(TEXT)
    mail = Column(TEXT, nullable=False)
    password = Column(TEXT, nullable=False)
    is_active = Column(Boolean,default=False)

class Station(Base):
    __tablename__ = "station"
    id = Column(Integer, primary_key=True)
    name = Column(TEXT, unique=True)
    location = Column(TEXT)
    latitude = Column(Float)
    longitude = Column(Float)
    devices = relationship("Device", back_populates="station")

class Device(Base):
    __tablename__ = "device"
    id = Column(Integer, primary_key=True)
    name = Column(TEXT)
    type = Column(VARCHAR(50))  # e.g., "valve", "compressor", "tank"
    status = Column(VARCHAR(20), default="online")
    station_id = Column(Integer, ForeignKey("station.id"))
    station = relationship("Station", back_populates="devices")
    sensors = relationship("Sensor", back_populates="device")
    commands = relationship("ActuatorCommand", back_populates="device")

class Sensor(Base):
    __tablename__ = "sensor"
    id = Column(Integer, primary_key=True)
    name = Column(TEXT)
    unit = Column(VARCHAR(20))  # e.g., bar, °C, L/min
    sensor_type = Column(VARCHAR(50))  # e.g., pressure, temperature
    device_id = Column(Integer, ForeignKey("device.id"))
    device = relationship("Device", back_populates="sensors")
    readings = relationship("SensorReading", back_populates="sensor")

class SensorReading(Base):
    __tablename__ = "sensor_reading"
    id = Column(Integer, primary_key=True)
    sensor_id = Column(Integer, ForeignKey("sensor.id"))
    timestamp = Column(DateTime, default=datetime.now, index=True)
    value = Column(Float)
    sensor = relationship("Sensor", back_populates="readings")

class ActuatorCommand(Base):
    __tablename__ = "actuator_command"
    id = Column(Integer, primary_key=True)
    device_id = Column(Integer, ForeignKey("device.id"))
    timestamp = Column(DateTime, default=datetime.now)
    command = Column(TEXT)  # e.g., "open", "close"
    executed = Column(Boolean, default=False)
    device = relationship("Device", back_populates="commands")

class Alarm(Base):
    __tablename__ = "alarm"
    id = Column(Integer, primary_key=True)
    station_id = Column(Integer, ForeignKey("station.id"))
    timestamp = Column(DateTime, default=datetime.now)
    severity = Column(VARCHAR(20))  # "low", "medium", "critical"
    message = Column(TEXT)
    active = Column(Boolean, default=True)

class MaintenanceEvent(Base):
    __tablename__ = "maintenance_event"
    id = Column(Integer, primary_key=True)
    station_id = Column(Integer, ForeignKey("station.id"))
    description = Column(TEXT)
    timestamp = Column(DateTime, default=datetime.now)
    performed_by = Column(TEXT)
