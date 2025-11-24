import logging
import azure.functions as func


def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Procesando solicitud de bienvenida.")

    nombre = req.params.get("nombre")
    if not nombre:
        return func.HttpResponse(
            "Debes proporcionar el parámetro 'nombre' en la URL.",
            status_code=400
        )

    mensaje = (
        f"Te doy la bienvenida a este módulo de Pontia. Tu nombre es {nombre}."
    )
    return func.HttpResponse(mensaje, status_code=200)
