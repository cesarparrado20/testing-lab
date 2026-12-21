---
theme: default
title: 'Hypothesis: Beyond Unit Testing'
info: 'Property-Based Testing, Domain Invariants & Stateful Testing'
aspectRatio: 16/9
colorSchema: dark
transition: slide-left
favicon: /mark.svg
fonts:
  provider: none
defaults:
  layout: default
mdc: false
---

<SearchSpace />
<div class="hero">
  <div class="kicker">Cinco casos de una app de pagos</div>
  <h1>Hypothesis:<br><span>Beyond</span><br>Unit Testing</h1>
  <p>¿Cómo encontrar un error que no se nos ocurrió probar?</p>
  <div class="tagline">Property-Based Testing, Domain Invariants &amp; Stateful Testing</div>
</div>

<!--
1 min. Imagina que trabajamos en la misma app de pagos. El equipo ya tiene pruebas, todas pasan y, aun así, un cliente ve un dato incorrecto. ¿Cómo podemos descubrir qué caso se nos escapó?

Vamos a aprender una sola técnica y usarla en cinco situaciones de la app. Empezaremos por el contador de intentos. Al terminar podrás escribir una regla en una frase y entender el caso que encontró Hypothesis. El punto rojo señala un fallo que veremos en la práctica.
-->

---

<div class="kicker">Para empezar</div>

# ¿Qué es una propiedad?

<div class="lesson">Una <strong>propiedad</strong> es una regla que el programa debe cumplir <em>aunque cambien los datos</em>.</div>

<div class="prompt">Pensemos en un contador de pagos. Cada intento debe contar, aunque el pago falle.</div>

<!--
1,5 min. Empieza por el requisito del contador. Si una persona intenta pagar y el banco rechaza el pago, el equipo de soporte necesita saber que hubo un intento. Acordamos contar todos los intentos desde el último reinicio.

Subraya «aunque cambien los datos». La regla se aplica si hay un intento, si hay muchos y si todos fallan. Llamamos propiedad a esa afirmación que se puede comprobar. Pregunta qué dos cantidades mirarían para averiguar si el contador funciona.
-->

---

<div class="kicker">Para empezar</div>

# ¿Qué cambia al probar una regla?

<div class="steps">
  <div><b>Un caso</b>Si hago tres intentos, el contador debe marcar tres.</div>
  <div><b>Una propiedad</b>El total debe coincidir con la cantidad de intentos que enviamos desde el último reinicio.</div>
</div>

<div class="prompt" v-click>La misma regla nos sirve para comprobar cero, tres o cien intentos, en cualquier combinación de éxitos y fallos.</div>

<!--
1,5 min. Lee en voz alta la primera frase. Ese caso conocido da una respuesta concreta. Si cambiamos la cantidad a cien, tendríamos que cambiar el resultado esperado del ejemplo.

En la segunda frase sabemos de dónde sacar la respuesta para cada prueba. Basta con contar cuántos intentos enviamos y compararlos con el total que muestra la app. Podemos repetir esa misma comparación con muchas entradas. Revela el último párrafo y pregunta cómo haríamos eso sin escribir cien pruebas a mano.
-->

---

<div class="kicker">Para empezar</div>

# ¿Qué es Property-Based Testing?

<div class="lesson">Hacer <strong>pruebas basadas en propiedades</strong> es comprobar una misma regla automáticamente con muchas entradas distintas.</div>

<div class="process" v-motion :initial="{ opacity: 0, y: 16 }" :enter="{ opacity: 1, y: 0 }"><strong>Cambiar los datos</strong><i>→</i>Ejecutar<i>→</i><strong>Comprobar la regla</strong></div>

Para cada nueva prueba, volvemos a poner el contador en cero.

<!--
1,5 min. En una ejecución enviamos dos éxitos. En otra, tres fallos. Siempre comparamos lo que mandamos con lo que la aplicación contó. Explica por qué ponemos el contador en cero para cada prueba. Si lo dejamos con el valor anterior, ya no sabemos qué secuencia estamos midiendo.

Pide al grupo repetir la idea con sus palabras. Lo que cambia son los datos. Lo que permanece es la regla. Todavía falta saber quién propone los datos y cómo se presenta el error.
-->

