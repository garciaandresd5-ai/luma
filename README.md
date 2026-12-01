# LUMA se va, ¿ahora qué hacemos?

Investigación y borradores sobre la salida de LUMA Energy de la red eléctrica de Puerto Rico (fallo del Tribunal Supremo, 2026 TSPR 118, 25 de noviembre de 2026) y recomendaciones de política pública.

## Estado al 30 de noviembre de 2026

**Documento principal de trabajo:** `reports/Esquema LUMA se va ahora qué hacemos v2.md`. Es el esquema con fuentes, y en él cada afirmación lleva su enlace.

**Informe completo:**
- `reports/LUMA se va ahora qué hacemos.md`, versión en español con el título y el tema actuales.
- `reports/LUMA se va ahora qué en español.md`, traducción con el título original.
- `reports/LUMA se va ahora qué.md`, en inglés.
- Nota: estos informes son anteriores a la verificación. Las correcciones están en `research_notes/Fideicomiso eléctrico y verificación/fact_check.md` y ya se aplicaron en el esquema v2. La cita de la disidente sí se corrigió en los tres informes.

**Auditoría de afirmaciones:** `audit/claims.csv` tiene una fila por cada afirmación publicada, con su fuente, su estado y lo que hay que corregir. `python3 audit/check.py` falla si un número o un enlace de un texto auditado no tiene fila, y GitHub lo corre en cada push. `--strict` es la vara para publicar. Instrucciones en `audit/README.md`.

**Modelo de costos del fideicomiso:** `reports/Public trust cost model.md`, generado por `model/trust_cost_model.py`. Cada insumo tiene su fila en el registro de auditoría.

**Artículo de opinión:** `oped/LUMA se va ahora qué hacemos (Substack).md` y su versión HTML se reescribieron el 1 de diciembre de 2026 alrededor del fideicomiso: nace en el plan de ajuste de la AEE, contrata un operador con un contrato más estrecho y más corto que el de LUMA, tiene un operador público de reserva, una junta con asientos elegidos por los clientes y uno para los trabajadores, y deja las microrredes a cooperativas y municipios. Lo vende por gobernanza y por el dinero federal, no por la factura. El fideicomiso es una corporación pública, no una organización privada sin fines de lucro, y su traspaso toma efecto solo con la aprobación escrita de FEMA y COR3 (ver `research_notes/Fondos de FEMA y el traspaso/fema_transfer.md`). El fideicomiso usa la figura del fondo público en fideicomiso (Leyes 173 de 1999 y 271 de 2002), con los dientes de la Ley 219 de 2012 y lo esencial amarrado en el plan de ajuste y los bonos (ver `research_notes/Fideicomiso público/what_a_public_trust_is.md`). Queda abierta la guía principal de FEMA para María. Se reescribió el mismo día para el público general, con voz de economista que razona por incentivos y sin números de leyes en el texto; las fuentes siguen en los enlaces y en el registro. Sus afirmaciones son OPED-01 a OPED-55, y `--strict` pasa.

**Corrección pendiente en los informes viejos:** la afirmación de que la jueza Swain advirtió que los términos de la Junta vencen en septiembre de 2027 no aparece en las fuentes que pudimos abrir (fila TIII-36). Se quitó de la nota de quiebra, pero sigue en `reports/LUMA se va ahora qué.md`, en sus dos versiones en español y en el esquema v2.

**Comparación con el CNE:** `reports/Comparison with CNE.md`.

**Otros archivos:**
- `reports/Esquema LUMA se va ahora qué hacemos.md` es el primer esquema, sin verificar.
- `reports/ledger.py` es el registro de cifras en dólares con fuentes. Úsalo con `python3 reports/ledger.py --metrics`.

## Notas de investigación

**Primera ronda** (`research_notes/LUMA se va ahora qué/`):
- `luma_exit_status.md` cubre el fallo y la transición.
- `performance_and_federal_funds.md` cubre la confiabilidad, los costos y FEMA.
- `debt_and_rates.md` cubre el Título III, las tarifas y las pensiones.
- `generation_solar_storage.md` cubre la generación, las placas solares, las baterías y el gas.
- `governance_models.md` cubre LIPA, Jamaica, Kauai, Guam y la regulación por desempeño.

