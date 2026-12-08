class Curso:
    def __init__(self, titulo, nivel):
        self.titulo = titulo
        self.nivel = nivel
        self._inscritos = []

    def inscribir(self, nombre_estudiante):
        nombre = nombre_estudiante.strip()
        if not nombre or nombre in self._inscritos:
            return False
        self._inscritos.append(nombre)
        return True

    def obtener_inscritos(self):
        return list(self._inscritos) # Devuelve una copia

    def resumen(self):
        return f"Curso: {self.titulo} | Nivel: {self.nivel}"