---

<div class="kicker">Para empezar</div>

# ¿Para qué sirve Hypothesis?

Hypothesis es una biblioteca de Python que **busca entradas que hagan fallar tu prueba**.

<div class="steps">
  <div><b>Tú defines</b>Qué datos puede usar y qué regla debe comprobar.</div>
  <div><b>Hypothesis</b>Genera datos y ejecuta tu prueba muchas veces.</div>
  <div v-click><b>Si algo falla</b>Intenta encontrar un caso más sencillo que produzca el mismo error.</div>
</div>

<!--
2 min. La biblioteca no conoce las decisiones de nuestra app. Nosotros le decimos que un intento puede terminar con éxito o fallo y que el total debe incluir ambos. La descripción de los datos que puede generar se llama estrategia. La prueba contiene la regla.

Hypothesis explora distintas combinaciones, incluidas entradas cortas y casos límite. Si todas pasan, tenemos evidencia sobre lo que se comprobó. No demuestra que el programa entero sea correcto. Si una falla, la entrada problemática se llama contraejemplo. Antes de probar la app, vamos a aprender a leer las instrucciones que usa la biblioteca.
-->

---

<div class="kicker">Cómo leer las pruebas</div>

# ¿Qué es una estrategia?

Una **estrategia** describe qué datos puede generar Hypothesis.

```python
from hypothesis import given, strategies as st
```

<div class="prompt">Usamos <strong>st</strong> como nombre corto de <strong>strategies</strong>.</div>

<div class="process" v-click><strong>st.booleans()</strong><i>→</i>True (éxito)<i>o</i>False (fallo)</div>

<!--
1 min. Abre la primera línea de tests/test_counter.py. El nombre completo del módulo es strategies. La expresión as st nos permite escribir st en el resto del archivo. Es una abreviatura que elegimos al importar.

Avanza. Una estrategia booleana describe dos valores posibles. En el contador decidimos interpretar True como un pago exitoso y False como uno fallido. La estrategia describe los valores posibles. ¿Cómo hacemos para que esos valores lleguen a la prueba?
-->

---

<div class="kicker">Cómo leer las pruebas</div>

# ¿Cómo llegan los datos a la prueba?

<div class="formula"><span :class="{lit:$clicks === 2}">@given(</span><span :class="{lit:$clicks === 1}">st.lists(</span><span :class="{lit:$clicks === 0}">st.booleans()</span><span :class="{lit:$clicks === 1}">)</span><span :class="{lit:$clicks === 2}">)</span></div>

<div class="steps compact">
  <div><b>1</b>Empezamos en el centro. Cada intento es True o False.</div>
  <div v-click><b>2</b>st.lists agrupa los intentos en una lista. Puede estar vacía.</div>
  <div v-click><b>3</b>@given llama a la prueba muchas veces y le pasa una lista en cada llamada.</div>
</div>

<div v-after class="ok">Si recibe [True, False, True], ¿qué total esperamos?</div>

<!--
1 min. Lee la expresión desde el centro hacia fuera. Un decorador es una instrucción con arroba que se coloca sobre una función para cambiar cómo se ejecuta. Aquí @given se encarga de llamarla con datos generados.

Avanza dos veces. Primero se ilumina la estrategia de listas y luego el decorador. En tests/test_counter.py, la función recibe cada lista en el parámetro events. Pide el total para la lista visible. Son tres intentos, incluidos los rechazados. La regla que comprueba el total la escribimos nosotros con assert.
-->

---

<div class="kicker">Cómo leer las pruebas</div>

# ¿Qué estrategia elegirías?

<StrategyGuide />

<!--
1 min. Cambia de pestaña según las preguntas del grupo. Los valores mostrados son ilustraciones preparadas en Vue. En Importes, pregunta si los extremos 1 y 80 están incluidos. En Intentos, vuelve a leer la expresión de dentro hacia fuera.

