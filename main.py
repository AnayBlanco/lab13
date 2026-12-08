from tipos_curso import CursoGrabado, CursoEnVivo

# 1. Crear cursos
c_grabado = CursoGrabado("Introducción a Python", "principiante")
c_vivo = CursoEnVivo("Estructuras de Datos", "intermedio", "Martes 4pm", "Zoom", 2)
c_grabado_2 = CursoGrabado("Git y GitHub", "principiante")

# 2. Pruebas de inscripción
print("Inscribir Ana en grabado:", c_grabado.inscribir("Ana"))       # True
print("Duplicar Ana en grabado:", c_grabado.inscribir("Ana"))        # False (duplicado)

print("Inscribir Luis en vivo:", c_vivo.inscribir("Luis"))           # True
print("Inscribir Sofía en vivo:", c_vivo.inscribir("Sofía"))         # True
print("Inscribir Carlos en vivo:", c_vivo.inscribir("Carlos"))       # False (cupo lleno)

# 3. Polimorfismo (recorrer sin preguntar el tipo)
print("\n--- CATÁLOGO DE CURSOS ---")
catalogo = [c_grabado, c_vivo, c_grabado_2]
for curso in catalogo:
    print(curso.resumen())

# 4. Filtrado de nivel "principiante"
principiantes = [c for c in catalogo if c.nivel == "principiante"]
print(f"\nCursos de nivel principiante encontrados: {len(principiantes)}")