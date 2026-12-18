# Cestia · «No vemos a nuestros clientes»

🇬🇧 [English version](README.md)

Es lunes por la mañana. Acabas de entrar como **ingeniero/a de datos** en **Cestia**, un supermercado online (apps de iOS y Android y web). La semana pasada bajaron los pedidos. Dirección te recibe con una frase:

> «No sé qué hacen los clientes en la app. Veo los pedidos, pero no veo a los que no compran. Quiero ver el recorrido completo, hoy.»

La tienda no tiene **ninguna observabilidad**: ni eventos, ni métricas, y los errores se pierden. Hoy vas a conectarla a un servicio de observabilidad de verdad, a usar esos datos para descubrir **por qué se van los clientes**, a arreglar la causa y a demostrar que el arreglo funciona.

⏱ **Duración:** 80–100 min · 👤 individual o en parejas · 🐍 Python

> El enunciado completo está en inglés en el [README](README.md) (inglés técnico simplificado). Esta guía resume cada reto en castellano.

---

## 0 · Arranque y sorteo (10 min)

1. **Use this template → Create a new repository** (privado), o haz un fork.
2. En tu copia, **Code → Codespaces → Create codespace**. Espera 1-2 min.
3. En la terminal, ejecuta `make draw`. El sorteo te asigna **un servicio de observabilidad**. Depende de tu usuario de GitHub: si lo repites, sale el mismo. Tus compañeros tendrán otros, y al final los compararéis. Fuera de Codespaces: `make draw USER=tu-login`. En pareja, usad el login de uno.
4. Crea una cuenta en el **plan gratuito** del servicio (no hace falta tarjeta). Si te deja elegir región, elige **EU**.