En Pagos, st.uuids genera identificadores y st.dictionaries asocia cada clave con un importe. Los puntos suspensivos acortan identificadores distintos. En Estados, st.sampled_from elige entre opciones ya definidas. En Datos inválidos, la barra combina alternativas y st.floats permite comprobar el rechazo de importes de punto flotante. Ahora vamos a sustituir el límite fijo de 80 por el saldo de cada cuenta.
-->

---

<div class="kicker">Cómo leer las pruebas</div>

# ¿Y si un dato depende de otro?

<div class="source">tests/test_bank_transfer.py</div>

<<< @/lab/tests/test_bank_transfer.py#strategy {1-2|3-4|5-6}

<div class="prompt"><strong>@st.composite</strong> combina estrategias. <strong>draw</strong> obtiene un valor.</div>

<div v-after class="ok">Si el saldo es 80, el importe puede ir de 1 a 80 centavos.</div>

<!--
1 min. Señala la primera línea. @st.composite convierte la función en una fábrica de estrategias. Al usar transfers() en @given, la prueba recibe tres valores relacionados. Hypothesis proporciona la función draw. st.DrawFn solo describe su tipo.

Avanza para elegir primero el saldo de origen y después el saldo de destino. Avanza de nuevo. Ahora conocemos el saldo de origen y podemos pedir un importe que quepa en él. Este diseño evita generar transferencias imposibles para luego descartarlas. En la práctica comprobaremos cuánto dinero recibe el destino.
-->

---

<div class="kicker">Cómo leer las pruebas</div>

# ¿Descartamos el caso o falló la prueba?

Para comprobar un conflicto usamos el mismo identificador de pago con dos importes distintos.

<div class="steps api">
  <div><b>assume(first != other)</b>Si los importes coinciden, Hypothesis descarta este caso y busca otro.</div>
  <div v-click><b>assert processor.charged == first</b>Si cambió el cobro original, la prueba falla.</div>
</div>

<div v-after class="prompt">Si descartas casi todo, conviene cambiar la estrategia.</div>

<!--
1 min. Abre test_conflict_preserves_original en tests/test_idempotency.py. Cuando ambos importes son iguales estamos ante un reintento normal. assume indica que esa entrada no sirve para la propiedad de conflicto. Descartarla no cuenta como fallo.

Revela la segunda fila. assert pertenece a Python y comprueba el resultado. Si enviamos 30 y después 80 para el mismo pago, esperamos que se rechace el segundo y que el cobro siga en 30. pytest.raises comprueba la excepción. Descarta pocos casos con assume, porque un filtro muy restrictivo puede activar un aviso de Hypothesis.
-->

---

<div class="kicker">Cómo leer las pruebas</div>

# ¿Cómo probamos varias acciones seguidas?

**RuleBasedStateMachine** permite que Hypothesis elija una secuencia de acciones sobre el mismo objeto.

<div class="steps api sequence">
  <div><b>@initialize</b>Prepara el punto de partida. Creamos un pago.</div>
  <div v-click><b>@rule</b>Define una acción, como pedir un reembolso.</div>
  <div v-click><b>@precondition</b>Indica cuándo se puede elegir esa acción.</div>
  <div v-click><b>@invariant</b>Comprueba después de cada paso que lo devuelto no supere lo pagado.</div>
</div>

<!--
1 min. El estado es lo que el programa recuerda entre acciones. A veces el error depende del orden de las operaciones. En tests/test_refunds.py, RefundMachine conserva el mismo pago durante cada secuencia. A esto lo llamamos Stateful Testing.

Avanza por cada decorador. @initialize crea el pago al inicio de cada secuencia. @rule ofrece una acción y @precondition decide si está habilitada en el estado actual. @invariant se comprueba al terminar la inicialización y tras cada paso. La clase TestRefunds expone RefundMachine.TestCase a Pytest. Pregunta cómo elegirían el siguiente importe si parte del pago ya se devolvió.
-->

---

<div class="kicker">Cómo leer las pruebas</div>

# ¿Cuánto podemos devolver en este paso?

<div class="source">tests/test_refunds.py · RefundMachine</div>

<<< @/lab/tests/test_refunds.py#refund {1|2-3|4|5-6}

<div class="prompt"><strong>st.data()</strong> permite pedir datos durante la acción. Con <strong>data.draw(...)</strong> usamos el saldo disponible en ese momento.</div>