**Segunda ronda** (`research_notes/Fideicomiso eléctrico y verificación/`):
- `fact_check.md` verifica 39 afirmaciones contra fuentes primarias.
- `literature_verification.md` verifica 22 lecturas y dice cuáles son gratis y cuáles de pago.
- `independent_public_models.md` cubre la Fed, *Trump v. Slaughter* y *Trump v. Cook*, TVA, Welsh Water, SMUD y Nebraska.
- `prepa_independence_history.md` cuenta cómo la AEE perdió su independencia.
- `supreme_court_opinion.md` es la lectura completa de 2026 TSPR 118, con citas exactas.
- `pr100_lipa_queremossol.md` cubre el informe final de PR100 con cifras en dólares, los informes de la comisión de LIPA (sin abrir; se usaron fuentes secundarias) y Queremos Sol (el sitio vivo es queremossolpr.org).

**Quiebra de la AEE** (`research_notes/Quiebra de la AEE y el fideicomiso/`):
- `title_iii_and_the_trust.md` explica cómo el Título III limita el fideicomiso, lee PROMESA, la Ley 83, el Trust Agreement de 1974 y dos opiniones del Primer Circuito, calcula cuánto le sumaría a la factura cada acuerdo con los bonistas y propone crear el fideicomiso dentro del plan de ajuste. Al 1 de diciembre de 2026. Sus 40 afirmaciones están en `audit/claims.csv` como TIII-01 a TIII-40.

**Modelos de gobernanza** (`research_notes/Modelos de gobernanza/governance_frameworks.md`): compara diez marcos de propiedad y gobierno de la red (vuelta a la AEE, operador privado, venta a una empresa privada, autoridad pública, junta electa, municipios, cooperativas, fideicomiso sin fines de lucro, autoridad federal e híbridos) contra la quiebra, la Junta, los fondos federales, la política, las tarifas, la confiabilidad y el plazo. Recomienda un híbrido: fideicomiso como dueño, operador contratado, operador público de reserva, junta mixta electa y cooperativas en el borde. Filas GOV en el registro.

## Decisiones tomadas

- El argumento central es un Fideicomiso Eléctrico: público, sin fines de lucro y fuera del Gobierno, "como una Reserva Federal para la red".
- El estilo es directo, sin rayas ni guiones en la prosa, con titulares en mayúscula solo al inicio, números del uno al nueve en letras y el símbolo %.

## Pendiente

- El usuario va a leer de Tucker, *Unelected Power*:
  - el apéndice, págs. 569 a 572;
  - los caps. 5, 6, 14 y 13.

  Esto es para confirmar los principios del Argumento 3.
- La pregunta para un abogado constitucionalista: ¿puede una supermayoría en una ley ordinaria obligar a una Legislatura futura? Hay que considerar:
  - la ruta de los convenios de bonos, la cláusula de contratos;
  - la enmienda constitucional bajo el Art. VII;
  - PROMESA.

  El fallo muestra que la supermayoría de los miembros de interés público se quitó en 2017 y se restituyó en 2018 por ley ordinaria. La nota 20 de la disidente de Colón Pérez trata la selección de directores a partir de listas legislativas.
- Integrar al esquema y al informe los hallazgos del fallo:
  - "la declaración de nulidad no es un evento de terminación";
  - la cita corregida de la disidente;
  - la cita oficial, 2026 TSPR 118.
- Pregunta para un abogado de quiebras: ¿qué dicen las cláusulas del Trust Agreement de 1974 sobre vender o traspasar el sistema, y puede el plan de ajuste nombrar al fideicomiso dueño de la red libre del gravamen?
- La lista de búsquedas para la biblioteca de BC está en el chat. La versión resumida está en "Lo que te toca buscar a ti" del esquema v2.