| Servicio | Tipo | Desde Python | Alertas gratis |
|---|---|---|---|
| [PostHog](https://posthog.com) | analítica de producto | paquete `posthog` | ✅ |
| [Umami](https://umami.is) | analítica web (open source) | API HTTP, con `requests` | ❌ |
| [Mixpanel](https://mixpanel.com) | analítica de producto | paquete `mixpanel` | ❌ |
| [Amplitude](https://amplitude.com) | analítica de producto | paquete `amplitude-analytics` | ✅ |
| [Better Stack](https://betterstack.com/telemetry) | logs | paquete `logtail-python` | ❌ |
| [Axiom](https://axiom.co) | logs y eventos | paquete `axiom-py` | ✅ |
| [Honeycomb](https://www.honeycomb.io) | eventos y trazas | API HTTP, con `requests` | ✅ |

Trabajas en `shop/` (la tienda). No toques `company/` (clientes, pasarela de pago, sorteo) ni `tests/`. `make check` pasa todos los tests; `make challenge N=2`, solo los del reto 2. **Los tests te dicen cuándo has terminado.** No se conectan a tu servicio (usan una grabadora en su lugar): por eso algunos retos piden una **captura** en `evidence/`.

---

## Reto 1 · Conecta la tienda a tu servicio (20 min)

Implementa `track`, `capture_error` y `flush` en `shop/observability.py` con la librería o API de tu servicio, y pon su nombre en `SERVICE`. Añade la librería a `requirements.txt`. La clave va en `.env` (copia `.env.example`), **nunca en el código**. Ejecuta `make ping`, busca el evento y el error de prueba en tu servicio y haz la captura `evidence/1-ping.png`.

Ojo: un test corta la red y llama a `track`. Si tu servicio se cae, el cliente tiene que poder comprar igual.

## Reto 2 · El plan de medición (20 min)

Lee `TRACKING_PLAN.md` y añade los eventos en `shop/store.py`, con esos nombres y propiedades (`app_opened` ya está hecho, de ejemplo). Antes de enviar un valor, piensa: ¿es un dato personal? ¿se puede pasar a JSON?

## Reto 3 · Un día de clientes (15 min)

`make traffic` simula 200 clientes. Monta en tu servicio un **panel** con el embudo (abren la app → ven producto → añaden → empiezan el pago → pagan) y averigua qué método de pago falla más y por qué. Respuestas en `answers.json`; captura en `evidence/3-dashboard.png`.

## Reto 4 · Los errores que nadie ve (15 min)

Hay clientes que meten un cupón, la tienda les dice «no válido» y se van. ¿Es decisión suya o es un error? En `apply_coupon` hay un `except` que se traga la excepción. Envíala con `capture_error` (el cliente sigue viendo «no válido») y repite `make traffic`. Encuentra el **tipo** de excepción y el **dispositivo** afectado; respuestas en `answers.json` y captura en `evidence/4-error.png`.

## Reto 5 · Arréglalo y demuéstralo (15 min)

Arregla `apply_coupon`: los cupones de ese dispositivo deben funcionar, y un cupón que no existe **no es un error** (se envía `coupon_rejected`, pero no un error). Repite `make traffic` y haz una captura comparando **antes y después**: `evidence/5-after.png`.

---

## Reto 6 · Una alerta para el día malo (15 min)

Nadie mira el panel a las 3 de la mañana: una alerta vigila los datos por ti y avisa a una persona cuando algo va mal.

⚠️ **No todos los servicios tienen alertas en el plan gratuito.** `make draw` te dice si el tuyo las tiene.

**Si tu servicio las tiene gratis:** crea una alerta que avise cuando **fallen demasiados pagos** (tú eliges condición, umbral y ventana de tiempo). Con `make traffic` (un día normal) **no** debe saltar. Con `make incident` (Bizum se cae y fallan todos sus pagos) sí. Haz la captura de la alerta recibida, `evidence/6-alert.png`, y rellena `ALERTS.md` con `Status: done`.

**Si tu servicio no las tiene gratis:** investiga en su documentación y precios cuál es el plan más barato con alertas y cómo se haría esta alerta en él, y escríbelo en `ALERTS.md`. Después, dos opciones:

- Omitirla: `Status: skipped`.
- Hacer antes el reto extra: tu segundo servicio siempre tiene alertas gratis. Vuelve después, haz los pasos de arriba con él y pon `Status: done with my second service`.

Tests: `make challenge N=6`. Pista: un día normal también fallan pagos; si la alerta salta todos los días, el equipo deja de leerla. ¿Es mejor un número de fallos o una proporción (fallos / pagos)? ¿Por qué?

---

## Reto extra · Cambio de proveedor (30 min)

Es viernes y Dirección escribe: «Legal y Finanzas han decidido que el mes que viene cambiamos de servicio de observabilidad. Y el año que viene a lo mejor otra vez. No quiero reescribir la tienda cada vez».

`make draw-second` te asigna un **segundo servicio**, distinto del primero y siempre con alertas gratis (reto 6). Crea la cuenta (plan gratuito, región EU) y rediseña con orientación a objetos:

1. **La abstracción:** clase abstracta `Observability` (`ABC` + `@abstractmethod`) con `track`, `capture_error` y `flush`.
2. **Un adaptador por servicio:** una subclase para cada uno, con el atributo de clase `service` (p. ej. `service = "PostHog"`). Todo el código de un servicio vive en su subclase.
3. **La factoría:** `create(service=None) -> Observability`. Sin argumento lee `OBSERVABILITY_SERVICE`; si no existe, usa `SERVICE`. Si el servicio no existe, lanza una excepción.
4. **La tienda recibe el objeto:** `Shop(provider=None, observability=None)`, lo guarda en `self.observability` y le manda todo. Sin argumento usa `create()`. La tienda no debe saber qué servicio usa.

Al terminar, cambiar de proveedor es **una línea en `.env`**: `OBSERVABILITY_SERVICE=<tu segundo servicio>`. Repite `make ping` y `make traffic` y haz la captura `evidence/7-second.png`. Tests: `make challenge N=7`.

Para el cierre: ¿qué ficheros cambiaste para añadir el segundo servicio y cuáles no? Los tests le pasan a la tienda una grabadora que no hereda de `Observability`: ¿por qué funciona? Durante una migración se suele enviar a los dos servicios a la vez unas semanas: ¿cómo lo harías con tu diseño sin tocar la tienda?

Si te pierdes, el [README](README.md#extra-challenge--change-of-provider-30-min) tiene dos pistas: el diagrama del diseño (inversión de dependencias, adaptador, abierto/cerrado) y un ejemplo completo con un servicio de prueba que escribe en la terminal (`ConsoleObservability`), que puedes usar de modelo.

---

## Cierre (10 min, en grupo)

1. ¿Qué problema se ve con los eventos y no con la tabla de pedidos?

[Los pedidos solo muestran a los 56 clientes que compraron. Con los eventos ves a los otros 144: dónde se fueron y por qué. Con eso encontraste dos problemas que la tabla de pedidos no enseña:

Bizum falla en el 43 % de los pagos por timeout.
Los cupones de Android daban KeyError porque el teclado escribe en minúsculas, y 11 clientes con un cupón válido vieron "no válido". Ese error ni siquiera se registraba, porque el except se lo tragaba.]

2. Compara tu servicio con el de alguien que tenga otro tipo (analítica de producto, logs, eventos). ¿Qué fue fácil? ¿Qué fue difícil? ¿Cuál recomendarías a Cestia y por qué?

[Fácil: no hace falta librería, basta un requests.post con un JSON. Cualquier campo que envías aparece como columna y puedes filtrar y agrupar sin configurar nada. Las alertas son gratis.
Difícil: no tiene embudos ya hechos como las herramientas de analítica de producto (PostHog, Mixpanel, Amplitude); lo montaste a mano con COUNT_DISTINCT. Tampoco tiene un apartado especial para errores: son un evento más. Además, es una herramienta pensada para ingenieros.
Recomendación para Cestia: para Dirección, que quiere ver el recorrido del cliente, encaja mejor una de analítica de producto. Para el equipo técnico, que necesita errores y alertas, Honeycomb va muy bien.]


3. ¿Qué datos envías a otra empresa? ¿En qué país se guardan? ¿Necesitan los clientes dar su consentimiento?

[ Envías: el id del cliente, su dispositivo, la versión de la app, qué productos mira y compra, importes, método de pago, códigos de cupón y mensajes de error. No envías nombre, email ni tarjeta.
País: tu cuenta está en la región de EE. UU., no en la de la UE. Eso es una transferencia internacional de datos.
Consentimiento: el id u0042 sigue siendo un dato personal según el RGPD, porque Cestia puede saber quién es. Para la analítica de comportamiento normalmente hace falta el consentimiento del cliente. Los errores técnicos suelen justificarse como interés legítimo. Además, Cestia necesitaría un contrato de tratamiento de datos con Honeycomb y, mejor, usar la región de la UE.]

4. ¿Qué pasa si tu servicio se cae? ¿Y si envías un millón de eventos al día?
[Si Honeycomb se cae: la tienda sigue vendiendo, gracias al try/except y al timeout (lo comprueba el test que corta la red). Pero esos eventos se pierden, y cada uno puede retrasar al cliente hasta 2 segundos, porque el envío es al momento.
Con un millón de eventos al día: enviar uno a uno, a unos 0,3 segundos cada uno, no escala: tu make traffic ya tardaba 4-5 minutos con 1000. Habría que enviarlos en grupos y en segundo plano, y ahí flush sí tendría trabajo. Además, costaría dinero: un millón al día son unos 30 millones al mes, y creo que el plan gratuito de Honeycomb se queda en 20 millones (compruébalo en su página de precios). Una salida sería enviar solo una muestra de los eventos (sampling).]