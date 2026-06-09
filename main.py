import sqlobject as SO 
from dotenv import load_dotenv
import os 

load_dotenv()

database = "mysql://{}:{}@{}/{}".format(
    os.getenv("USER"),
    os.getenv("PASSWORD"),
    os.getenv("SERVER"),
    os.getenv("DB")
)

__connection__ = SO.connectionForURI(database)

class Area(SO.SQLObject):
    nombre = SO.StringCol(length=40,varchar=True)
    empleados = SO.MultipleJoin("Empleado")
    

class Empleado(SO.SQLObject):
    nombre = SO.StringCol(length=40,varchar=True)
    apellido = SO.StringCol(length=40,varchar=True)
    hijos = SO.IntCol()
    activo = SO.BoolCol()
    area = SO.ForeignKey("Area", default=None, cascade=False)
    habilidades = SO.RelatedJoin("Habilidades")


class Habilidades(SO.SQLObject):
    nombre = SO.StringCol(length=40,varchar=True)
    peso = SO.FloatCol()
    empleados = SO.RelatedJoin("Empleado")

Habilidades.dropTable(ifExists=True)
Empleado.dropTable(ifExists=True)
Area.dropTable(ifExists=True)

Area.createTable()
Empleado.createTable()
Habilidades.createTable()

calc= Habilidades(nombre="Calculo", peso=8.9)
prog = Habilidades(nombre="Programacion", peso=9.5)
rel = Habilidades(nombre="Relaciones", peso=6.2)

const = Area(nombre='Contabilidad')
ing = Area(nombre='Ingenieria')
mae = Area(nombre='Maestranza')
rrhh = Area(nombre='Recursos Humanos')

Empleado(nombre='Fabian', apellido='Ruiz', hijos = 2, activo = True, area = rrhh)

Empleado(nombre='Christian', apellido='Romero', hijos = 0, activo = True, area = rrhh)

Empleado(nombre='Agustina', apellido='Salamanca', hijos = 1, activo = False)

agustina = Empleado.get(3)

agustina.area = const

areaRRHH = Area.selectBy(nombre="Recursos Humanos")

for emp in areaRRHH.getOne().empleados:
    emp.activo = False

esp = Empleado.get(3)

print(esp.area.nombre)

# print(dir(Empleado))
# print(dir(Habilidades))

prog.addEmpleado(Empleado.get(1))
rel.addEmpleado(Empleado.get(3))

Empleado.get(2).addHabilidades(prog)
Empleado.get(3).addHabilidades(Habilidades.get(1))

for hab in Empleado.get(3).habilidades:
    print(hab.nombre)

for empl in Habilidades.get(2).empleados:
    print(empl)