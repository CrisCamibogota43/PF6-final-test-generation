import json
from typing import Any, Dict, List, Optional
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE_URL = "https://api-colombia.com/api/v1"


def consultar_endpoint(endpoint: str) -> List[Dict[str, Any]]:
    """Consulta un endpoint de API Colombia usando la librería estándar."""
    url = f"{BASE_URL}/{endpoint.strip('/')}"
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urlopen(req, timeout=10) as respuesta:
            contenido = respuesta.read().decode("utf-8")
            datos = json.loads(contenido)
            return datos if isinstance(datos, list) else []
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as error:
        print(f"Error al conectar con la API ({endpoint}): {error}")
        return []


def elegir_dato_api(endpoint: str, etiqueta: str) -> Optional[Dict[str, Any]]:
    """Muestra registros de un endpoint ingresado por el usuario y permite elegir uno."""
    registros = consultar_endpoint(endpoint)
    if not registros:
        print(f"No se encontraron datos en '{endpoint}'. Se continuará sin dato de la API.")
        return None

    print(f"\n--- {etiqueta} desde API Colombia (primeros 15) ---")
    muestra = registros[:15]
    for i, item in enumerate(muestra, start=1):
        nombre = item.get("name", "Sin nombre")
        print(f"{i}. {nombre}")

    opcion = input(f"\nIngresa el número de {etiqueta.lower()} (o Enter para omitir): ").strip()
    if opcion.isdigit():
        idx = int(opcion) - 1
        if 0 <= idx < len(muestra):
            return muestra[idx]
    return None


def ingresar_platos() -> List[Dict[str, str]]:
    """Solicita al usuario los platos típicos para construir el menú."""
    platos: List[Dict[str, str]] = []
    print("\n--- Ingreso de platos típicos colombianos ---")
    print("Deja el nombre vacío y presiona Enter para finalizar.\n")

    while True:
        nombre = input("Nombre del plato (ej. Ajiaco, Bandeja Paisa, Lechona): ").strip()
        if not nombre:
            break

        categoria = input("Categoría (Entrada / Plato fuerte / Bebida / Postre): ").strip() or "Plato fuerte"
        ingredientes = input("Ingredientes principales: ").strip() or "Ingredientes típicos"
        precio = input("Precio (ej. $26.000 COP): ").strip() or "A consultar"

        platos.append({
            "nombre": nombre,
            "categoria": categoria,
            "ingredientes": ingredientes,
            "precio": precio,
        })
        print(f"Plato '{nombre}' agregado.\n")

    return platos


def construir_menu(
    endpoint: str,
    dato_api: Optional[Dict[str, Any]],
    platos: List[Dict[str, str]],
) -> str:
    """Genera la salida formateada del menú típico colombiano."""
    origen = dato_api.get("name", "Colombia") if dato_api else "Colombia"
    descripcion = (dato_api.get("description") or "").strip() if dato_api else ""

    salida = [
        "=" * 60,
        "              MENÚ TÍPICO COLOMBIANO",
        "=" * 60,
        f"Endpoint consultado: /api/v1/{endpoint.strip('/')}",
        f"Dato seleccionado de la API: {origen}",
    ]

    if descripcion:
        resumen = descripcion[:130] + ("..." if len(descripcion) > 130 else "")
        salida.append(f"Detalle API: {resumen}")

    salida.append("-" * 60)

    if not platos:
        salida.append("No se ingresaron platos típicos.")
    else:
        for idx, plato in enumerate(platos, start=1):
            salida.extend([
                f"{idx}. {plato['nombre'].upper()} ({plato['categoria']}) - {plato['precio']}",
                f"   Ingredientes: {plato['ingredientes']}",
                "",
            ])

    salida.append("=" * 60)
    return "\n".join(salida)

def main():
  print("Hello learners!")
  endpoint_usuario = (
      input(
          "Ingresa el endpoint de API Colombia a consultar (ej. Department,"
          " Region, TouristicAttraction): "
      ).strip()
      or "Department"
  )

  dato_api = elegir_dato_api(endpoint_usuario, "Registros")
  platos_usuario = ingresar_platos()
  menu = construir_menu(endpoint_usuario, dato_api, platos_usuario)

  print("\n" + menu)

if __name__=="__main__":
  main()