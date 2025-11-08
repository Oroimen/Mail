# new.py — Generador de usuario y contraseña (Gmail) según ES / PT
# Reglas:
#   - Entrada: nombre completo (normalmente en MAYÚSCULAS, sin tildes).
#   - País:
#       ES  -> usuario = 1ª palabra + 2ª (si hay 2 o 3 palabras)
#               usuario = 1ª + 3ª (si hay 4 o más palabras)
#       PT  -> usuario = 1ª palabra + última
#   - Contraseña = Inicial(apellido_usado) en MAYÚSCULA + '.' + nombre_en_minúsculas
#                  + números secuenciales hasta completar 12 caracteres en total.
#   - Ej.: "ALBA MARIA GONZALEZ COSTA" + ES
#          usuario: albagonzalez@gmail.com
#          contraseña: G.alba1234

def pedir_pais(texto_sufijo: str) -> str:
    """Convierte el sufijo (.es, es, .pt, PT, etc.) a 'ES' o 'PT'. Por defecto ES."""
    sufijo = (texto_sufijo or "").strip().replace(".", "").upper()
    return "PT" if sufijo == "PT" else "ES"

def partir_nombre(nombre_completo: str) -> list[str]:
    """Separa por espacios y elimina huecos extra. No usa tildes ni caracteres raros."""
    return [p for p in nombre_completo.strip().split() if p]

def elegir_apellido(tokens: list[str], pais: str) -> str:
    """Devuelve el apellido que toca según las reglas ES/PT."""
    n = len(tokens)
    if pais == "PT":
        return tokens[-1] if n >= 2 else tokens[0]     # último
    # ES
    if n <= 1:
        return tokens[0]                                # caso raro: 1 sola palabra
    if n in (2, 3):
        return tokens[1]                                # 2ª palabra
    return tokens[2]                                    # 3ª palabra (n >= 4)

def crear_usuario_y_contrasena(nombre_completo: str, pais: str) -> tuple[str, str]:
    """Genera (usuario_gmail, contraseña) cumpliendo todas las reglas."""
    partes = partir_nombre(nombre_completo)
    if not partes:
        raise ValueError("No se introdujo un nombre válido.")

    nombre = partes[0].lower()
    apellido_para_regla = elegir_apellido(partes, pais).lower()

    usuario = (nombre + apellido_para_regla).lower() + "@gmail.com"

    # Contraseña: Inicial(apellido) + '.' + nombre + números hasta 12 caracteres
    base = f"{apellido_para_regla[0].upper()}.{nombre}"
    digitos = "1234567890"
    i = 0
    contrasena = base
    while len(contrasena) < 12:
        contrasena += digitos[i % len(digitos)]
        i += 1
    contrasena = contrasena[:12]  # por si acaso

    return usuario, contrasena

def main():
    try:
        nombre_completo = input("Introduce nombre y apellidos (en MAYÚSCULAS si quieres):\n")
        sufijo = input("Introduce sufijo de país (.es, .pt). Pulsa Enter para (.es):\n")
        pais = pedir_pais(sufijo)

        usuario, contrasena = crear_usuario_y_contrasena(nombre_completo, pais)

        print("\n--- Sugerencias generadas ---")
        print(f"Usuario sugerido: {usuario}")
        print(f"Contraseña sugerida: {contrasena}")
        print("-----------------------------")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
