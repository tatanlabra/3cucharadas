---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Extender mi tesis en 3 cucharadas (parte IV): matrícula superior después de la escuela de origen"
subtitle: "A dos años del egreso esperado —el estándar empírico— el acceso a educación superior tras perder el liceo es levemente menor, pero la diferencia no se distingue de cero."
date: 2026-11-04 10:00:00 -0300
categories: [datos, educacion, politica-publica]
tags: [educacion, cierre-escolar, educacion-superior, sies, datos-administrativos, politica-publica]
description: "Matrícula superior, destinos, persistencia y titulación tras pérdida de oferta escolar en Chile (2009–2026): ventanas de uno y dos años, contraste intra-liceo y límites de soporte."
excerpt: "Comparo generaciones de liceos con pérdida de oferta y controles hasta 2026. Distingo el estándar de dos años, la alerta de un año, los destinos y los límites de soporte muestral."
author: clabra
lang: es
ref: cierre-escolar-educacion-superior-causal-ml
permalink: /datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/
math: true
toc: true
toc_sticky: true
comments: true
author_profile: true
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
    audio: generated
last_modified_at: 2026-12-12 13:30:00 -0300
header:
  teaser: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/og-1200x630.webp
  og_image_alt: "Ilustración nocturna de trayectorias estudiantiles que parten desde un liceo cerrado y se bifurcan hacia campus universitarios e institutos técnico-profesionales, representando la separación entre selección previa y efecto causal."
  overlay_image: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/teaser-mobile-640x360.webp
visual_id: cierre-escolar-educacion-superior-causal-ml
editorial_contract: societal-contribution-v1
table_contract: explicit-v1
distribution:
  social: false
  republish: []
  skip_reason: "Diffusion deferred by author."
audio:
  duracion_s: 768
  fecha: "2026-11-10"
  generador: NotebookLM (Google)
  voces: 2
  idioma: es
  plataformas:
    - nombre: Spotify
      url: https://open.spotify.com/episode/4VIIXt7nDk8RwrtkqEVVZ7
    - nombre: Apple Podcasts
      url: https://podcasts.apple.com/cl/podcast/id6811713988
published: true
f2_complete: true
publication_authorized: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

<!-- SCIENTIFIC_STATUS: DESCRIPTIVE_ONLY; READINESS: READY_FOR_PUBLICATION; F2_COMPLETE: true; PUBLICATION_AUTHORIZED: true. -->
<!-- scientific-state: DESCRIPTIVE_ONLY -->
<!-- publication-readiness: READY_FOR_PUBLICATION -->

{% include thesis-series-nav.html current=4 %}

{% include thesis-takeaway.html
  lang="es"
  gloss_hint=true
  lead="Medido a dos años del egreso esperado, el acceso a educación superior tras perder el liceo es levemente menor (−2,43 a −2,75 puntos), pero indistinguible de cero y sin atribución causal."
  c1="**Acceso a dos años:** la alerta del primer año (−5,45 puntos) baja a −2,75 y cruza cero."
  c2="**Tipo de institución:** la baja inicial en acreditadas (−5,67 puntos) refleja su cobertura casi total; ningún subtipo la explica solo."
  c3="**Persistencia y soporte:** persistencia y titulación recientes son imprecisas, y pocos cierres descartan modelos por reponderación."
  annex_url="/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/anexo-metodologico/"
  annex_label="Anexo metodológico IV"
%}

Perder un liceo puede acompañar una trayectoria mucho después de conseguir otra vacante. Al cruzar la matrícula escolar chilena hasta 2026[^mineduc-matricula] con 22,24 millones de registros estudiante-año del {% include gloss-term.html term="SIES" def="Servicio de Información de Educación Superior del Ministerio de Educación; reúne la matrícula y titulación de pregrado en universidades, institutos profesionales y centros de formación técnica de Chile." example="si una persona entra a un instituto en 2025, aparece como registro estudiante-año en esta base." %} (2007–2026)[^sies-datos], los liceos con pérdida de oferta muestran menor matrícula superior que sus controles en ambas generaciones comparadas. Al contrastar sus cambios con los de establecimientos comparables en la ventana estándar de dos años, los intervalos de acceso total abarcan diferencias negativas y positivas. **La evidencia describe brechas; no permite atribuirlas al cierre.** <!-- CLAIM: P4-01 -->

Un detalle visible en la dirección web merece una sola aclaración: el enlace conserva la sigla causal-ml por continuidad del archivo del blog, no porque esta entrega publique efectos estimados con esa familia de técnicas. Como muestro en la Cucharada 3, **el diagnóstico de soporte descartó los estimadores por ponderación de propensión sobre los liceos cerrados recientes**.

