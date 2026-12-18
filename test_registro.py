import unittest
import os
import registro_db as registro

class TestRegistro(unittest.TestCase):

    def setUp(self):
        registro.DB_NAME = "test_trabajos.db"
        if os.path.exists("test_trabajos.db"):
            os.remove("test_trabajos.db")

    def tearDown(self):
        if os.path.exists("test_trabajos.db"):
            os.remove("test_trabajos.db")

    def test_cargar_devuelve_lista(self):
        trabajos = registro.cargar_trabajos()
        self.assertIsInstance(trabajos, list)

    def test_agregar_trabajo(self):
        trabajo = {"titulo": "Prueba", "tipo": "test", "ano": 2026, "descripcion": "trabajo de prueba"}
        registro.agregar_trabajo(trabajo)
        trabajos = registro.cargar_trabajos()
        self.assertEqual(len(trabajos), 1)
        self.assertEqual(trabajos[0]["titulo"], "Prueba")

if __name__ == "__main__":
    unittest.main()