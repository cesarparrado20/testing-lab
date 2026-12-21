# Hypothesis Lab

Laboratorio en español para aprender Property-Based Testing en Python 3.13. La charla **Hypothesis: Beyond Unit Testing** recorre cinco situaciones de una app de pagos en 28 diapositivas con notas para unos 45 minutos. El laboratorio contiene los mismos cinco escenarios y 18 pruebas de Pytest.

## Primer recorrido

Instala Docker con Compose y usa contenedores Linux. Ejecuta los comandos desde la raíz. La primera construcción descarga las imágenes y las dependencias. Los ejemplos se ejecutan en memoria, sin cuentas de nube ni servicios externos.

```bash
docker compose build
docker compose run --rm lab pytest -v
docker compose up -d slides
```

Abre [la clase desde el inicio](http://localhost:3030/1). Las cinco primeras diapositivas explican qué es una propiedad y para qué sirve Hypothesis. Entre la [diapositiva 6](http://localhost:3030/6) y la [13](http://localhost:3030/13) puedes aprender a leer las pruebas antes de ejecutar los cinco casos.

- [Estrategias y `@given`](http://localhost:3030/6). Lee la expresión de dentro hacia fuera y explora el [selector de estrategias](http://localhost:3030/8).
- [Datos relacionados](http://localhost:3030/9). Usa `@st.composite` y `draw` para elegir un importe según el saldo. Distingue cuándo descartar un caso con `assume` y cuándo comprobar el resultado con `assert`.
- [Pruebas con estado](http://localhost:3030/11). Sigue una secuencia de reembolsos con `@initialize`, `@rule`, `@precondition` y `@invariant`. Descubre cómo `st.data()` y `data.draw` permiten elegir el importe en cada paso.
- [Configuración](http://localhost:3030/13). Compara los perfiles de `settings` para desarrollo y CI.

Luego aplica la misma pregunta en cada situación. ¿Qué debe cumplirse aunque cambien los datos?

1. [Contador de intentos](http://localhost:3030/14). Registra un éxito, activa el error y registra un fallo. Compara el total con los dos contadores parciales. Abre [su prueba real](tests/test_counter.py).
2. [Transferencias](http://localhost:3030/19). Comprueba cuánto dinero queda entre ambas cuentas y cuánto recibió el destino.
3. [Cobros repetidos](http://localhost:3030/22). Reenvía el mismo pago y compara los cobros.
4. [Reembolsos](http://localhost:3030/24). Intenta devolver más de lo que queda disponible.
5. [Estado de un depósito](http://localhost:3030/26). Prueba completar el depósito antes y después de procesarlo.

```bash
docker compose run --rm lab pytest tests/test_counter.py -v
docker compose run --rm lab pytest tests/test_counter.py::test_total_matches_history -v
docker compose run --rm lab pytest --hypothesis-show-statistics
docker compose run --rm lab bash
```

Dentro de Bash puedes ejecutar `python` o `pytest`. Sal con `exit`. Los dos servicios son independientes. El laboratorio monta `src` y `tests` y lee `pyproject.toml` desde el equipo. No hace falta reconstruir para editar un escenario.

## De ejemplos a propiedades

Un test unitario puede comprobar que un éxito deja el total en uno. Es fácil de leer y documenta un caso conocido. Una **propiedad** describe una relación que esperamos para cada entrada de un dominio. En el contador, el total debe coincidir con la longitud de la historia de éxitos y fallos. Ambas pruebas pueden ser unitarias y ejecutarse con Pytest.

[Hypothesis](https://hypothesis.readthedocs.io/en/latest/) invoca la prueba decorada con `@given` usando entradas que cumplen las estrategias. Explora casos pequeños, bordes y combinaciones, puede reutilizar fallos anteriores y simplifica los que encuentra. Pasar la prueba aporta evidencia sobre los ejemplos ejecutados. Todavía pueden existir fallos en otras entradas.

- **Strategies** describen qué datos producir. En [transferencias](tests/test_bank_transfer.py), `@st.composite` genera primero el saldo y luego un importe positivo que cabe en él. La propiedad de rechazo construye el exceso por separado.
- **Filtros**. `assume` descarta el ejemplo actual si la condición es falsa. En [idempotencia](tests/test_idempotency.py) interesa comparar dos importes distintos. Si un filtro rechaza demasiados ejemplos, la exploración se encarece y puede activar un control de salud. Prefiere acotar las estrategias.
- **Shrinking** busca un caso más sencillo que reproduzca el fallo. Puede quitar operaciones y reducir valores. El resultado depende de la estrategia y no garantiza un mínimo global. En el informe busca `Failing test case`, la aserción y los argumentos. Conserva una regresión con `@example` o un test específico.
- **Invariantes de dominio** son condiciones que el agregado debe preservar después de cada comando. Un rechazo exige verificar tanto la excepción como el estado posterior. Conservar dinero tampoco basta si la transferencia no mueve nada. Por eso se verifica el importe recibido.
- **Stateful Testing** genera historias de acciones. En [el depósito](tests/test_state_machine.py), `@rule` ofrece operaciones, `@precondition` habilita las que corresponden y `@invariant` compara el estado con el modelo. Una regla adicional intenta transiciones prohibidas. Las trazas se leen en orden, desde la inicialización.

## Mapa de los escenarios

Cada fila enlaza la implementación y su archivo de pruebas. Dentro de cada archivo conviven ejemplos fijos y propiedades generadas.

| Escenario | Propiedad que conviene observar | Pruebas |
| --- | --- | --- |
| [Contador](src/counter.py) | Total igual a éxitos más fallos, incluso después de reiniciar | [Secuencias](tests/test_counter.py) |
| [Transferencias](src/bank_transfer.py) | Conservación, abono exacto y rechazo atómico | [Saldos relacionados](tests/test_bank_transfer.py) |
| [Idempotencia](src/idempotency.py) | Una clave cobra una sola vez y un conflicto conserva el cobro original | [Reintentos](tests/test_idempotency.py) |
| [Reembolsos](src/refunds.py) | El acumulado coincide con los recibos y nunca excede el pago | [Historial](tests/test_refunds.py) |
| [Depósito](src/state_machine.py) | Solo se permiten tres transiciones | [Máquina de estados](tests/test_state_machine.py) |

Todos los importes se expresan en centavos enteros.

En un consumidor serverless, un evento puede volver a entregarse si falla la confirmación. Reutiliza el identificador lógico del pago. El procesador del ejemplo recuerda los cobros solo durante la vida de la instancia. Coordinar procesos concurrentes y persistir el efecto quedaría fuera del ejercicio.

## Perfil local y CI

[tests/conftest.py](tests/conftest.py) selecciona `dev` por defecto. El volumen `examples` conserva la base local de ejemplos entre ejecuciones. El perfil `ci` usa `derandomize=True` para repetir la exploración con el mismo entorno y desactiva la base por defecto.

| Perfil | Presupuesto de ejemplos | Pasos por historia |
| --- | --- | --- |
| dev | 60 | 25 |
| ci | 200 | 50 |

```bash
docker compose run --rm -e HYPOTHESIS_PROFILE=ci lab pytest -q
docker compose run --rm lab pytest tests/test_refunds.py --hypothesis-show-statistics
```

Las estadísticas muestran casos válidos, descartes y motivo de parada. Un dominio pequeño puede agotarse. Para CI, construye `lab` y usa el código de salida de Pytest para decidir si continuar.

## Presentación y modo presentador

```bash
docker compose up slides
# O en segundo plano
docker compose up -d slides
docker compose run --rm slides npm run build
docker compose down
```

- Proyecta [la vista del público](http://localhost:3030) y abre [el modo presentador](http://localhost:3030/presenter) en otra ventana para ver las notas. Las flechas avanzan las revelaciones y las diapositivas. Interactúa con los botones en la ventana proyectada, ya que el estado local de Vue pertenece a cada ventana.
- [slides/slides.md](slides/slides.md) contiene el guion y las importaciones de regiones Python. Compose monta `src` y `tests` bajo `/lab/slides/lab` en modo de solo lectura. Edita los originales desde el equipo. Vite sondea los cambios para HMR en Docker Desktop.
- La diapositiva 8 muestra valores ilustrativos. Las diapositivas 14, 16, 17, 20, 23, 25 y 27 son simulaciones Vue. La comparación y la reducción siguen ejemplos preparados. Para reproducir en Python el fallo de la diapositiva 18, sigue el ejercicio 1 en otra terminal.
- La compilación deja la aplicación estática en `slides/dist`. Para servirla en la raíz de un sitio, configura la ruta de respaldo hacia `index.html`. Revisa las notas antes de distribuir la compilación.
- El contenedor usa Node 22 y `npm ci` con el archivo de bloqueo. `node_modules` tiene un volumen propio. Si cambias el bloqueo, actualiza el volumen con `docker compose run --rm slides npm ci`. Reconstruye las imágenes cuando cambien las dependencias. Las etiquetas base siguen las ramas solicitadas de Python 3.13 y Node 22.

## Cinco ejercicios con defectos intencionales

Primero ejecuta cada comando con el código original. Introduce un solo cambio, guarda y repite. Lee la aserción y el ejemplo reducido. **Deshaz el cambio y vuelve a comprobar que pasa antes de seguir.** Los ejemplos concretos pueden variar.

### 1. Perder una operación

En [src/counter.py](src/counter.py) quita `self.total += 1` solo de `record_failure`.

```bash
docker compose run --rm lab pytest tests/test_counter.py -k total_matches -q
```

Una historia `[False]` basta. Hubo un intento fallido y el total sigue en cero. La prueba manual que registra un éxito sigue pasando.

### 2. Perder un centavo en una transferencia

En [src/bank_transfer.py](src/bank_transfer.py), agrega `target.balance -= 1` justo después de `target.deposit(amount)` dentro de `transfer`.

```bash
docker compose run --rm lab pytest tests/test_bank_transfer.py -k conserves_money -q
```

Compara la suma de los dos saldos antes y después de la transferencia. Falta un centavo aunque el origen se haya debitado correctamente.

### 3. Cobrar el reintento

En [src/idempotency.py](src/idempotency.py) agrega `self.charged += amount` justo antes de `return False`.

```bash
docker compose run --rm lab pytest tests/test_idempotency.py -k replaying -q
```

Busca una clave y dos entregas. El diccionario recuerda un pago, pero el acumulado incluye dos cargos.

### 4. Reembolsar un centavo de más

En [src/refunds.py](src/refunds.py) cambia el límite superior de `amount <= self.available` a `amount <= self.available + 1`.

```bash
docker compose run --rm lab pytest tests/test_refunds.py -k TestRefunds -q
```

Busca `pay(total=1)` seguido de `exceed_balance(extra=1)`. Se aceptaron dos centavos frente a uno disponible. La regla exige `InvalidRefund` antes de cualquier cambio.

### 5. Saltar el procesamiento

En [src/state_machine.py](src/state_machine.py) añade `State.SUCCESSFUL` al conjunto de destinos de `State.PENDING`.

```bash
docker compose run --rm lab pytest tests/test_state_machine.py -k TestDeposit -q
```

La traza intenta completar un depósito nuevo. `DID NOT RAISE` indica que faltó el rechazo esperado.

## Ejemplos retirados

Los doce escenarios anteriores y sus pruebas se conservan en [deprecated/examples.zip](deprecated/examples.zip) solo como referencia histórica. Quedan fuera de la instalación, de Pytest y de los servicios de Docker Compose.

## Referencias oficiales

Consulta [la guía de Hypothesis](https://hypothesis.readthedocs.io/en/latest/) y su [guía de Stateful Testing](https://hypothesis.readthedocs.io/en/latest/stateful.html), [la ejecución de pruebas con Pytest](https://docs.pytest.org/en/stable/how-to/usage.html) y las guías de Slidev sobre [modo presentador](https://sli.dev/guide/ui), [fragmentos de archivos](https://sli.dev/features/import-snippet) y [Shiki Magic Move](https://sli.dev/features/shiki-magic-move).