La literatura internacional motiva mirar más allá de la enseñanza media sin anticipar la respuesta chilena. Grau, Hojman y Mizala (2018[^grau2018]) analizan deserción y repitencia tras cierres en Chile, y Elacqua y colaboradores (2012[^elacqua2012]) muestran que el acceso a alternativas cercanas de calidad es desigual. En educación postsecundaria, Larsen (2020[^larsen2020]) documenta pérdidas de graduación y asistencia universitaria en Milwaukee; Bross, Harris y Liu (2023[^bross2023]) hallan resultados heterogéneos tras cierres y reaperturas en Luisiana; y Kim (2024[^kim2024]), en un documento de trabajo sobre Texas, examina trayectorias postsecundarias. Son intervenciones y contextos distintos: orientan las preguntas, no convierten estos contrastes en efectos causales.

Llamo G al año del evento y parto de estudiantes matriculados en enseñanza media en G−1 en su liceo de origen. Distingo dos definiciones de exposición usadas en la serie: **D1** marca toda pérdida estricta de oferta escolar en el registro, mientras **D2** retiene solo cierres reales confirmados tras depurar fusiones, cambios de código y reapariciones. Calculo cuándo terminaría la enseñanza media cada estudiante bajo avance regular y busco matrícula SIES de pregrado en **los dos años siguientes a ese egreso esperado**. No verifico el egreso efectivo ni la primera entrada de la vida a educación superior: la medida mezcla eventuales demoras escolares con decisiones posteriores. El denominador incluye a toda la cohorte inicial con identificador y seguimiento válidos, también a quienes nunca aparecen en SIES. <!-- CLAIM: P4-02 -->

La serie comienza en 2009 porque la generación anterior requiere matrícula escolar de G−5 y los registros parten en 2004, y separa eventos 2009–2015 y 2016–2024 (extendidos hasta 2025 en la alerta de un año) porque las reglas documentales cambian entre eras. La cohorte 2025 sufre {% include gloss-term.html term="censura a la derecha" def="ocurre cuando una generación aún no cumple el plazo completo de seguimiento porque el calendario oficial todavía no llega a ese año." example="la cohorte 2025 recién completa su segundo año potencial en educación superior en 2027, por lo que hoy solo se observa a un año." %} en acceso a dos años hasta SIES 2027; el detalle de grados aportantes por ventana y las exclusiones por falta de comparador figuran en el anexo. <!-- CLAIM: P4-03 -->

**Cómo leer las cifras.** La unidad es el punto porcentual (resta directa entre tasas). La incertidumbre se calcula remuestreando escuelas —no estudiantes aislados— mediante {% include gloss-term.html term="bootstrap por conglomerados" def="técnica de remuestreo que estima la variabilidad agrupando a todos los estudiantes de cada liceo en bloque, en vez de tratarlos como independientes." example="remuestrear liceos completos evita inflar la precisión estadística, aunque con muy pocos establecimientos tratados incluso el bootstrap salvaje por conglomerados pierde desempeño." %} (remuestreo multiplicativo en el diseño pareado y bootstrap salvaje de conglomerados, WCB, en las regresiones, que también se degrada con muy pocos casos tratados; MacKinnon y Webb 2017[^mackinnonwebb2017], 2018[^mackinnonwebb2018]; niveles por familia en el anexo). Un intervalo que cruza cero deja abierta la dirección del contraste bajo el método; no prueba igualdad ni incorpora errores de enlace o tendencias divergentes. <!-- CLAIM: P4-04 -->

El [anexo metodológico IV]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/anexo-metodologico/' | relative_url }}) concentra ecuaciones, libro de tamaños muestrales, verificación cruzada en tres motores y diagnósticos completos; las tres cucharadas se entienden por sí solas.

## Cucharada 1: ¿cómo cambia el acceso entre generaciones y horizontes?

Mirar solo la generación cercana al cierre exageraría lo que sabemos de él si los liceos que cierran ya tenían menor matrícula superior. Por eso contrasté **dos generaciones del mismo grado** en cada liceo: la anterior matriculada cinco años antes (G−5) y la posterior un año antes (G−1), comparando sus cambios dentro de celdas con igual año, región, dependencia, ruralidad, tipo de enseñanza y curso. Los controles principales no registran eventos D1 en el inventario 2005–2024; eso selecciona escuelas supervivientes y puede sesgar la comparación. Conservé controles de la misma comuna para preservar soporte local, aunque podrían recibir estudiantes desplazados, y luego probé excluirlos. No sigo a las mismas personas en ambos períodos. <!-- CLAIM: P4-05 -->

**Anterior y posterior nombran generaciones escolares (G−5 y G−1), no dos mediciones estrictamente previas y posteriores al cierre**: en los grados iniciales de enseñanza media, parte de la ventana postsecundaria de G−5 puede alcanzar el año del evento (ejemplo por curso en el anexo). <!-- CLAIM: P4-05 -->