<!--
1 min. Primero comprueba que todavía haya saldo. La estrategia st.data() entrega un objeto que permite solicitar valores cuando ya estamos dentro de la acción. st.DataObject es la anotación de tipo de ese objeto.

Avanza hasta el importe. Si se pagaron 100 centavos y ya se devolvieron 40, la siguiente devolución válida estará entre 1 y 60. data.draw elige un valor dentro de ese rango. Al final se registra el recibo. Una regla aparte intenta superar el saldo para verificar el rechazo. Así evitamos que la precondición oculte los casos inválidos.
-->

---

<div class="kicker">Cómo leer las pruebas</div>

# ¿Cuántos casos se prueban?

En `tests/conftest.py` usamos **settings** para definir dos perfiles.

| Perfil | Ejemplos por prueba | Pasos por secuencia |
| --- | --- | --- |
| dev · local | 60 | 25 |
| ci · integración continua | 200 | 50 |

<div class="prompt">Son límites de exploración. Si aparece un fallo, Hypothesis puede dedicar más llamadas a simplificarlo.</div>

<!--
1 min. Señala register_profile para definir cada perfil y load_profile para activarlo. En este laboratorio se usa dev a menos que se seleccione ci mediante HYPOTHESIS_PROFILE. max_examples marca el presupuesto de ejemplos válidos y stateful_step_count limita los pasos de cada secuencia. El número de llamadas puede cambiar por descartes, reducción de fallos o agotamiento de entradas.

En CI, derandomize estabiliza la generación con el mismo código y entorno. deadline=None desactiva el límite de tiempo por ejemplo. Para empezar solo hace falta recordar que la estrategia describe los datos, @given los entrega y assert comprueba la regla. Pasemos al contador.
-->

---

<div class="kicker">1 de 5 / Contador de pagos &nbsp; · &nbsp; Simulación</div>

# ¿Cuántos intentos debería mostrar la app?

<CounterDemo />

<!--
2 min. Registra un éxito y un fallo. El total correcto es dos, porque contamos intentos de pago. Activa el error y registra otro fallo. Señala el desacuerdo entre el total y la suma de los dos contadores parciales.

Pregunta cómo detectaríamos este error sin mirar la pantalla. El número de acciones enviadas es una referencia independiente. El botón de diez acciones usa azar solo para la simulación. Reinicia para borrar el estado. Ahora traduciremos lo que hicimos en pantalla a una prueba de Python.
-->

---

<div class="kicker">1 de 5 / Contador de pagos</div>

# Del primer intento a cualquier secuencia

````md magic-move
<<< @/lab/tests/test_counter.py#example
<<< @/lab/tests/test_counter.py#property
````

<div v-if="$clicks === 0" class="prompt">Lee <strong>assert</strong> como «comprueba que». Después de un éxito, el total debe ser uno.</div>
<div v-else class="prompt"><strong>@given</strong> pide listas de éxitos (True) y fallos (False).</div>

<!--
2 min. Abre tests/test_counter.py. Empieza con el test de un éxito. TransactionCounter crea el contador, record_success registra un pago exitoso y assert comprueba que el total sea uno. Pregunta si esta prueba detectaría un fallo al contar pagos rechazados.

Avanza una vez. Pide al grupo leer @given de dentro hacia fuera. Cada True registra un éxito y cada False registra un fallo. ¿Qué valor tendrá events si hacemos dos intentos y solo el primero tiene éxito?

Lee la última línea despacio. len(events) es el número de intentos que enviamos. counter.total es lo que contó la app. Pytest ejecuta la prueba y Hypothesis se ocupa de variar la entrada. Veamos qué sucede cuando la secuencia incluye un rechazo.
-->

---

<div class="kicker">1 de 5 / Contador de pagos &nbsp; · &nbsp; Simulación</div>

# ¿Qué prueba descubre el error?

<TestComparisonDemo />

<!--
2 min. Las dos primeras pruebas comprueban únicamente éxitos. Pregunta qué ocurre si el programa se olvida de sumar al total cuando el pago falla. Pulsa Probar otra entrada tres veces. Primero aparece una secuencia vacía, luego un éxito y finalmente una secuencia con un fallo.

