---
name: controlar-excepciones-mp
description: Revisión de código estático y refactorización del dominio Recepción de Materia Prima (MP) aplicando manejo estructurado de excepciones, cláusulas de guarda, SOLID y Clean Code.
---

# Skill: Control de Excepciones y Calidad POO en Recepción de Materia Prima

## Propósito
Guiar la revisión estática y refactorización del módulo **Recepción de Materia Prima (MP)** para garantizar robustez frente a datos inválidos, cumplimiento de principios SOLID (SRP y DIP) y estándares de Clean Code de la Unidad 3.

## Reglas de Revisión Estática y Refactorización

1. **Cláusulas de Guarda Defensivas (`ValidadorRecepcionMp`):**
   - Validar al inicio del método `validar(...)` que `detalle`, `producto` y `balanza` no sean `null`.
   - Validar que `especie` y `nombre` del producto no sean nulos ni cadenas vacías (`trim().isEmpty()`).
   - Validar que el peso sea estrictamente mayor a la constante `PESO_MINIMO_PERMITIDO`.
   - Verificar que el peso se encuentre dentro del intervalo `[producto.getPesoMinimo(), producto.getPesoMaximo()]`.

2. **Excepciones Específicas de Dominio:**
   - Lanzar `DatosRecepcionInvalidosException` ante referencias nulas, textos vacíos o pesos menores o iguales al mínimo permitido.
   - Lanzar `PesoFueraDeRangoException` cuando el peso exceda los límites operacionales del producto.
   - Prohibido el uso de validaciones silenciosas o retornos booleanos sin informar la causa del fallo.

3. **Control Estructurado de Excepciones (`ServicioRecepcionMp`):**
   - Invocar `validador.validar(detalle)` dentro de un bloque `try`.
   - Capturar de forma explícita y separada `PesoFueraDeRangoException` y `DatosRecepcionInvalidosException`.
   - **Prohibido** dejar bloques `catch` vacíos o capturar excepciones genéricas (`Exception` o `Throwable`).
   - Registrar el detalle en `Recepcion` y notificar mediante `NotificadorRecepcion` únicamente cuando la validación sea exitosa.

4. **Principios SOLID y Clean Code:**
   - **DIP / SRP:** Mantener la inyección de dependencias por constructor en `ServicioRecepcionMp` sin instanciar implementaciones concretas (`new NotificadorConsola()`, `new ValidadorRecepcionMp()`) dentro de la clase.
   - Usar constantes con nombre significativo y evitar variables de una sola letra.
   - Mantener métodos breves, cohesionados y salidas de consola limpias sin marcos decorativos.