En la era histórica (2009–2015), la matrícula superior en dos años pasó de 45,87 % en la generación anterior a 48,56 % en la posterior en liceos con evento, frente a 60,43 % y 65,43 % en controles. **La desventaja de nivel ya existía antes.** El contraste ajustado fue **−2,31 puntos porcentuales** (IC 97,5 % de −5,26 a +0,29), con 10.183 observaciones estudiante-cohorte de liceos con evento, 1.208.182 de control en la generación posterior y 73 liceos con evento entre ambas generaciones. Cada celda pesa según sus estudiantes expuestos, de modo que restar los cambios de las cuatro tasas reconstruye aproximadamente el contraste salvo redondeo. <!-- CLAIM: P4-06 -->

En la era moderna (2016–2024), las tasas fueron 55,93 % y 55,01 % en liceos con evento, frente a 66,17 % y 67,68 % en controles. El contraste estándar a dos años fue **−2,43 puntos porcentuales** (IC 97,5 % de −5,67 a +1,27), con 2.916 observaciones posteriores de liceos con evento, 806.153 de control y 27 liceos con evento entre ambas generaciones. **Pocos establecimientos concentran mucho peso y la precisión es frágil**; tampoco corresponde restar eras porque reglas y grados incluidos cambian. <!-- CLAIM: P4-07 -->

