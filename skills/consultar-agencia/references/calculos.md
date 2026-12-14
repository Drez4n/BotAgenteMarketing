# Cálculos de agencia

Ejemplos ficticios. Elige la misma moneda, periodo y cohorte. Las tasas se introducen entre 0 y 100. No dividas por cero. Si faltan datos, pide los necesarios o presenta una hipótesis explícita.

### K01 · Margen de entrega

¿Qué porcentaje queda del ingreso propio tras prestar el servicio?

A = Facturación sin impuestos (12000 €), B = Gasto repercutido (7000 €), C = Coste directo (3000 €).

`100*(A-B-C)/(A-B)` → **40 %**. Incluye trabajo directo. El margen aún debe cubrir estructura. Si sale negativo, revisa horas y alcance.

### K02 · Tarifa efectiva

¿Cuánto ingreso genera una hora de trabajo real?

A = Ingreso propio (5000 €), B = Horas totales (125 h).

`A/B` → **40 €/h**. Incluye revisiones y coordinación. Contrasta el resultado con el coste horario completo.

### K03 · Precio mínimo

¿Qué honorarios cubren el coste y el margen elegido?

A = Coste directo (3000 €), B = Margen objetivo (40 %).

`A/(1-B/100)` → **5000 €**. El margen se calcula sobre precio. Añade gastos repercutidos e impuestos por separado.

### K04 · Punto de equilibrio

¿Cuántas ventas cubren los costes de este periodo?

A = Costes fijos (8000 €), B = Precio unitario (1200 €), C = Coste variable unitario (400 €).

`REDONDEAR HACIA ARRIBA(A/(B-C))` → **10 ventas**. Si el precio no supera el coste variable no existe una solución de volumen con margen positivo. Comprueba capacidad.

### K05 · Saldo de caja

¿Qué saldo habrá al vencer los pagos?

A = Caja inicial (4000 €), B = Cobros antes del vencimiento (0 €), C = Pagos comprometidos (6000 €).

`A+B-C` → **-2000 €**. Cuenta cobros en fecha, excluye facturas pendientes. Si el saldo es negativo, revisa vencimientos antes de invertir.

### K06 · Coste de adquisición

¿Cuánto cuesta conseguir un cliente nuevo?

A = Marketing (2000 €), B = Ventas (900 €), C = Otros costes sin duplicar (100 €), D = Clientes nuevos (15 ud).

`(A+B+C)/D` → **200 €/cliente**. Usa una cohorte madura e incluye trabajo comercial. No mezcles renovaciones con altas.

### K07 · Valor de vida observado

¿Cuánta contribución acumuló cada cliente hasta el corte?

A = Ingreso acumulado neto (30000 €), B = Coste variable acumulado (12000 €), C = Clientes iniciales (30 ud).

`(A-B)/C` → **600 €/cliente**. Incluye bajas en el denominador. Es un LTV de contribución observado hasta esa fecha, sin CAC. Si quedan clientes activos, el horizonte es parcial.

### K08 · ROAS atribuido

¿Cuántos euros atribuidos corresponden a cada euro en medios?

A = Ventas atribuidas netas (7200 €), B = Inversión publicitaria (1200 €).

`A/B` → **6 ×**. No mide causalidad. Deduplica pedidos y contrasta margen y devoluciones.

### K09 · ROI incremental

¿Qué retorno neto produce la inversión adicional?

A = Ingresos adicionales (6000 €), B = Costes variables adicionales (3000 €), C = Inversión total adicional (2000 €).

`100*(A-B-C)/C` → **50 %**. Estima ingresos contra un escenario comparable. No vuelvas a incluir la inversión en los costes variables.

### K10 · Presupuesto para una meta

¿Cuánta inversión publicitaria sugiere el embudo actual?

A = Clientes objetivo (10 ud), B = Contactos válidos (50 %), C = Cierre de válidos (20 %), D = Coste publicitario por contacto (12 €).

`REDONDEAR HACIA ARRIBA(A*10000/(B*C))*D` → **1200 €**. Redondea contactos necesarios hacia arriba. Recalcula con tasas peores y limita el riesgo al presupuesto autorizado.

### K11 · Ocupación comprometida

¿Cabe el trabajo prometido en el equipo?

A = Horas contratadas con clientes (360 h), B = Horas disponibles netas (320 h).

`100*A/B` → **112.5 %**. Descarta vacaciones y tiempo interno del denominador. Por encima del 100 % falta capacidad.

### K12 · Ahorro de IA

¿Cuánto tiempo recuperamos después de revisar?

A = Casos al mes (120 ud), B = Minutos manuales por caso (10 min), C = Preparación asistida (4 min), D = Revisión y corrección (3 min), E = Mantenimiento mensual (1 h).

`A*(B-C-D)/60-E` → **5 h**. Usa tareas comparables. Controla calidad y privacidad antes de aumentar volumen. Tiempo liberado no equivale a ahorro de caja.

### K13 · Retención neta de ingresos

¿Cómo evolucionó la facturación de la cartera inicial?

A = Recurrente inicial (10000 €), B = Ampliaciones (300 €), C = Reducciones (400 €), D = Bajas (900 €).

`100*(A+B-C-D)/A` → **90 %**. Excluye altas y servicios únicos. Utiliza la misma moneda y el mismo grupo de clientes.

### K14 · Cartera ponderada

¿Qué importe cabe esperar de las oportunidades abiertas?

A = Importe de diagnóstico (8000 €), B = Probabilidad de diagnóstico (25 %), C = Importe de propuesta (6000 €), D = Probabilidad de propuesta (50 %).

`(A*B+C*D)/100` → **5000 €**. Usa etapas excluyentes y probabilidades históricas de cierre dentro del periodo. No es dinero disponible.

### K15 · Facturación por citas

¿Qué facturación total proyecta el embudo de citas?

A = Contactos (200 ud), B = Reserva (40 %), C = Asistencia (75 %), D = Cierre entre asistentes (25 %), E = Importe medio (500 €).

`A*B*C*D*E/1000000` → **7500 €**. Todas las tasas son condicionales. Revisa si hay espacio para las reservas y si el cobro coincide con el cierre.
