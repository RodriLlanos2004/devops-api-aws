# Guía para grabar el video (máximo 12 minutos)

Todo el entorno ya está listo y desplegado en AWS. Tú solo grabas la pantalla en el orden de abajo.
Yo me encargo después de la edición: cortar las esperas, poner la voz en off con ElevenLabs,
títulos y música con Remotion.

## Antes de grabar (5 minutos)

1. **Cierra** WhatsApp, notificaciones y cualquier ventana con datos personales.
   Activa *No molestar* en Windows (centro de notificaciones).
2. Abre la **Herramienta Recortes** (Snipping Tool) > botón **Grabar** (icono de cámara) >
   *Nuevo* > selecciona **toda la pantalla**. Así grabas cada clip por separado.
   - Graba **sin voz** (micrófono apagado). La narración la genero con ElevenLabs a partir del guion.
     Si prefieres que se escuche tu voz, enciende el micrófono y lee el guion de cada clip.
3. En **VS Code** presiona `Ctrl` + `=` dos veces para que el código se vea grande.
4. En **Postman** presiona `Ctrl` + `=` una vez.
5. En **Chrome** deja abiertas estas pestañas (ya están abiertas en el grupo de pestañas de Claude):
   - Amazon ECR, repositorio `devops-api`
   - Amazon ECS, servicio `devops-api-service`
   - GitHub, repositorio `RodriLlanos2004/devops-api-aws` (pestaña **Actions**)
6. Mueve el mouse despacio y haz una pausa de 2 segundos en cada pantalla importante.
   Los clips pueden durar más; yo los recorto.

## Orden de grabación

| Clip | Pantalla | Qué hacer | Duración aprox. |
|---|---|---|---|
| 1 | VS Code | Muestra el explorador del proyecto. Abre `Dockerfile` y baja despacio. Luego abre `.github/workflows/deploy-aws.yml` y baja hasta el final. | 1 min |
| 2 | Chrome: ECR | Pestaña del repositorio `devops-api`: muestra las imágenes etiquetadas con el SHA del commit. | 20 s |
| 3 | Chrome: ECS | Pestaña del servicio `devops-api-service`: señala con el mouse *Activo*, *Tareas en ejecución: 1* y la **URL de la aplicación**. | 30 s |
| 4 | Chrome: GitHub | Pestaña **Actions**: muestra las ejecuciones en verde. Entra a la última y muestra los dos jobs. Luego *Settings > Secrets and variables > Actions* (solo se ven los nombres). | 40 s |
| 5 | Postman | Workspace `Proyecto_Ordinario_Infraestructura`, colección `DevOps API AWS`. Envía **1. Info del servicio** (se ve `"version": "1.1.0"`). Envía **4. Crear tarea** (201) y **3. Listar tareas**. | 1 min |
| 6 | VS Code | Abre `app/main.py`. En la línea 12 cambia `1.1.0` por **`2.0.0`**. En la línea 13 cambia el mensaje por **`"Versión 2.0.0: cambio en vivo para el video"`**. Guarda con `Ctrl` + `S`. | 40 s |
| 7 | VS Code | Panel **Source Control** (icono de ramas a la izquierda): escribe el mensaje `feat: version 2.0.0 para el video`, clic en **Commit** y luego en **Sync Changes** (push). Si pregunta, acepta. | 30 s |
| 8 | Chrome: GitHub Actions | Recarga Actions: aparece la nueva ejecución en amarillo. Entra y muestra *Pruebas automáticas* en verde y *Construir imagen y desplegar en AWS* corriendo. **Puedes pausar la grabación** mientras espera (tarda de 8 a 10 minutos porque ECS hace un despliegue canario). Reanuda cuando todo esté en verde y muestra el paso *Mostrar URL publicada*. | 1 min de video |
| 9 | Chrome: ECS (opcional) | En el servicio, pestaña **Implementaciones**: muestra la nueva implementación completada. | 20 s |
| 10 | Postman | Envía otra vez **1. Info del servicio**: ahora dice `"version": "2.0.0"`, el mensaje nuevo y otro `commit`. Deja la respuesta en pantalla 3 segundos. Corre la colección completa con **Run** para mostrar las pruebas en verde. | 1 min |

Cuando termines, dime en qué carpeta quedaron los clips (normalmente `Videos\Capturas de pantalla`)
y yo armo el video final.

## Guion de la narración

Cada bloque corresponde a un clip. Si grabas con tu voz, léelo tranquilo; si no, este es el texto
que voy a convertir en voz con ElevenLabs.

**Intro (sobre una portada que agrego en edición).**
Hola, soy Rodrigo Llanos, de Ingeniería en Tecnologías de la Información y Negocios Digitales.
Este es mi proyecto ordinario de Infraestructura y Cómputo en la Nube: el despliegue automático
de una API con Docker y CI/CD. El proyecto estaba pensado para Azure, pero la suscripción de la
universidad bloqueaba la creación de recursos, así que, con autorización del profesor, lo implementé
en AWS con los servicios equivalentes.

**Clip 1. VS Code.**
La aplicación es una API de tareas hecha con FastAPI. El Dockerfile parte de una imagen ligera de
Python, instala las dependencias, copia el código y ejecuta la API con un usuario sin privilegios.
El archivo YAML de GitHub Actions tiene dos jobs: primero corre las pruebas automáticas y, solo si
pasan, construye la imagen, la sube a Amazon ECR y actualiza el contenedor en Amazon ECS.

**Clip 2. ECR.**
Amazon ECR es el registro privado de imágenes, el equivalente de Azure Container Registry.
Cada imagen queda etiquetada con el identificador del commit que la generó.

**Clip 3. ECS.**
Amazon ECS en modo exprés, sobre Fargate, ejecuta el contenedor, como Web App for Containers.
El servicio está activo, con una tarea en ejecución y una URL pública con HTTPS.

**Clip 4. GitHub.**
En GitHub Actions se ve el historial de despliegues automáticos. Para entrar a AWS el pipeline usa
OIDC, así que no hay contraseñas guardadas: en los secrets solo están los identificadores de los roles.

**Clip 5. Postman.**
Probamos la API en la nube con Postman. El endpoint principal responde con la versión 1.1.0 y el
commit desplegado. También podemos crear y listar tareas.

**Clip 6 y 7. Cambio y push.**
Ahora hago un cambio en el código: subo la versión a 2.0.0 y cambio el mensaje. Hago commit y push
a la rama main.

**Clip 8. Actions.**
El push dispara el workflow automáticamente. Las pruebas pasan, se construye la nueva imagen, se sube
a ECR y ECS actualiza el contenedor con un despliegue canario, sin ningún paso manual.

**Clip 10. Postman.**
Al repetir la petición, la API ya responde con la versión 2.0.0 y un commit distinto: el cambio se
desplegó solo. Y todas las pruebas de la colección siguen pasando.

**Cierre.**
Así, cada cambio en el código llega a la nube de forma automática, probada y trazable. Gracias.
