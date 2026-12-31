import json
import os
import re
import sys

def analizar_codigo_java(ruta_archivo: str, contenido: str) -> list[str]:
    errores = []
    nombre_archivo = os.path.basename(ruta_archivo)

    # 1. Bloquear catch vacios
    if re.search(r"catch\s*\([^)]+\)\s*\{\s*(//[^\n]*\s*)?\}", contenido):
        errores.append(f"[{nombre_archivo}] Bloque catch vacio detectado.")

    # 2. Bloquear catch genericos Exception o Throwable
    if re.search(r"catch\s*\(\s*(Exception|Throwable)\s+\w+\s*\)", contenido):
        errores.append(f"[{nombre_archivo}] Captura generica Exception/Throwable prohibida; use excepciones especificas.")

    # 3. Bloquear violaciones de DIP en ServicioRecepcionMp
    if nombre_archivo == "ServicioRecepcionMp.java":
        if re.search(r"new\s+(NotificadorConsola|ValidadorRecepcionMp)\s*\(", contenido):
            errores.append(f"[{nombre_archivo}] Violacion de DIP: no instancie dependencias concretas dentro del servicio.")

    # 4. Bloquear variables de una sola letra
    declaraciones = re.findall(
        r"\b(?:int|double|float|long|boolean|String|char|var|Producto|Balanza|Barco|Digitador|Recepcion|RecepcionDetalle|Exception|PesoFueraDeRangoException|DatosRecepcionInvalidosException)\s+([a-zA-Z])\b",
        contenido
    )
    if declaraciones:
        errores.append(f"[{nombre_archivo}] Variables de una sola letra detectadas: {', '.join(declaraciones)}.")

    # 5. Bloquear metodos extensos (> 40 lineas)
    lineas = contenido.splitlines()
    en_metodo = False
    llaves = 0
    inicio_metodo = 0
    nombre_metodo = ""
    for idx, linea in enumerate(lineas, start=1):
        match_metodo = re.search(r"\b(?:public|private|protected)\s+(?:static\s+)?[\w<>]+\s+(\w+)\s*\([^)]*\)\s*(?:throws\s+[\w,\s]+)?\{", linea)
        if match_metodo and not en_metodo:
            en_metodo = True
            llaves = linea.count("{") - linea.count("}")
            inicio_metodo = idx
            nombre_metodo = match_metodo.group(1)
            continue
        if en_metodo:
            llaves += linea.count("{") - linea.count("}")
            if llaves <= 0:
                longitud = idx - inicio_metodo + 1
                if longitud > 40:
                    errores.append(f"[{nombre_archivo}] Metodo extenso '{nombre_metodo}' ({longitud} lineas; maximo 40).")
                en_metodo = False

    # 6. Bloquear marcos decorativos en consola
    if re.search(r"(===+|---+|___+|\*\*\*+|###+|╔|═|╚|┌|─|└)", contenido):
        errores.append(f"[{nombre_archivo}] Marcos decorativos en salida de consola prohibidos.")

    return errores

def main():
    entrada = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    archivos_a_revisar = {}

    if entrada:
        try:
            payload = json.loads(entrada)
            tool_input = payload.get("tool_input", {})
            file_path = tool_input.get("file_path") or tool_input.get("path") or ""
            content = tool_input.get("content") or tool_input.get("new_str") or ""
            if file_path.endswith(".java") and content:
                archivos_a_revisar[file_path] = content
        except json.JSONDecodeError:
            pass

    if not archivos_a_revisar and os.path.isdir("src"):
        for archivo in sorted(os.listdir("src")):
            if archivo.endswith(".java"):
                ruta = os.path.join("src", archivo)
                with open(ruta, "r", encoding="utf-8") as f:
                    archivos_a_revisar[ruta] = f.read()

    todos_los_errores = []
    for ruta, contenido in archivos_a_revisar.items():
        todos_los_errores.extend(analizar_codigo_java(ruta, contenido))

    if todos_los_errores:
        motivo = "Validacion SOLID/Clean Code fallida:\n- " + "\n- ".join(todos_los_errores)
        respuesta = {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": motivo
            }
        }
        print(json.dumps(respuesta, ensure_ascii=False))
        sys.exit(2)

    respuesta_ok = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "allow",
            "permissionDecisionReason": "Codigo Java cumple con principios SOLID y Clean Code."
        }
    }
    print(json.dumps(respuesta_ok, ensure_ascii=False))
    sys.exit(0)

if __name__ == "__main__":
    main()