Una prueba manual que incluyera un rechazo también detectaría el defecto. La simulación muestra una secuencia preparada. Hypothesis puede explorar otros casos y en otro orden. El contador de la última fila muestra tres aunque hubo cuatro intentos. ¿Son necesarios los cuatro para reproducir el error?
-->

---

<div class="kicker">1 de 5 / Contador de pagos &nbsp; · &nbsp; Simulación</div>

# ¿Cuántos intentos hacen falta para fallar?

<ShrinkingDemo />

<!--
2 min. Llamamos shrinking al proceso de simplificar una entrada que falla. Pulsa Reducir. Desaparecen los últimos dos éxitos y el contador sigue equivocado. Pulsa otra vez. Al retirar el fallo, la cuenta sale bien, así que esa opción no sirve para explicar el defecto.

En el último paso se vuelve a la pareja anterior y se quita el éxito. Un solo fallo basta para mostrar el problema. Hypothesis puede seguir otros pasos y no promete el mínimo global. Ahora comprobaremos en Python que un fallo solitario reproduce el error.
-->

---

<div class="kicker">1 de 5 / Contador de pagos</div>

# Cómo leer el fallo real

<div class="source">README · Ejercicio 1 · Omitir el incremento en record_failure</div>

```bash
docker compose run --rm lab pytest tests/test_counter.py -k total_matches -q
```

<div class="result" v-click>events = [False]<br>assert 0 == 1</div>

<div class="prompt" v-after>Con el error activado, hubo <strong>un intento fallido</strong>. La app contó <strong>cero</strong>. Ya sabemos qué operación revisar.</div>

<!--
3 min. Ejecuta el comando desde la raíz. El código original pasa. Abre src/counter.py y quita temporalmente self.total += 1 solo dentro de record_failure. Deja intacta la línea que incrementa failed. Guarda y repite el comando.

Revela el extracto del informe. Busca Failing test case. False representa un pago fallido. La primera cifra del assert pertenece al contador y la segunda a la longitud de la lista. Se esperaba uno y se obtuvo cero. La entrada que acabamos de leer es el contraejemplo.

Restaura el incremento y repite el comando para confirmar que vuelve a pasar. El ejercicio 1 del README reúne los pasos. A continuación vamos a aplicar la misma idea a una transferencia. Lo que contaremos ahora son centavos.
-->

---

<div class="kicker">2 de 5 / Transferencias</div>

# Ana le envía 100 centavos a Luis

La transferencia no tiene comisión. ¿Cuánto dinero debe quedar entre los dos?

<div class="ledger">
  <div><small>Ana · Cuenta A</small><b>800 ¢</b></div><i>+</i>
  <div><small>Luis · Cuenta B</small><b>200 ¢</b></div><i>=</i>
  <div><small>Antes</small><b>1000 ¢</b></div>
</div>

<div class="ledger" v-click>
  <div><small>Ana · Cuenta A</small><b>700 ¢</b></div><i>+</i>
  <div><small>Luis · Cuenta B</small><b>300 ¢</b></div><i>=</i>
  <div><small>Después</small><b>1000 ¢</b></div>
</div>

<div v-after class="ok">La suma de ambos saldos debe mantenerse.</div>

<!--
1,5 min. Pide calcular en voz alta el saldo de cada persona después de enviar cien centavos. Revela la segunda fila y compara las dos sumas. Una cuenta pierde exactamente lo que recibe la otra.

Cambia mentalmente el importe a un centavo. ¿Sigue valiendo la misma regla? Sí, mientras la transferencia sea válida y sin comisiones. Explica que la condición «sin comisiones» forma parte de la propiedad. Vamos a intentar romperla.
-->

---

<div class="kicker">2 de 5 / Transferencias &nbsp; · &nbsp; Simulación</div>

# ¿Dónde quedó el centavo que falta?

<BankTransferDemo />

<!--
2 min. Transfiere cien centavos. Comprueba que los saldos coincidan con los que acabamos de calcular. Ahora elige novecientos. No hay suficientes fondos en A y ambas cuentas deben quedar intactas. Se trata de otra propiedad, que podemos comprobar comparando los dos saldos antes y después del rechazo.

