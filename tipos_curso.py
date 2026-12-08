from curso import Curso

class CursoGrabado(Curso):
    def resumen(self):
        return f"{super().resumen()} | Modalidad: Grabado (avanza a tu ritmo, sin horario fijo)"

class CursoEnVivo(Curso):
    def __init__(self, titulo, nivel, horario, plataforma, cupo_max):
        super().__init__(titulo, nivel)
        self.horario = horario
        self.plataforma = plataforma
        self.cupo_max = cupo_max

    def inscribir(self, nombre_estudiante):
        if len(self._inscritos) >= self.cupo_max:
            return False
        return super().inscribir(nombre_estudiante)

    def resumen(self):
        return (f"{super().resumen()} | Modalidad: En vivo ({self.plataforma}, "
                f"{self.horario}) | Cupos: {len(self._inscritos)}/{self.cupo_max}")