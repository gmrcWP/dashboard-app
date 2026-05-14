from datetime import datetime, UTC
from zoneinfo import ZoneInfo
from flask_appbuilder import Model
from sqlalchemy import Boolean, Column, DateTime, Integer, Numeric, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from flask_appbuilder.filemanager import ImageManager
from flask_appbuilder.models.mixins import ImageColumn

class Categoria(Model):
    __tablename__="categoria"
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(Text, nullable=True)
    imagen = Column(ImageColumn(size=(300, 300, True), thumbnail_size=(30, 30, True)))
    estado = Column(Boolean, nullable=True)
    creado_en = Column(DateTime, default=datetime.now, nullable=False)
    actualizado_en = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    
    productos = relationship(
        "Producto",
        back_populates="categorias"
    )
    
    def __repr__(self):
        return  self.nombre
    
class Producto(Model):
    __tablename__="producto"
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(Text, nullable=True)
    precio = Column(Numeric(10, 2), nullable=True)
    categoria_id = Column(Integer, ForeignKey("categoria.id"), nullable=False)
    imagen = Column(ImageColumn(size=(300, 300, True), thumbnail_size=(30, 30, True)))
    estado = Column(Boolean, nullable=True)
    creado_en = Column(DateTime, default=datetime.now, nullable=False)
    actualizado_en = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    categorias = relationship(
        "Categoria",
        back_populates="productos"
    )
    
    def __repr__(self):
        return  self.nombre