Baja el importe a cien y activa el error. Vuelve a transferir. El total cae a 999. Pregunta si bastaría con verificar la suma en una app que olvidara por completo hacer la transferencia. La suma seguiría correcta. Necesitamos una comprobación adicional.
-->

---

<div class="kicker">2 de 5 / Transferencias</div>

# ¿Y si el dinero nunca se movió?

<div class="source">tests/test_bank_transfer.py · transferencias sin comisión</div>

<<< @/lab/tests/test_bank_transfer.py#conservation {1-5|6|7|8}

<div class="prompt">Luis debe recibir <strong>exactamente lo que envió Ana</strong>.</div>

<!--
2,5 min. Abre tests/test_bank_transfer.py. La estrategia transfers elige el saldo de Ana, el de Luis y un importe permitido por el saldo de Ana. Presenta source como origen, target como destino y amount como importe.

Avanza por las tres comprobaciones. La suma de los saldos se conserva. Al restar el saldo inicial de Luis de su nuevo saldo, obtenemos el importe enviado. Finalmente, ningún saldo puede ser negativo. Una función que no hace nada fallaría en la segunda comprobación.

Ejecuta docker compose run --rm lab pytest tests/test_bank_transfer.py -v. Señala también la prueba de fondos insuficientes. Ahora imagina que la red repite una orden que ya procesamos.
-->

---

<div class="kicker">3 de 5 / Cobros repetidos</div>

# El cliente pagó y se cortó la conexión

<div class="lesson">La tienda ya cobró <strong>300 centavos</strong>. La confirmación se perdió y la app vuelve a enviar la misma orden.</div>

<div class="process"><strong>Un pago</strong><i>→</i>Dos envíos<i>→</i><strong>¿Cuántos cobros?</strong></div>

<div class="prompt" v-click>Un solo cobro. El identificador del pago sigue siendo el mismo.</div>

<!--
1,5 min. Pregunta si dos mensajes significan necesariamente dos compras. En este caso se perdió la confirmación y se repitió una orden existente. La referencia del pago se conserva entre envíos.

Distingue los intentos de comunicación del dinero cobrado. En el contador queríamos contar cada intento. En el cobro queremos registrar cada compra una sola vez. Antes de escribir la regla es importante aclarar qué representa cada número.
-->

---

<div class="kicker">3 de 5 / Cobros repetidos &nbsp; · &nbsp; Simulación</div>

# Reenviar la orden sin cobrar otra vez

<IdempotencyDemo />

<!--
2 min. Señala el identificador pay_042 y pide que predigan cuánto se cobrará si lo reenviamos dos veces. Pulsa Reenviar evento dos veces. Con control hay un solo cargo de 300 centavos. Sin control hay tres cargos por 900 centavos en total. Los 600 extra muestran el error.

Esta propiedad se llama idempotencia. Volver a procesar el mismo pago deja el mismo importe cobrado. Hypothesis puede cambiar identificadores, importes y número de reintentos. Para ver la prueba ejecuta docker compose run --rm lab pytest tests/test_idempotency.py -k replaying -q. El ejemplo en memoria enseña la regla en una instancia. Una app real debe coordinar el registro y el cobro entre procesos.
-->

---

<div class="kicker">4 de 5 / Reembolsos</div>

# ¿Cuánto podemos devolver todavía?

Una compra costó 100 centavos. Ya devolvimos 40 y el cliente pide otros 70.

<div class="ledger">
  <div><small>Pago original</small><b>100 ¢</b></div><i>−</i>
  <div><small>Ya devuelto</small><b>40 ¢</b></div><i>=</i>
  <div><small>Disponible</small><b>60 ¢</b></div>
</div>

<div class="prompt" v-click>Debemos rechazar los 70. Después del rechazo deben seguir disponibles <strong>60 centavos</strong>.</div>

<!--
1,5 min. Pide una decisión antes de avanzar. Setenta parece una cantidad válida si solo miramos el precio original. Hay que recordar que ya se devolvieron cuarenta. La app conserva esa información entre solicitudes. A esa información la llamamos estado.