{% assign reset_figure = site.data.tesis_reset_figures["post4-access-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-access-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

Al restringir el mismo diseño pareado 2009–2024 al primer año posterior al egreso esperado, el contraste es −1,71 puntos en 2009–2015 (IC 95 % de −4,04 a +0,17) y −2,10 en 2016–2024 (IC 95 % de −5,56 a +1,57), sin separar demoras escolares de ingresos diferidos. <!-- CLAIM: P4-18 -->

### Estándar de dos años frente a la alerta de un año hasta 2026

Los datos hasta SIES 2026 muestran por qué **la ventana de dos años sigue siendo el estándar empírico**. Entre 1.989.970 estudiantes de tercero medio de 2016–2024, la matrícula SIES al primer año es 49,75 %, pero en dos años sube a 71,19 % (+21,44 puntos): **un 42,67 % de quienes no ingresaron al primer año entró al segundo, lo que representa el 30,12 % de todos los ingresantes en dos años**. Por eso la ventana de un año funciona *solo como alerta temprana* para la cohorte 2025, censurada a dos años hasta SIES 2027. <!-- CLAIM: P4-22 -->

Al sumar la matrícula 2026, el contraste depende a la vez del horizonte, la muestra y el diseño. En la regresión transversal sobre tercero medio con {% include gloss-term.html term="efectos fijos" def="controles estadísticos que descuentan diferencias promedio estables entre grupos aditivos —región-año y dependencia-modalidad— antes de estimar la brecha." example="así se descuenta el promedio de cada región en cada año y el promedio de cada combinación de dependencia y modalidad educativa." %} y covariables de edad, sexo, tamaño, ruralidad, notas y asistencia, la ventana estándar de dos años (2016–2024, 29 liceo-cohortes D2) entrega **−2,75 puntos porcentuales** (WCB p = 0,204–0,218, indistinguible de cero), idéntico en Python, R y Julia. En cambio, la alerta temprana de un año hasta 2025 (35 liceo-cohortes D2) arroja **−5,45 puntos** (WCB p = 0,022–0,028 por escuela y por comuna; sobre 1.096 estudiantes tratados, equivale a unos 60 estudiantes), mientras las cohortes repetidas pareadas hasta 2025 (33 liceos) marcan −2,15 puntos (IC 95 % de −5,43 a +1,69). Al evaluar la ventana de un año sobre la misma muestra común 2016–2024 de 29 liceo-cohortes D2, el contraste baja a **−3,88 puntos** (EE 2,20; WCB p = 0,089–0,111) y cruza cero: **58 % (+1,57 puntos) del salto entre −5,45 y −2,75 proviene de la composición de los seis liceo-cohortes de 2025** (no reportados aparte por tener menos de diez liceos tratados) **y 42 % (+1,13 puntos) del efecto puro de pasar de uno a dos años**. Además, tamaño, notas y asistencia se miden en G−1 —en pleno vaciamiento previo al cierre—, por lo que operan como *controles potencialmente contaminados*. <!-- CLAIM: P4-23 -->

Cuando comparo cada liceo contra su propia historia en acceso a un año, el contraste también es menor y más impreciso. En diferencias en diferencias intra-liceo (G frente a G−5, 32 liceo-cohortes D2), el punto queda en −3,03 puntos (WCB p = 0,218). En el {% include gloss-term.html term="estudio de eventos intra-liceo" def="diseño dinámico que compara generaciones previas y posteriores dentro del mismo establecimiento respecto de una generación base anterior al cierre." example="anclar el cálculo en e = −2 permite revisar si el liceo ya divergía antes del evento y observar luego el cambio en e = 0." %} de Sun y Abraham (2021[^sunabraham2021]) sobre cierres estrictos D2 con anclaje en e = −2 (última cohorte cuyo seguimiento termina antes del cierre), el coeficiente en e = 0 es −1,29 puntos (p = 0,60; IC 95 % de −6,08 a +3,49), pero aparece una pre-tendencia significativa en e = −3 (+4,08 puntos, p = 0,002; prueba conjunta de Wald en e = −5 a e = −3: chi2(3) = 22,61, p < 0,0001): **el estudio de eventos rechaza tendencias paralelas**. <!-- CLAIM: P4-24 -->

| Especificación moderna (era 2016–2026) | Tratamiento | Horizonte y muestra | Contraste (pp) | Incertidumbre (IC 95 % o WCB p) | Lectura |
|---|---|---|---:|---|---|
| Transversal FE con controles académicos (estándar) | Cierre D2 | Acceso 2 años · 2016–2024 (29 liceo-cohortes) | −2,75 | WCB p = 0,204–0,218 | Estándar empírico; indistinguible de cero |
| Transversal FE sobre muestra común | Cierre D2 | Acceso 1 año · 2016–2024 (29 liceo-cohortes) | −3,88 | WCB p = 0,089–0,111 | Cruza cero; separa horizonte de composición 2025 |
| Transversal FE (alerta temprana, 3 motores) | Cierre D2 | Acceso 1 año · 2016–2025 (35 liceo-cohortes) | −5,45 | WCB p = 0,022–0,028 | Alerta temprana; incluye 6 liceo-cohortes de 2025; brecha ≈ 60 de 1.096 estudiantes |
| Cohortes repetidas pareadas (G−1 frente a G−5) | Pérdida D1 | Acceso 1 año · 2016–2025 (33 liceos) | −2,15 | IC 95 % −5,43 a +1,69 | Cruza cero; mismo orden que 2016–2024 |
| DiD intra-liceo (G frente a G−5) | Cierre D2 | Acceso 1 año · 2016–2025 (32 liceo-cohortes) | −3,03 | WCB p = 0,218 | Menor e impreciso al descontar nivel escolar |
| Estudio de eventos Sun–Abraham (anclaje e = −2) | Cierre D2 | Acceso 1 año · e = 0 | −1,29 | p = 0,60 (IC −6,08 a +3,49) | Indistinguible de cero; rechaza tendencias paralelas (e = −3) |
{: .table--compact .table--scroll}

Estas especificaciones no se contrastaron formalmente entre sí y sus intervalos se solapan, por lo que sus diferencias son orientativas (Gelman y Stern 2006[^gelmanstern2006]); además, restar cambios no resuelve enlaces fallidos ni tendencias divergentes (Roth et al. 2023[^roth2023], con cotas nacionales de enlace documentadas en el anexo). <!-- CLAIM: P4-08 -->

### Sensibilidad al comparador y choques del sistema chileno

En las variantes habituales de comparación —atributos estables, controles de otra comuna, años con tres grados y ajuste por edad y género—, el punto de acceso total sigue siendo negativo en ambas eras, mientras que al restringir a **controles con pérdida de oferta futura** el acceso moderno a dos años ampliado hasta 2026 pasa cerca de cero (**+0,42 puntos**, IC 97,5 % de −5,22 a +7,45; 18 liceos tratados y 27 controles futuros): cambiar de comparador altera la muestra y no demuestra sesgo por sí solo. <!-- CLAIM: P4-19 --> De los 3.153 liceos de comparación modernos de 2016–2024, solo **11 establecimientos (0,35 %)** cerraron o quedaron inactivos en 2025–2026, acotando la contaminación reciente sin eliminar el sesgo de supervivencia acumulado. A ello se suman **tres choques estructurales del sistema chileno** —la Gratuidad universitaria de 2016, la Ley de Inclusión 20.845 y la pandemia de COVID-19 (2020–2021)— que alteraron composición, asistencia escolar y entrada a SIES: **ninguna regresión transversal aísla limpiamente esos cambios**. Los 22 contrastes de comparación y las pruebas de calendario entre generaciones previas (G−7 a G−5) están desplegados en el [anexo metodológico IV]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/anexo-metodologico/' | relative_url }}). <!-- CLAIM: P4-20 --> <!-- CLAIM: P4-25 -->

En resumen, **en la ventana estándar de dos años la brecha moderna es pequeña e imprecisa, y la señal a un año se explica en parte por composición 2025 y pierde soporte al mirar cada liceo contra su historia**. Conviene examinar ahora a qué destinos institucionales llegaron los registros.

## Cucharada 2: ¿a qué destinos llegaron los registros?

Agrupar toda la educación superior puede ocultar rutas distintas. Clasifiqué a cada estudiante inicial en cuatro destinos **mutuamente excluyentes** dentro de la misma ventana de dos años: solo universidad, solo instituto profesional o centro de formación técnica (IP/CFT), ambos tipos, o ninguno registrado en SIES. Ninguno significa ausencia de matrícula de pregrado enlazable en esa ventana; no implica que la persona nunca estudiará ni jerarquiza alternativas. Las cuatro categorías comparten el denominador y suman el total. <!-- CLAIM: P4-09 -->

La tabla reporta la diferencia entre cambios de liceos con evento y controles en puntos porcentuales, con intervalos del 98,75 % leídos dentro de cada período (27 liceos modernos con evento entre ambas generaciones). <!-- CLAIM: P4-10 --> <!-- CLAIM: P4-11 -->

| Destino observado en dos años | 2009–2015: contraste (intervalo) | 2016–2024: contraste (intervalo) |
|---|---:|---:|
| Solo universidad | −2,07 (−4,18 a −0,23) | +0,83 (−2,59 a +3,88) |
| Solo IP/CFT | −0,31 (−2,97 a +2,40) | −2,61 (−5,51 a +1,00) |
| Ambos tipos | +0,07 (−0,33 a +0,43) | −0,64 (−1,93 a +0,18) |
| Ninguno registrado | +2,31 (−0,61 a +5,58) | +2,43 (−1,68 a +6,05) |
{: .table--compact .table--scroll}

En 2009–2015, solo universidad muestra un intervalo enteramente negativo en el contraste descriptivo, sin atribución al evento. En 2016–2024, **todos los intervalos a dos años admiten ambos signos: no hay una redistribución inequívoca entre vías**, aunque cruzar cero tampoco prueba igualdad. <!-- CLAIM: P4-10 --> <!-- CLAIM: P4-11 -->

En la alerta transversal a un año (2016–2025, 35 liceo-cohortes D2), el contraste en instituciones acreditadas es de **−5,67 puntos porcentuales** (WCB p = 0,012; p ajustado de Holm[^holm1979] sobre los cuatro destinos = 0,048). **Eso no indica concentración en un nicho: replica el total (−5,45 puntos) porque las instituciones acreditadas concentran casi toda la matrícula SIES** (es una señal de cobertura del sistema). Al separar subtipos, universidad (−3,55 puntos, WCB p = 0,151) más IP/CFT (−1,93 puntos, WCB p = 0,238) suman −5,48 puntos —prácticamente el total— y **ni ellos ni universidades del CRUCH (−1,60 puntos, WCB p = 0,328) se distinguen de cero por sí solos**. <!-- CLAIM: P4-26 -->

{% assign reset_figure = site.data.tesis_reset_figures["post4-destinations-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-destinations-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

**Una diferencia agregada entre categorías no demuestra sustitución individual**: *ningún registro* es el complemento aritmético del acceso en dos años (con intervalos más amplios por usar 98,75 % frente a 97,5 %), y los factores familiares no observados inciden tanto en la escuela como en el destino superior. La siguiente pregunta exige horizontes más largos: persistencia, titulación y qué métodos resisten estos datos.

## Cucharada 3: persistencia, titulación y por qué el soporte descarta ponderar propensiones

Definí **persistencia** como matrícula SIES en al menos dos de los tres años desde el egreso escolar esperado (no necesariamente consecutivos), y **titulación** como al menos un título de pregrado dentro de seis años calendario inclusivos. El denominador incluye a toda la cohorte inicial con seguimiento completo, incluidos quienes nunca ingresaron: **no son tasas entre ingresantes**, y las generaciones sin ventana completa quedan fuera en vez de convertirse en cero. <!-- CLAIM: P4-12 -->

En persistencia, el contraste agregado es **−3,13 puntos** en 2009–2015 (IC 95 % de −5,30 a −1,20) y −1,90 puntos en 2016–2023 (IC 95 % de −5,01 a +1,31; 26 liceos tratados). La serie moderna cierra en 2023 por horizonte de tres años y su precisión es débil: el intervalo admite diferencias adversas y favorables. <!-- CLAIM: P4-13 -->

En titulación, el contraste es **−1,47 puntos** en 2009–2015 (IC 95 % de −2,69 a −0,28) y −2,28 puntos en 2016–2019 (IC 95 % de −5,56 a +0,71; 16 liceos tratados), único tramo moderno con seis años maduros; las sensibilidades con controles futuros y calendario tardío figuran en el anexo. <!-- CLAIM: P4-14 -->

{% assign reset_figure = site.data.tesis_reset_figures["post4-followup-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-followup-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

### Límites de soporte y retiro de estimadores por propensión

Al explorar subgrupos por grado, dependencia, ruralidad y región, de 800 contrastes predefinidos **solo 388 fueron estimables y 412 quedaron sin soporte o reservados por privacidad** (apenas 34 registran un p ajustado de Holm 1979[^holm1979] menor que 0,05 dentro de cada familia, sin definir perfiles causales). <!-- CLAIM: P4-21 --> Asimismo, las diferencias en diferencias doblemente robustas de cortes repetidos (Sant’Anna y Zhao 2020[^santannazhao2020]) fallaron por soporte o separación en 39 de 152 estratos históricos y 29 de 72 modernos, dejando **los ocho desenlaces de cada era no estimables sin recortar estratos difíciles**. <!-- CLAIM: P4-15 -->

Evalué también el soporte del {% include gloss-term.html term="aprendizaje automático causal" def="familia de métodos que emplea modelos predictivos flexibles para ajustar probabilidades de exposición y desenlaces antes de estimar brechas, mediante pesos inversos o regresiones residuales." example="cuando el evento es muy raro, las probabilidades estimadas se pegan a cero o a uno y desestabilizan cualquier estimador basado en pesos inversos." %} (Chernozhukov et al. 2018[^chernozhukov2018]) sobre el panel moderno de tercero medio (2016–2025, 27.766 liceo-cohortes): con solo 35 liceo-cohortes D2 tratadas (34 liceos únicos; **19,53** conglomerados efectivos ponderados por matrícula según Kish 1965[^kish1965]; prevalencia de 0,052 % = 1.096 tratados entre 2,10 millones) y fuerte desventaja previa en tamaño, asistencia y notas, la positividad falla en **ambas colas** bajo árboles potenciados (HGB) y regresión logística L2. Los pesos inversos extremos comprimen el {% include gloss-term.html term="tamaño muestral efectivo de Kish" def="métrica que traduce un promedio ponderado a su número equivalente de unidades con igual peso cuando unas pocas observaciones dominan la suma." example="si un control recibe un peso miles de veces mayor que el resto, miles de registros se comportan estadísticamente como poco más de un solo liceo." %} de los 35 tratados a **13,98** (HGB) y 1,74 (Logit) liceos efectivos para el ATE, y desploman los ~27.700 controles a apenas **1,37** (HGB) y 1,34 (Logit) liceos efectivos para el ATT (tabla de propensiones y pesos máximos en el anexo). Por esa inestabilidad bilateral, **quedan retirados los estimadores por ponderación de propensión (IPW/AIPW) y los efectos heterogéneos (CATE/BLP/GATE) con datos hasta SIES 2026**. <!-- CLAIM: P4-27 -->

En contraste, la regresión lineal parcial ponderada (PLR de Robinson, un estimador DML que evita dividir por propensiones extremas y pondera por la varianza condicional del tratamiento) sí es computable como diagnóstico sobre la misma muestra de 27.766 observaciones y 35 casos tratados. Su resultado para el acceso a un año cae a **−1,56 puntos porcentuales** (exacto −1,557; EE 1,61; p = 0,335), indistinguible de cero: **un recorte del 71 % respecto del contraste lineal de −5,45 puntos**. Ese desplome advierte que **la alerta lineal a un año es altamente sensible a la forma funcional en un panel con desbalance basal severo**. <!-- CLAIM: P4-28 -->

<figure class="post3-figure data-visualization" id="fig-p4-sies-horizon-and-dml-2026">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" width="822" height="316" src="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-dark-desktop.svg' | relative_url }}" alt="Figura 11 de dos paneles. Panel A: brecha en acceso SIES con intervalos analíticos CRV1 al 95 % en seis especificaciones; la barra consolidada a 1 año 2016–2025 (3 motores idénticos, 35 tratados) marca −5,45 puntos porcentuales (intervalo de −9,79 a −1,11), mientras las cinco comparaciones siguientes cruzan cero: 1 año en muestra común 2016–2024 de 29 tratados (−3,88), ventana estándar de 2 años 2016–2024 (−2,75), DiD intra-liceo G frente a G−5 (−3,03), Sun-Abraham intra-liceo en e = 0 (−1,29) y diagnóstico DML PLR ponderado (−1,56). Panel B: soporte efectivo para IPW y AIPW separado en dos bloques; en tratados D2 (e tendiendo a 0, ATE) baja de 35 liceos brutos a 19,5 clústeres efectivos y 14,0 en Kish ESS ATE, mientras en controles (e tendiendo a 1, ATT) alrededor de 27.700 liceo-cohortes colapsan a 1,4 liceos efectivos en HGB y 1,3 en Logit." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figura 11</strong> — Panel A: brecha SIES por horizonte, muestra y diseño con intervalos analíticos CRV1 al 95 % (referenciales); la alerta a 1 año 2016–2025 (−5,45 pp, idéntica en Python, R y Julia) se atenúa y cruza cero al restringir a la muestra común 2016–2024 (−3,88 pp), al usar la ventana estándar de 2 años (−2,75 pp), al comparar cada liceo consigo mismo (DiD −3,03 pp; Sun–Abraham −1,29 pp) y bajo ajuste flexible PLR (−1,56 pp). Panel B: soporte efectivo de Kish separado por grupo, mostrando la falla de positividad en ambas colas —tratados D2 hacia e → 0 (35 → 19,5 → 13,98 ATE) y controles hacia e → 1 (~27.700 → 1,37 ATT en HGB; 1,34 en Logit)—.
    <span class="figure-source">Fuente: elaboración propia sobre Matrícula Escolar MINEDUC (2004–2026) y SIES (2007–2026).</span>
    <span class="figure-data">
      <a href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026.csv' | relative_url }}">Tabla de datos (CSV)</a> ·
      <a href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-light-desktop.png' | relative_url }}">PNG claro</a> ·
      <a href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-es-dark-desktop.png' | relative_url }}">PNG oscuro</a>
    </span>
  </figcaption>
</figure>

## Lo que aprendí y lo que falta

Las tres cucharadas dejan un cuadro sobrio. **Primero, en la ventana estándar de dos años (2016–2024), el acceso superior tras perder el liceo muestra diferencias pequeñas e indistinguibles de cero** (−2,43 puntos en cohortes repetidas; −2,75 en regresión transversal); la alerta a un año hasta 2025 (−5,45 puntos) combina seis liceos recientes de 2025 (58 % del salto) con el efecto de horizonte (42 %), cae al usar ajuste flexible PLR (−1,56) y no sobrevive bajo comparaciones intra-liceo donde el estudio de eventos rechaza tendencias paralelas. **Segundo, ningún subtipo institucional explica la brecha por sí solo**: la señal inicial en instituciones acreditadas (−5,67 puntos) refleja su cobertura casi total del sistema, sin probar sustituciones individuales. **Tercero, persistencia y titulación muestran diferencias descriptivas históricas pero alta imprecisión en cohortes modernas**; DR-DiD resultó no estimable y el colapso de positividad en ambas colas fundamenta el retiro de IPW/AIPW y CATE/BLP/GATE con datos hasta SIES 2026. **La identificación causal sigue abierta.** <!-- CLAIM: P4-16 -->

Lo pendiente es concreto: esperar SIES 2027 para observar sin censura a dos años la cohorte 2025, validar enlaces individuales y medir covariables escolares antes del vaciamiento previo al cierre. Para la política educativa, **si los liceos que cierran llegan ya vaciados y el escaso número de casos modernos bloquea aislar efectos postsecundarios, la pregunta útil se adelanta en el calendario: ¿dónde se acumula hoy la caída de matrícula y qué recintos públicos subutilizados podrían acompañar a sus comunidades antes de bajar la cortina?** Ese mapa territorial abre la quinta entrega de la serie, dedicada al vaciamiento escolar y la reconversión pública hacia cuidados.

*Nota de revisión (2026-12-13):* edición revisada con nuevas cohortes, ventanas maduras hasta SIES 2026, verificación en Python, R y Julia y retiro de los estimadores por ponderación de propensión por falta de soporte (cifras preliminares anteriores no comparables; el episodio de podcast refleja la edición del 2026-10-17). <!-- CLAIM: P4-17 -->

## Referencias

[^bross2023]: Bross, Whitney, Douglas N. Harris y Lihan Liu. 2023. ["The Effects of Performance-Based School Closure and Restart on Student Performance."](https://doi.org/10.1016/j.econedurev.2023.102368) *Economics of Education Review* 94: 102368. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effects+of+performance-based+school+closure+and+restart+on+student+performance&doi=10.1016%2Fj.econedurev.2023.102368)

[^chernozhukov2018]: Chernozhukov, Victor, Denis Chetverikov, Mert Demirer, Esther Duflo, Christian Hansen, Whitney Newey y James Robins. 2018. ["Double/Debiased Machine Learning for Treatment and Structural Parameters."](https://doi.org/10.1111/ectj.12097) *The Econometrics Journal* 21 (1): C1–C68. [Scholar](https://scholar.google.com/scholar_lookup?title=Double%2Fdebiased+machine+learning+for+treatment+and+structural+parameters&doi=10.1111%2Fectj.12097)

[^elacqua2012]: Elacqua, Gregory, Matías Martínez, Humberto Santos y Daniela Urbina. 2012. ["School Closures in Chile: Access to Quality Alternatives in a School Choice System."](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf) *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)

[^gelmanstern2006]: Gelman, Andrew y Hal Stern. 2006. ["The Difference Between ‘Significant’ and ‘Not Significant’ is not Itself Statistically Significant."](https://doi.org/10.1198/000313006X152649) *The American Statistician* 60 (4): 328–331. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Difference+Between+%E2%80%9CSignificant%E2%80%9D+and+%E2%80%9CNot+Significant%E2%80%9D+is+not+Itself+Statistically+Significant&doi=10.1198%2F000313006X152649)

[^grau2018]: Grau, Nicolás, Daniel A. Hojman y Alejandra Mizala. 2018. ["School Closure and Educational Attainment: Evidence from a Market-Based System."](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf) *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^holm1979]: Holm, Sture. 1979. "A Simple Sequentially Rejective Multiple Test Procedure." *Scandinavian Journal of Statistics* 6 (2): 65–70. <https://www.jstor.org/stable/4615733>.

[^kim2024]: Kim, Jeonghyeok. 2024. ["The Long Shadow of School Closures: Impacts on Students’ Educational and Labor Market Outcomes."](https://doi.org/10.26300/AX4M-3Z14) EdWorkingPaper 24-963, Annenberg Institute at Brown University. Documento de trabajo, no artículo revisado por pares. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Long+Shadow+of+School+Closures%3A+Impacts+on+Students%27+Educational+and+Labor+Market+Outcomes&doi=10.26300%2FAX4M-3Z14)

[^kish1965]: Kish, Leslie. 1965. [*Survey Sampling*](https://www.wiley.com/en-us/Survey+Sampling-p-9780471109495). Nueva York: John Wiley & Sons.

[^larsen2020]: Larsen, Matthew F. 2020. ["Does Closing Schools Close Doors? The Effect of High School Closings on Achievement and Attainment."](https://doi.org/10.1016/j.econedurev.2020.101980) *Economics of Education Review* 76: 101980. [Scholar](https://scholar.google.com/scholar_lookup?title=Does+closing+schools+close+doors%3F+The+effect+of+high+school+closings+on+achievement+and+attainment&doi=10.1016%2Fj.econedurev.2020.101980)

[^mackinnonwebb2017]: MacKinnon, James G. y Matthew D. Webb. 2017. ["Wild Bootstrap Inference for Wildly Different Cluster Sizes."](https://doi.org/10.1002/jae.2508) *Journal of Applied Econometrics* 32 (2): 233–254. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)

[^mackinnonwebb2018]: MacKinnon, James G. y Matthew D. Webb. 2018. ["The Wild Bootstrap for Few (Treated) Clusters."](https://doi.org/10.1111/ectj.12107) *The Econometrics Journal* 21 (2): 114–135. [Scholar](https://scholar.google.com/scholar_lookup?title=The+wild+bootstrap+for+few+%28treated%29+clusters&doi=10.1111%2Fectj.12107)

[^mineduc-matricula]: Ministerio de Educación de Chile. s. f. "Matrícula por estudiante." Portal de Datos Abiertos. <https://datosabiertos.mineduc.cl/matricula-por-estudiante-2/>. Los cortes y transformaciones locales de esta revisión constan en su protocolo; el portal no certifica por sí solo esos archivos.

[^roth2023]: Roth, Jonathan, Pedro H. C. Sant’Anna, Alyssa Bilinski y John Poe. 2023. ["What’s Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature."](https://arxiv.org/pdf/2201.01194) *Journal of Econometrics* 235 (2): 2218–2244. Referencia metodológica para tendencias paralelas, no prueba empírica de ellas en esta serie. [DOI](https://doi.org/10.1016/j.jeconom.2023.03.008) · [Scholar](https://scholar.google.com/scholar_lookup?title=What%E2%80%99s+trending+in+difference-in-differences%3F+A+synthesis+of+the+recent+econometrics+literature&doi=10.1016%2Fj.jeconom.2023.03.008)

[^santannazhao2020]: Sant’Anna, Pedro H. C. y Jun Zhao. 2020. ["Doubly Robust Difference-in-Differences Estimators."](https://doi.org/10.1016/j.jeconom.2020.06.003) *Journal of Econometrics* 219 (1): 101–122. Referencia del método cuya estimabilidad se examinó; no produjo efecto estimado aquí. [Scholar](https://scholar.google.com/scholar_lookup?title=Doubly+robust+difference-in-differences+estimators&doi=10.1016%2Fj.jeconom.2020.06.003)

[^sies-datos]: Servicio de Información de Educación Superior (SIES). s. f. "Bases de datos de estudiantes matriculadas y matriculados en Educación Superior en Chile" y "Base de datos de estudiantes tituladas y titulados en Educación Superior en Chile". Mi Futuro, Ministerio de Educación de Chile. <https://www.mifuturo.cl/bases-de-datos-de-matriculados/>; <https://www.mifuturo.cl/bases-de-datos-titulados/>. Los cortes locales de matrícula y titulación usados aquí están documentados por separado.

[^sunabraham2021]: Sun, Liyang y Sarah Abraham. 2021. ["Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects."](https://doi.org/10.1016/j.jeconom.2020.09.006) *Journal of Econometrics* 225 (2): 175–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)