Revela la respuesta. La regla para cualquier secuencia es que la suma de las devoluciones aceptadas nunca puede superar el pago original. Si se rechaza una solicitud, el saldo disponible debe seguir igual. Veamos las dos comprobaciones en pantalla.
-->

---

<div class="kicker">4 de 5 / Reembolsos &nbsp; · &nbsp; Simulación</div>

# ¿Qué saldo queda después del rechazo?

<RefundDemo />

<!--
2 min. Pulsa Devolver 40 y después Devolver 70. Pide comprobar que solo se ha registrado la primera devolución. Pulsa Devolver 60 para terminar. El disponible debe quedar en cero. Prueba otro reembolso y verifica que el total se mantiene.

Una regla que debe mantenerse después de cada paso se llama invariante. En tests/test_refunds.py Hypothesis genera pagos y secuencias de devoluciones. Tras cada paso se comparan los recibos aceptados con el importe disponible. Ejecuta docker compose run --rm lab pytest tests/test_refunds.py -v. En el siguiente caso también importa el orden de las acciones.
-->

---

<div class="kicker">5 de 5 / Estado de un depósito</div>

# ¿Puede un depósito saltarse un paso?

En nuestra app, el depósito tiene que pasar por procesamiento antes de terminar.

<div class="process"><strong>Pendiente</strong><i>→</i>En proceso<i>→</i><strong>Éxito o fallo</strong></div>

<div class="prompt">Si llega un mensaje de éxito cuando aún está pendiente, ¿qué debería hacer la app?</div>

<div v-click class="ok">Rechazar el cambio y mantener el depósito pendiente.</div>

<!--
1,5 min. Subraya que estamos describiendo el contrato concreto de la app. Explica qué significa cada estado. Pendiente indica que recibimos la solicitud. En proceso indica que empezamos a tratarla. Una vez que termina, queda registrada como exitosa o fallida.

Pregunta qué harían con un mensaje tardío que intenta cambiar un depósito ya terminado. Aquí también se rechaza. Vamos a recorrer el diagrama para ver cómo el mismo mensaje puede admitirse o rechazarse según el paso anterior.
-->

---

<div class="kicker">5 de 5 / Estado de un depósito &nbsp; · &nbsp; Simulación</div>

# Probemos distintos órdenes de llegada

<StateMachineDemo />

<!--
2 min. Pulsa Completar antes de Procesar. El aviso indica una transición inválida y seguimos en PENDING. Ahora pulsa Procesar y Completar. Esta segunda vez sí es válido porque pasamos por PROCESSING. Intenta Fallar. SUCCESSFUL es definitivo. Reinicia y prueba el camino Procesar y Fallar.

Stateful Testing significa probar secuencias de acciones y revisar el estado después de cada paso. Hypothesis puede cambiar el orden de las acciones y simplificar una secuencia que revele un problema. El navegador solo ilustra las transiciones. Ejecuta docker compose run --rm lab pytest tests/test_state_machine.py -v para probarlas en Python.
-->

---

<SearchSpace />
<div class="hero">
  <div class="kicker">Repaso y preguntas</div>
  <h1 class="summary-title">¿Qué regla probarías<br>en tu aplicación?</h1>
  <div class="summary">Tú defines <strong>qué debe cumplirse</strong> y qué datos puede usar la prueba.</div>
  <div class="summary">Hypothesis prueba muchas entradas. Si alguna falla, busca <strong>un caso sencillo</strong> que explique el problema.</div>
</div>

<!--
2 min. Pide a cinco personas completar la frase «Siempre que… debería…». Las respuestas pueden ser contar cada intento, conservar el dinero de una transferencia, cobrar una sola vez por pago, devolver como máximo lo pagado y respetar los pasos de un depósito.

Vuelve al punto rojo. Un solo intento fallido bastó para descubrir que el contador mostraba cero. Recuérdales que los casos concretos siguen siendo útiles para documentar lo que ya sabemos. La propiedad nos permite explorar variantes. Invita al grupo a elegir una de estas reglas para probarla en su equipo y abre el espacio de preguntas.
-->
